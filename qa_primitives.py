"""
qa_primitives.py — shared QA/onboarding database primitives (OPEN-445).

verify-jurisdiction (the Stage 0 onboarding probe) and quality_check.py (the Stage 3 QA gate) both
need a few small, stable DB queries scoped by jurisdiction. Before OPEN-445 they existed only in
verify-jurisdiction, which has no .py extension and can't be `import`ed by name -- so this module
is the one plain-importable home for them. verify-jurisdiction now imports from here instead of
keeping its own copies of ocd_jurisdiction_id()/count_people_loaded(); quality_check.py's own
_ocd_id() is a thin alias of ocd_jurisdiction_id() below, so there is exactly one implementation of
each rule rather than two that can quietly drift apart.

find_db_vote_key_collisions() and attribution_resolution_rates() are new in OPEN-445 -- Stage
3-only queries over the full imported dataset, with no Stage 0 sibling (Stage 0's gate I samples a
bounded dry-scrape instead, since nothing is imported yet at that point). They live here because
this is already "the module for shared QA primitives scoped by jurisdiction," not because anything
else reuses them yet.

unresolved_voter_names() (OPEN-855) is Gate 1's vote rule broken down by session and printed name, for ddp-sync's
after-load alert (through unmatched-voters.py); both read the same _JURISDICTION_PERSON_VOTES / _UNRESOLVED_VOTE.
"""
import functools
import os
import re

MANIFEST_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jurisdictions.yaml")


# DC is a district and the five territories are territories in the ids the scrapers create in the database,
# not states (OPEN-472: the state-style id counted zero people for them even after they loaded).
_NON_STATE_DIVISIONS = {
    "as": "territory:as",
    "dc": "district:dc",
    "gu": "territory:gu",
    "mp": "territory:mp",
    "pr": "territory:pr",
    "vi": "territory:vi",
}


@functools.lru_cache(maxsize=None)
def _manifest_ocd_ids(path):
    """OPEN-555: code -> `ocd_id` from the manifest next to this file; {} when it is missing or does not validate."""
    from validate_jurisdictions import load_and_validate

    manifest, problems = load_and_validate(path)
    if problems:
        return {}
    return {code: entry["ocd_id"] for code, entry in manifest.items() if isinstance(entry.get("ocd_id"), str)}


def ocd_jurisdiction_id(st):
    """Short code -> the OCD jurisdiction id string used throughout the local DB.

    OPEN-555: the manifest's `ocd_id` for a state it has; the rule below is the fallback (a state not in the
    manifest yet, such as a probe candidate, or a manifest without the field)."""
    from_manifest = _manifest_ocd_ids(MANIFEST_PATH).get(st)
    if from_manifest:
        return from_manifest
    if st == "us":
        return "ocd-jurisdiction/country:us/government"
    return f"ocd-jurisdiction/country:us/{_NON_STATE_DIVISIONS.get(st, f'state:{st}')}/government"


def count_people_loaded(conn, st):
    """Distinct people with a membership in one of this jurisdiction's organizations. Zero means no
    qualifying people are present (usually `os-people to-database <st>` has not run); a positive
    count says some are present, not that the roster is complete (the parity gate checks that).

    OPEN-446's original gate H query, moved here (OPEN-445) so quality_check.py's Stage 3 "people
    loaded" gate re-asserts the exact same invariant gate H already checks before the first
    import, instead of a second, possibly-drifting copy of the same query."""
    cur = conn.cursor()
    cur.execute(
        """
        SELECT count(DISTINCT m.person_id)
        FROM opencivicdata_membership m
        JOIN opencivicdata_organization o ON o.id = m.organization_id
        WHERE o.jurisdiction_id = %s AND m.person_id IS NOT NULL
        """,
        (ocd_jurisdiction_id(st),),
    )
    return cur.fetchone()[0]


def find_db_vote_key_collisions(conn, st):
    """OPEN-445 Gate 2 (unique vote keys): every imported VoteEvent.dedupe_key for this
    jurisdiction, across every session actually in the database -- not a bounded dry-scrape sample
    (that's verify-jurisdiction's gate I / compare_vote_keys(), OPEN-397). Same rule, different
    source: the importer matches a keyed vote on the key alone (PRIMITIVES.md, OPEN-252/397), so a
    repeated key across more than one (session, bill) pair means the importer silently collapsed
    two different votes into one row, or would fail a future load that tried to write fresh rows
    for them.

    Returns (collisions, n_sessions_with_votes):
      - collisions: {dedupe_key: [(session_identifier, bill_identifier), ...]} for every key that
        repeats across more than one (session, bill) pair.
      - n_sessions_with_votes: the number of distinct legislative sessions that have at least one
        vote event. The gate itself decides "not applicable" when this is <= 1 (the ticket's "for
        any state with more than one session" scoping) -- this function always runs the full query
        (one indexed scan) rather than hiding that decision here.
    """
    cur = conn.cursor()
    cur.execute(
        """
        SELECT ve.dedupe_key, ls.identifier, b.identifier
        FROM opencivicdata_voteevent ve
        JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
        LEFT JOIN opencivicdata_bill b ON b.id = ve.bill_id
        WHERE ls.jurisdiction_id = %s AND ve.dedupe_key IS NOT NULL
        """,
        (ocd_jurisdiction_id(st),),
    )
    seen = {}
    sessions_with_votes = set()
    for dedupe_key, session_identifier, bill_identifier in cur.fetchall():
        sessions_with_votes.add(session_identifier)
        seen.setdefault(dedupe_key, set()).add((session_identifier, bill_identifier))
    collisions = {key: sorted(where) for key, where in seen.items() if len(where) > 1}
    return collisions, len(sessions_with_votes)


def count_db_votes_with_dedupe_key(conn, st):
    """OPEN-1081: (votes with a dedupe_key, all votes) for this jurisdiction. find_db_vote_key_collisions() above only sees
    keyed votes, so for a state whose stored votes carry no key at all (Michigan, Utah, Florida, Washington) its answer
    "0 sessions" looked like "nothing to check"; this is the count that tells the gate it never ran."""
    cur = conn.cursor()
    cur.execute(
        """
        SELECT COUNT(ve.dedupe_key), COUNT(*)
        FROM opencivicdata_voteevent ve
        JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
        WHERE ls.jurisdiction_id = %s
        """,
        (ocd_jurisdiction_id(st),),
    )
    keyed, total = cur.fetchone()
    return keyed, total


# Gate 1's population and rule, shared with unresolved_voter_names() (OPEN-855) so the after-load alert and Stage 3
# count exactly the same rows: every person-vote of the jurisdiction's sessions, unresolved when voter_id is NULL.
_JURISDICTION_PERSON_VOTES = """
        FROM opencivicdata_personvote pv
        JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
        JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
        WHERE ls.jurisdiction_id = %s
"""
_UNRESOLVED_VOTE = "pv.voter_id IS NULL"


def attribution_resolution_rates(conn, st):
    """OPEN-445 Gate 1 (attribution resolution): what share of this jurisdiction's imported vote
    rows and person-sponsorships actually resolved to a person, not just a name.

    A vote row is unresolved when voter_id IS NULL, even when voter_name is set -- a name with no
    resolved person is exactly the NC failure mode this ticket exists to catch. A sponsorship is
    scoped to entity_type = 'person' rows only: BillSponsorship also covers organization entities
    (committees, etc.), which have no person to resolve and would otherwise water down the measured
    rate with rows this gate was never meant to judge.

    Returns {'votes': {'total': int, 'unresolved': int}, 'sponsorships': {'total': int,
    'unresolved': int}}. Either total can be 0 for a jurisdiction with no votes or no
    person-sponsorships imported yet -- the caller decides what an empty population means
    (not-applicable), not this function.

    OPEN-261 ("Add a probe/QA gate for unresolved voter attribution") named this gap first and, as
    of OPEN-445, is still open with no implementation anywhere in this repo. OPEN-445 builds the
    real measurement here because its own acceptance criteria require a working, numeric gate
    end-to-end; OPEN-261 should import this function rather than duplicate it.
    """
    cur = conn.cursor()
    cur.execute(
        f"SELECT count(*), count(*) FILTER (WHERE {_UNRESOLVED_VOTE}) {_JURISDICTION_PERSON_VOTES}",
        (ocd_jurisdiction_id(st),),
    )
    votes_total, votes_unresolved = cur.fetchone()

    cur.execute(
        """
        SELECT count(*), count(*) FILTER (WHERE bs.person_id IS NULL)
        FROM opencivicdata_billsponsorship bs
        JOIN opencivicdata_bill b ON b.id = bs.bill_id
        JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
        WHERE ls.jurisdiction_id = %s AND bs.entity_type = 'person'
        """,
        (ocd_jurisdiction_id(st),),
    )
    sponsorships_total, sponsorships_unresolved = cur.fetchone()

    return {
        "votes": {"total": votes_total, "unresolved": votes_unresolved},
        "sponsorships": {"total": sponsorships_total, "unresolved": sponsorships_unresolved},
    }


def unresolved_voter_names(conn, st):
    """OPEN-855: Gate 1's vote rule (above), per session and per printed name, for the after-load alert in ddp-sync
    (it runs `unmatched-voters.py`, which prints this as JSON).

    Returns {'sessions': {session_identifier: {'total': int, 'unresolved': int}}, 'names': [{'session': str,
    'name': str, 'count': int}, ...]}: every session with at least one vote row, and every voter_name left unresolved
    in a session with its number of vote rows, most first. A blank or missing name is reported as ''."""
    cur = conn.cursor()
    cur.execute(
        f"""
        SELECT ls.identifier, count(*), count(*) FILTER (WHERE {_UNRESOLVED_VOTE}) {_JURISDICTION_PERSON_VOTES}
        GROUP BY ls.identifier
        """,
        (ocd_jurisdiction_id(st),),
    )
    sessions = {sid: {"total": total, "unresolved": unresolved} for sid, total, unresolved in cur.fetchall()}
    cur.execute(
        f"""
        SELECT ls.identifier, coalesce(pv.voter_name, ''), count(*) {_JURISDICTION_PERSON_VOTES}
        AND {_UNRESOLVED_VOTE}
        GROUP BY 1, 2
        ORDER BY 3 DESC, 1, 2
        """,
        (ocd_jurisdiction_id(st),),
    )
    names = [{"session": sid, "name": name, "count": count} for sid, name, count in cur.fetchall()]
    return {"sessions": sessions, "names": names}


def accepted_unmatched_names(state, manifest_path=MANIFEST_PATH):
    """The state's `quality.accepted_unmatched_voters` from jurisdictions.yaml (OPEN-855). A manifest that is missing or
    does not validate accepts nothing: the alert then says more, never less."""
    from validate_jurisdictions import load_and_validate

    manifest, problems = load_and_validate(manifest_path)
    if problems or not isinstance(manifest, dict):
        return set()
    return set(((manifest.get(state) or {}).get("quality") or {}).get("accepted_unmatched_voters") or [])


def unmatched_voters_result(state, database_url, connect=None, manifest_path=MANIFEST_PATH):
    """OPEN-881: the one place the after-load unmatched-voter JSON is made. `unmatched-voters.py` (a command line, printed
    to stdout) and `cloud_unmatched_voters.py` (the Fargate task ddp-sync launches, written to S3) both call this, so
    the query (`unresolved_voter_names`) and the `accepted` marks cannot drift apart. Read-only session. Raises on any
    database failure; the callers print only the exception's type, never `database_url`."""
    if connect is None:
        import psycopg2

        connect = psycopg2.connect
    conn = connect(database_url)
    try:
        conn.set_session(readonly=True)
        result = unresolved_voter_names(conn, state)
    finally:
        conn.close()
    accepted = accepted_unmatched_names(state, manifest_path)
    for entry in result["names"]:
        entry["accepted"] = entry["name"] in accepted
    return {"state": state, **result}


# ── Failed whole-chamber votes with no passage label (OPEN-1342) ─────────────────────────────────────────
# ADVISORY only: a list for a person to judge, never a gate. Trial counts are not verified gaps.
# A "whole chamber" vote is told apart from a committee vote by how many voters are named on it; the cutoff
# below is a HEURISTIC (a small chamber or a committee-of-the-whole vote can fall on the wrong side), not a rule.
WHOLE_CHAMBER_MIN_NAMED_VOTERS = 10
# Substring matches on the motion text, case-insensitive; "pass" also reads "passage", "adopt" reads "adopting".
_PASSAGE_WORDS = ("pass", "adopt", "concur", "third reading", "final", "reject", "defeat", "not agree")
_NOT_PASSAGE_WORDS = ("amendment", "rule", "committee", "tabling", "reconsideration", "recommit")

_UNLABELLED_FAILED_CHAMBER_VOTES = """
        SELECT b.identifier, ls.identifier, ve.start_date, ve.motion_text,
               (SELECT count(*) FROM opencivicdata_personvote pv WHERE pv.vote_event_id = ve.id
                  AND coalesce(pv.voter_name, '') <> '')
        FROM opencivicdata_voteevent ve
        JOIN opencivicdata_organization o ON o.id = ve.organization_id
        JOIN opencivicdata_bill b ON b.id = ve.bill_id
        JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
        WHERE ls.jurisdiction_id = %s
          AND ve.result = 'fail'
          AND o.classification IN ('upper', 'lower')
          AND coalesce(array_length(ve.motion_classification, 1), 0) = 0
        ORDER BY ve.start_date, b.identifier
"""


def _tidy(text):
    return " ".join((text or "").split())


def is_unlabelled_failed_passage_candidate(motion_text, named_voters, min_named_voters=WHOLE_CHAMBER_MIN_NAMED_VOTERS):
    """The text and voter-count half of the rule (the failed / chamber / empty-label half is the query's):
    enough named voters, a passage-like word, and none of the not-passage words."""
    text = _tidy(motion_text).lower()
    return (named_voters >= min_named_voters
            and any(w in text for w in _PASSAGE_WORDS)
            and not any(w in text for w in _NOT_PASSAGE_WORDS))


def vote_wording_pattern(motion_text):
    """The wording with the chamber prefix, page numbers ('#2837'), tally tokens (Y9, N11, A1, E3) and
    other digits taken out, so the same wording on different bills and days is one pattern."""
    text = _tidy(motion_text)
    text = re.sub(r"^\([A-Za-z]\)\s*", "", text)
    text = re.sub(r"#\s*\d*", " ", text)
    text = re.sub(r"\b[A-Za-z]\d+\b", " ", text)
    text = re.sub(r"\d+", " ", text)
    return _tidy(text)


def unlabelled_failed_chamber_votes(conn, st, min_named_voters=WHOLE_CHAMBER_MIN_NAMED_VOTERS):
    """Read-only. Vote events of the jurisdiction that failed, by a whole chamber (upper or lower, at least
    `min_named_voters` named voters), with an empty motion_classification, and whose text reads like a passage
    vote and not like an amendment, rule, committee, tabling, reconsideration or recommit. Returns dicts
    {bill, session, date, text, voters} (text with its whitespace tidied)."""
    cur = conn.cursor()
    cur.execute(_UNLABELLED_FAILED_CHAMBER_VOTES, (ocd_jurisdiction_id(st),))
    return [
        {"bill": bill, "session": session, "date": date, "text": _tidy(text), "voters": voters}
        for bill, session, date, text, voters in cur.fetchall()
        if is_unlabelled_failed_passage_candidate(text, voters, min_named_voters)
    ]


def unlabelled_failed_votes_summary(conn, st):
    """{"events": N, "patterns": [{"pattern", "count", "bill", "date", "text"}, ...]}, the biggest pattern first,
    each with one sample (its first event by date). The one function behind quality_check.py's --structural
    section and verify-jurisdiction's probe report."""
    groups = {}
    for ev in unlabelled_failed_chamber_votes(conn, st):
        key = vote_wording_pattern(ev["text"])
        if key not in groups:
            groups[key] = {"pattern": key, "count": 0, "bill": ev["bill"], "date": ev["date"], "text": ev["text"]}
        groups[key]["count"] += 1
    patterns = sorted(groups.values(), key=lambda g: (-g["count"], g["pattern"]))
    return {"events": sum(g["count"] for g in patterns), "patterns": patterns}


def unlabelled_failed_votes_lines(summary):
    """The advisory as plain lines (no bullets, no colour) for both printers."""
    if not summary["patterns"]:
        return ["none"]
    lines = [f"{summary['events']} event(s) in {len(summary['patterns'])} wording pattern(s); judge each pattern "
             "once: passage (then a motion-rules block change) or not passage. Not verified as gaps; the "
             f"{WHOLE_CHAMBER_MIN_NAMED_VOTERS}-named-voter cutoff is a heuristic."]
    for g in summary["patterns"]:
        lines.append(f"{g['count']} x {g['pattern']!r}; sample: {g['bill']} {g['date']} {g['text']!r}")
    return lines
