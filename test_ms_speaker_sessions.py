"""OPEN-1389: every Mississippi session of the current term has a House Speaker in the manifest.

A House roll call prints the Speaker as "Mr. Speaker"; the ms scraper (scrapers/ms/voter_names.py)
names him from the manifest's votes.house_speaker_by_session, one line per session. A session with
no line leaves its "Mr. Speaker" votes with no person (20262E, 2 rows, 2026-12-08). Reads the real
checked-in manifest and, when the nested openstates-scrapers checkout is present, the sessions the
scraper really defines.
"""
import os
import re

import pytest
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
TERM_START = 2024  # the term whose Speaker the manifest names (2024-2027)


def _speakers():
    with open(os.path.join(HERE, "jurisdictions.yaml")) as f:
        manifest = yaml.safe_load(f)
    return {str(k): v for k, v in manifest["ms"]["votes"]["house_speaker_by_session"].items()}


def test_new_special_session_and_next_regular_session_have_a_speaker():
    speakers = _speakers()
    for session in ("20262E", "20263E", "2027"):
        assert speakers.get(session, "").strip(), session


def test_every_scraper_session_of_the_term_has_a_speaker():
    init = os.path.join(HERE, "openstates-scrapers", "scrapers", "ms", "__init__.py")
    if not os.path.exists(init):
        pytest.skip("nested openstates-scrapers checkout not present")
    identifiers = re.findall(r'"identifier":\s*"(\d{4}\w*)"', open(init).read())
    term = [i for i in identifiers if int(i[:4]) >= TERM_START]
    assert term, "no sessions read from the ms scraper"
    missing = [i for i in term if not _speakers().get(i, "").strip()]
    assert not missing, "ms sessions with no Speaker line in jurisdictions.yaml: %s" % missing
