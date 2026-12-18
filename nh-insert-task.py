#!/usr/bin/env python3
"""
OPEN-1734: runs insert-nh-docket-versions.py inside a one-off scrapers-image task (RUNNER_SCRIPT=nh-insert-task.py).

The image's entrypoint runs `python3 /app/$RUNNER_SCRIPT <command>` and a task override can only change the command, so
the steps the tool needs first live here: fetch the probe tarballs from the memory bucket, put their saved docket pages
into one folder, build DATABASE_URL from the task definition's own RDS secret (cloud_collector.apply_rds_task_secret, so
the connection string is never passed or printed), then call the tool's own main() with the remaining arguments. It adds
nothing to what the tool does: without --commit the tool is a dry run in a read-only database session.

Usage:  python3 nh-insert-task.py FOLDER[,FOLDER...] TOOL_ARGS...     (no --pages / --scrapers: they are set here)
  FOLDER: a probe's folder in MEMORY_BUCKET holding sample.tar.gz; only its `_probe/nh/bill-pages/page_*.html` are read.
  The same page file name in two folders is refused (the folders must not overlap).
Exit: 2 = could not set up (nothing run); otherwise the tool's own exit status.
"""
import importlib.util
import os
import sys
import tarfile
import tempfile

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


def main(argv):
    if len(argv) < 2 or argv[0].startswith("-"):
        print("usage: nh-insert-task.py FOLDER[,FOLDER...] TOOL_ARGS...", file=sys.stderr)
        return 2
    folders = [f for f in argv[0].split(",") if f]
    if "--pages" in argv or "--scrapers" in argv or not os.environ.get("MEMORY_BUCKET"):
        print("ERROR: --pages/--scrapers are set here, and MEMORY_BUCKET is required", file=sys.stderr)
        return 2
    sys.path.insert(0, HERE)
    from cloud_collector import S3Memory, apply_rds_task_secret

    try:
        apply_rds_task_secret()  # sets DATABASE_URL from the task's secret before the tool reads it at import
        memory = S3Memory(boto3.client("s3"), os.environ["MEMORY_BUCKET"], "nh-insert")
        with tempfile.TemporaryDirectory(prefix="nh-pages-") as pages:
            count = fetch_pages(memory, folders, pages)
            print(f"saved pages found: {count}")
            spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, "insert-nh-docket-versions.py"))
            tool = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(tool)
            try:
                tool.main([*argv[1:], "--pages", pages, "--scrapers", SCRAPERS])
            except SystemExit as err:
                return err.code if isinstance(err.code, int) else (print(err.code, file=sys.stderr) or 1)
    except (RuntimeError, ValueError, OSError, tarfile.TarError) as err:
        print(f"ERROR: {type(err).__name__}: {err}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
