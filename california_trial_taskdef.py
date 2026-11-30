#!/usr/bin/env python3
"""OPEN-1017: turn the live `ddp-scrapers` task definition into the throwaway `ddp-scrapers-ca-trial` one.

    california_trial_taskdef.py <current.json> <out.json> <image-tag>

The new definition is the current one (same roles, logs, network mode, environment and secrets) with a different family,
the California trial image tag, and a size big enough for the dump: the database and the unzipped data live in the task's
temporary disk. Nothing is registered here (deploy-california-trial.sh does that, run by a person).

Same rule as OPEN-639: this is a collection-type task, so it must NEVER carry the database login (RDS_* or DATABASE_URL).
If the definition it is copied from does, it refuses. Sizes can be changed with CA_TRIAL_CPU, CA_TRIAL_MEMORY (MiB) and
CA_TRIAL_STORAGE_GIB (Fargate allows 21 to 200); the defaults are a first guess to be measured. Upstream Open States runs
California in 4 GB and 0.5 vCPU on its own infrastructure, but that is not a measurement of ours."""

import copy
import json
import os
import sys

FAMILY = "ddp-scrapers-ca-trial"
CONTAINER = "scraper"
DROP = ["taskDefinitionArn", "revision", "status", "requiresAttributes", "compatibilities",
        "registeredAt", "registeredBy", "deregisteredAt"]
DEFAULT_CPU, DEFAULT_MEMORY, DEFAULT_STORAGE_GIB = "2048", "8192", 50


def carries_login(container):
    """Any RDS_* name or DATABASE_URL, as a secret or a plain setting (ECS exposes both as environment variables)."""
    names = [x["name"] for x in container.get("secrets", []) + container.get("environment", [])]
    return any(n.startswith("RDS_") or n == "DATABASE_URL" for n in names)


def trial_task_definition(current, tag, env=None):
    env = os.environ if env is None else env
    td = copy.deepcopy(current)
    # the login rule covers EVERY container of the definition, and the image is replaced on the scraper container by name
    # (the container probe-on-fargate and the launchers address as "scraper"), never on whichever comes first
    if any(carries_login(c) for c in td["containerDefinitions"]):
        raise SystemExit("the definition to copy carries RDS_* or DATABASE_URL entries; the trial task must never hold the "
                         "database login (OPEN-639). Nothing was written.")
    scraper = [c for c in td["containerDefinitions"] if c.get("name") == CONTAINER]
    if len(scraper) != 1:
        raise SystemExit(f"the definition to copy must have exactly one container named {CONTAINER!r}; nothing was written.")
    container = scraper[0]
    storage = int(env.get("CA_TRIAL_STORAGE_GIB", DEFAULT_STORAGE_GIB))
    if not 21 <= storage <= 200:
        raise SystemExit("CA_TRIAL_STORAGE_GIB must be between 21 and 200 (Fargate's limits)")
    for key in DROP:
        td.pop(key, None)
    td["family"] = FAMILY
    td["cpu"] = str(env.get("CA_TRIAL_CPU", DEFAULT_CPU))
    td["memory"] = str(env.get("CA_TRIAL_MEMORY", DEFAULT_MEMORY))
    td["ephemeralStorage"] = {"sizeInGiB": storage}
    container["image"] = container["image"].rsplit(":", 1)[0] + ":" + tag
    return td


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    cur, out, tag = sys.argv[1:]
    with open(cur) as f:
        new = trial_task_definition(json.load(f), tag)
    with open(out, "w") as f:
        json.dump(new, f, indent=2)
    print(f"{FAMILY}: image {new['containerDefinitions'][0]['image']}, cpu {new['cpu']}, memory {new['memory']} MiB, "
          f"temporary disk {new['ephemeralStorage']['sizeInGiB']} GiB")
