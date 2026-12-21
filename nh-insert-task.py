#!/usr/bin/env python3
"""
OPEN-1734: runs insert-nh-docket-versions.py inside a one-off scrapers-image task (RUNNER_SCRIPT=nh-insert-task.py).

The image's entrypoint runs `python3 /app/$RUNNER_SCRIPT <command>` and a task override can only change the command, so
the steps the tool needs first live here: fetch the probe tarballs from the memory bucket, put their saved docket pages
into one folder, build DATABASE_URL from the task definition's own RDS secret (cloud_collector.apply_rds_task_secret, so
the connection string is never passed or printed), then call the tool's own main() with the remaining arguments. It adds
nothing to what the tool does: without --commit the tool is a dry run in a read-only database session.

Usage:  python3 nh-insert-task.py FOLDER[,FOLDER...] TOOL_ARGS...     (no --pages / --scrapers: they are set here)
        python3 nh-insert-task.py widen-links TOOL_ARGS...              (OPEN-1774: runs insert-nh-widen-links.py, which reads no saved
          pages and fetches no tarball; only --scrapers is set here; the preflight marker and the way-back upload are the same)
        python3 nh-insert-task.py relabel-amend TOOL_ARGS...            (OPEN-1790: runs relabel-nh-amend-links.py, database only:
          no pages, no tarball, no --scrapers; the preflight marker and the way-back upload are the same)
  FOLDER: a probe's folder in MEMORY_BUCKET holding sample.tar.gz; only its `_probe/nh/bill-pages/page_*.html` are read.
  The same page file name in two folders is refused (the folders must not overlap).
With --commit the tool's way-back folder (--list; this runner picks /tmp/nh-wayback-<run id> when none is given) is uploaded
to MEMORY_BUCKET under nh-insert-wayback/<YYYYMMDD>/<run id>/ when the tool ends, however it ends (the task's disk is thrown
away, so the undo list would be lost). Before the tool runs, on any run, a small preflight.ok marker is written to the same
prefix (so a dry run proves the task role can WRITE it; a failed write exits 3 before anything is saved); a dry run uploads
nothing else. If the upload fails the task FAILS (exit 3, "WAY-BACK NOT SAVED"), even when the commit succeeded: the rows
are then written with no undo file; the printed lines are the record.
        python3 nh-insert-task.py sponsor-words TOOL_ARGS...            (OPEN-1791: runs fix-sponsor-words.py, database only: no saved
          pages, no scrapers, no network; same preflight marker and way-back upload: sponsorships_before.csv, undo.sql)
        python3 nh-insert-task.py sponsor-chamber TOOL_ARGS...          (OPEN-1792: runs rematch-sponsor-chamber.py, database only:
          no saved pages, no scrapers, no network; same preflight marker and way-back upload: sponsorships_before.csv, undo.sql)
Exit: 2 = could not set up (nothing run); 3 = way-back not saved or preflight write failed; otherwise the tool's own exit status.
"""
import datetime
import importlib.util
import os
import re
import sys
import tarfile
import tempfile
import uuid

import boto3

HERE = os.path.dirname(os.path.abspath(__file__))
SCRAPERS = "/opt/openstates-scrapers"
INNER = "_probe/nh/bill-pages/"


def fetch_pages(memory, folders, dest):
    """Fetch each folder's sample.tar.gz and extract its saved docket pages flat into dest; returns the count."""
    names = set()
    for folder in folders:
        tgz = os.path.join(dest, "download.tgz")
        got = memory.fetch(f"{folder}/sample.tar.gz", tgz)
        if got != "found":
            raise RuntimeError(f"{folder}/sample.tar.gz: {got}")
        with tarfile.open(tgz) as tar:
            for m in tar.getmembers():
                name = m.name.lstrip("./")
                rest = name[len(INNER):]
                if not (m.isfile() and name.startswith(INNER) and rest.startswith("page_") and rest.endswith(".html")
                        and "/" not in rest):
                    continue
                base = rest
                if base in names:
                    raise RuntimeError(f"{base} is in two folders")
                names.add(base)
                with open(os.path.join(dest, base), "wb") as out:
                    out.write(tar.extractfile(m).read())
        os.remove(tgz)
    return len(names)


def upload_wayback(memory, directory, key_prefix):
    """Upload every file of the way-back folder (and of its .partial twin, which the tool leaves if the commit's outcome is
    unknown); returns (files, bytes). Raises if any upload fails. An absent folder means the tool wrote nothing: (0, 0)."""
    files = total = 0
    for folder in (directory, f"{directory}.partial"):
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            path = os.path.join(folder, name)
            if os.path.islink(path):
                raise OSError(f"{name} in the way-back folder is a link")
            if os.path.isfile(path):
                sub = "partial/" if folder.endswith(".partial") else ""
                memory.store(path, f"{key_prefix}/{sub}{name}")
                files += 1
                total += os.path.getsize(path)
    return files, total


def save_wayback(memory, directory, key_prefix, committed=False):
    """True when the way-back is saved (or there was nothing to save); False, loudly, when it is not. `committed`: the
    tool ended with success, so a way-back folder holding undo.sql MUST exist."""
    try:
        files, total = upload_wayback(memory, directory, key_prefix)
        if committed and not os.path.isfile(os.path.join(directory, "undo.sql")):
            raise OSError("no undo.sql in the way-back folder of a run that reported success")
    except Exception as err:  # noqa: BLE001 -- any failure to save is the same loud answer
        print(f"WAY-BACK NOT SAVED ({type(err).__name__}): if the tool committed, the rows ARE written and there is no undo "
              "file; the tool's printed per-bill lines in this log are the record of what was added", file=sys.stderr)
        return False
    print(f"way-back uploaded: {files} files, {total} bytes, key prefix {key_prefix}")
    return True


def with_wayback_dir(args, run_id):
    """(tool args, the way-back directory) for a --commit run: the caller's --list, or one chosen here."""
    if "--list" in args and args.index("--list") + 1 < len(args):
        return args, args[args.index("--list") + 1]
    directory = f"/tmp/nh-wayback-{run_id}"
    return [*args, "--list", directory], directory


WIDEN = "widen-links"  # OPEN-1774: the first argument that selects insert-nh-widen-links.py instead of a folder list
SPONSOR_WORDS = "sponsor-words"  # OPEN-1791: selects fix-sponsor-words.py (stored sponsorship words; no pages, no --scrapers)
RELABEL = "relabel-amend"  # OPEN-1790: selects relabel-nh-amend-links.py (database only)
REMATCH = "sponsor-chamber"  # OPEN-1792: selects rematch-sponsor-chamber.py (database only; needs the core of OPEN-1792)


def main(argv):
    if len(argv) < 2 or argv[0].startswith("-"):
        print("usage: nh-insert-task.py FOLDER[,FOLDER...] TOOL_ARGS...  |  nh-insert-task.py widen-links|relabel-amend|sponsor-words|sponsor-chamber TOOL_ARGS...", file=sys.stderr)
        return 2
    widen = argv[0] == WIDEN
    relabel = argv[0] in (RELABEL, REMATCH)  # database only: no pages, no tarball, no --scrapers
    sponsor = argv[0] == SPONSOR_WORDS
    folders = [] if widen or relabel or sponsor else [f for f in argv[0].split(",") if f]
    if "--pages" in argv or "--scrapers" in argv or not os.environ.get("MEMORY_BUCKET"):
        print("ERROR: --pages/--scrapers are set here, and MEMORY_BUCKET is required", file=sys.stderr)
        return 2
    sys.path.insert(0, HERE)
    from cloud_collector import S3Memory, apply_rds_task_secret

    try:
        apply_rds_task_secret()  # sets DATABASE_URL from the task's secret before the tool reads it at import
        memory = S3Memory(boto3.client("s3"), os.environ["MEMORY_BUCKET"], "nh-insert")
        with tempfile.TemporaryDirectory(prefix="nh-pages-") as pages:
            count = 0 if widen or relabel or sponsor else fetch_pages(memory, folders, pages)
            print(f"saved pages found: {count}")
            tool_file = ("insert-nh-widen-links.py" if widen else "rematch-sponsor-chamber.py" if argv[0] == REMATCH
                         else "relabel-nh-amend-links.py" if relabel
                         else "fix-sponsor-words.py" if sponsor
                         else "insert-nh-docket-versions.py")
            spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, tool_file))
            tool = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(tool)
            args, wayback = argv[1:], None
            run_id = os.environ.get("RUN_ID", "")
            if not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", run_id) or run_id.startswith("."):
                run_id = f"{datetime.datetime.utcnow():%Y%m%dT%H%M%S}-{uuid.uuid4().hex[:8]}"
            if "--commit" in args:
                args, wayback = with_wayback_dir(args, run_id)
            today = datetime.datetime.utcnow()  # one clock read: the key date and the marker's date cannot disagree
            prefix = f"nh-insert-wayback/{today:%Y%m%d}/{run_id}"
            try:  # prove the task role can WRITE the way-back prefix before the tool runs (a dry run uploads nothing else)
                with tempfile.NamedTemporaryFile("w", suffix=".ok") as marker:  # not in `pages`: the tool reads that folder
                    marker.write(f"run {run_id} {today:%Y-%m-%d} {'commit' if wayback else 'dry'}\n")
                    marker.flush()
                    memory.store(marker.name, f"{prefix}/preflight.ok")
            except Exception as err:  # noqa: BLE001 -- any failure is the same answer: stop before the tool runs
                print(f"ERROR: way-back preflight write FAILED ({type(err).__name__}) for key prefix {prefix}; nothing was run "
                      "or saved", file=sys.stderr)
                return 3
            print(f"way-back preflight ok: {prefix}")
            code = 0
            try:
                tool.main(list(args) if relabel or sponsor else [*args, "--scrapers", SCRAPERS] if widen
                          else [*args, "--pages", pages, "--scrapers", SCRAPERS])
            except SystemExit as err:
                code = err.code if isinstance(err.code, int) else (print(err.code, file=sys.stderr) or 1)
            finally:  # also when the tool died after writing: the list is most needed then
                saved = wayback is None or save_wayback(memory, wayback, prefix, committed=code == 0)
            return code if saved else (code or 3)
    except (RuntimeError, ValueError, OSError, tarfile.TarError) as err:
        print(f"ERROR: {type(err).__name__}: {err}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
