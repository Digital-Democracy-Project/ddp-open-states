#!/usr/bin/env python3
"""OPEN-1522: the per-state task families that run on the SHARED image tag and hold only the secrets listed for them.

`deploy-scrapers-image.sh` registers, on every release: `ddp-scrapers`, `ddp-scrapers-db`, California's `ddp-scrapers-ca` (its own
image, own size: california_trial_taskdef.py) and each family in SHARED_IMAGE_FAMILIES below. A shared-image family is a copy of
the NEW `ddp-scrapers` revision (same image tag, roles, logs, size, plain entries) whose `secrets` are replaced by exactly its
allowlist: ECS gives every task of a definition all of its secrets (OPEN-639), so a key only one state reads goes on that state's
own family and on no other. It never carries the database login, and no plain entry that looks like a key.

The value of each allowed secret is an input, never a name or ARN written here: TASK_<NAME>_SECRET_ARN (a Secrets Manager ARN, or
`<arn>:<json-key>::` for one key of a multi-key secret), or, when that is not given, the entry the family already has (so a later
release moves the family to the new image without being told the secret again). Names only are ever printed; an ARN is `<arn>`.

    scraper_families.py names                                  # the family names this script builds (for the shell and the tests)
    scraper_families.py dry <ddp-scrapers.json> <tag> [<existing-family.json>]
        # prints what each shared-image family WOULD be (names only); writes and registers nothing; no AWS call
"""

import copy
import json
import os
import re
import sys

# code -> the family and its secret allowlist (NAMES only). Add a state here, and its manifest `scrape.task_family` may name it.
SHARED_IMAGE_FAMILIES = {
    "il": {"family": "ddp-scrapers-il", "secrets": ["LEGISCAN_API_KEY"]},  # OPEN-1522: the LegiScan key (named votes, OPEN-1421)
}
CONTAINER = "scraper"
CA_FAMILY = "ddp-scrapers-ca"  # built by california_trial_taskdef.py (its own image); listed so one place says what is built
DB_FAMILY = "ddp-scrapers-db"
NOT_FOUND = re.compile(r"\(ClientException\) when calling the DescribeTaskDefinition operation: Unable to describe task definition\.\s*\Z")
VALUE_FROM = re.compile(r"arn:aws[a-z-]*:secretsmanager:[a-z0-9-]+:\d{12}:secret:[A-Za-z0-9/_+=.@!-]+(:[^:\s]+::)?")
KEYLIKE = re.compile(r"(_KEY|SECRET|PASSWORD|TOKEN)")


def built_families():
    """Every family name a manifest's `scrape.task_family` may name (besides the shared `ddp-scrapers` itself)."""
    return {CA_FAMILY} | {s["family"] for s in SHARED_IMAGE_FAMILIES.values()}


def carries_login(container):
    names = [x["name"] for x in container.get("secrets", []) + container.get("environment", [])]
    return any(n.startswith("RDS_") or n == "DATABASE_URL" for n in names)


def _value_from(name, existing, env):
    var = "TASK_" + name + "_SECRET_ARN"
    given = env.get(var, "")
    if given:
        if not VALUE_FROM.fullmatch(given):
            raise SystemExit(var + " is not a Secrets Manager ARN, or ARN:json-key:: (the value is not printed)")
        return given
    for c in (existing or {}).get("containerDefinitions", []):
        for x in c.get("secrets", []):
            if x["name"] == name:
                return x["valueFrom"]
    return None


def family_task_definition(main, spec, existing=None, env=None):
    """(definition, message). The definition is None when a secret has no value yet (the family is then not registered)."""
    env = os.environ if env is None else env
    values = {n: _value_from(n, existing, env) for n in spec["secrets"]}
    missing = [n for n, v in values.items() if v is None]
    if missing:
        return None, (spec["family"] + ": NOT registered: set " + ", ".join("TASK_" + n + "_SECRET_ARN" for n in missing) +
                      " (the family does not exist yet, or has no entry for it)")
    td = copy.deepcopy(main)
    td["family"] = spec["family"]
    scraper = [c for c in td["containerDefinitions"] if c.get("name") == CONTAINER]
    if len(scraper) != 1:
        raise SystemExit(f"the definition to copy must have exactly one container named {CONTAINER!r}; nothing was written.")
    if any(carries_login(c) for c in td["containerDefinitions"]):
        raise SystemExit(spec["family"] + " would carry RDS_* or DATABASE_URL entries; it must never hold the database login (OPEN-639)")
    for c in td["containerDefinitions"]:
        c["secrets"] = [{"name": n, "valueFrom": values[n]} for n in spec["secrets"]] if c is scraper[0] else []
        if not c["secrets"]:
            del c["secrets"]
    keylike = sorted({x["name"] for c in td["containerDefinitions"] for x in c.get("environment", []) if KEYLIKE.search(x["name"])})
    if keylike:
        raise SystemExit(spec["family"] + " would carry plain entries that look like keys (" + ", ".join(keylike) +
                         "); move them into Secrets Manager first (OPEN-880). Nothing was written.")
    return td, describe(td)


def describe(td):
    """One line, names only: the image, the secret names (the ARN is never printed) and the plain environment names."""
    c = [c for c in td["containerDefinitions"] if c.get("name") == CONTAINER][0]
    return (td["family"] + ": image " + c["image"] + ", secrets " + (", ".join(x["name"] + " (<arn>)" for x in c.get("secrets", [])) or "(none)") +
            ", plain entries " + (", ".join(x["name"] for x in c.get("environment", [])) or "(none)") + "; RDS login: no")


def read_existing(prefix):
    """The family's current definition from <prefix>.json/.rc/.err (written by the shell), None if AWS says it does not exist."""
    if open(prefix + ".rc").read().strip() == "0":
        return json.load(open(prefix + ".json"))
    err = open(prefix + ".err").read()
    if not NOT_FOUND.search(err):
        raise SystemExit("could not read the family (not a \"does not exist\" answer), so it is not rebuilt: " + err.strip()[-300:])
    return None


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["names"]:
        print(*(s["family"] for s in SHARED_IMAGE_FAMILIES.values()), sep="\n")
    elif args[:1] == ["dry"] and len(args) in (3, 4):
        main = json.load(open(args[1]))
        c = [c for c in main["containerDefinitions"] if c.get("name") == CONTAINER][0]
        main["containerDefinitions"][main["containerDefinitions"].index(c)]["image"] = c["image"].rsplit(":", 1)[0] + ":" + args[2]
        existing = json.load(open(args[3])) if len(args) == 4 else None
        for spec in SHARED_IMAGE_FAMILIES.values():
            print(family_task_definition(main, spec, existing)[1])
    else:
        raise SystemExit(__doc__)
