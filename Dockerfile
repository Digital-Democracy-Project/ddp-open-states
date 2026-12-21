# OPEN-200: containerizes cloud_collector.py (OPEN-201) plus the real os-update toolchain --
# not a standalone stand-in. OPEN-200's own scope calls this out explicitly: "The real unit is
# os-update <state> --scrape bills, carrying pupa/OCD, Django models and a hard pydantic<2
# pin ... not a standalone program."
#
# Mirrors activate.sh's documented rebuild recipe for the toolchain venv exactly:
#   "$(uv python find 3.13)" -m venv .venv && .venv/bin/pip install 'pip<24.1' \
#     && .venv/bin/pip install --no-deps -r requirements-openstates.txt
# plus an editable install of openstates-core from DDP's fork (requirements-openstates.txt's
# own header explains why openstates itself is never pinned in that file) and openstates-
# scrapers on PYTHONPATH -- checked against activate.sh 2026-08-28: that package is NOT pip-
# installed at all in the real venv (`pip show openstates-scrapers` there returns nothing).
# activate.sh instead points PYTHONPATH straight at its `scrapers/` subdirectory. Worth
# knowing before "fixing" this: an editable pip install of that package fails outright here --
# its pyproject.toml declares the pre-poetry-core `requires = ["poetry>=0.12"]` backend, which
# has no native PEP 660 editable-install support, and pip's setup.py-develop fallback then
# collides with modern setuptools' flat-layout package-discovery strictness (two top-level
# dirs, `scrapers` and `scrapers_next`). That is a real, separate, pre-existing packaging
# defect in the fork worth its own ticket -- not something to route around by patching
# packaging metadata in this PR. PYTHONPATH is not a workaround for it; it is simply how this
# pipeline has always run that package.
#
# Two-stage build: the builder stage needs git and compilers for any package requirements-
# openstates.txt has no prebuilt wheel for; the final image carries only the venv and this
# repo's own runner, per the fargate draft's "no local filesystem assumptions" / small-image
# requirements.
#
# python:3.13 (OPEN-515, 2026-11-13): the version upstream openstates-core and both DDP forks now
# require. History: 3.9-slim (Debian 11 "bullseye") was dropped 2026-09-10 because it froze
# poppler-utils at a five-year-old release that mis-extracted text from valid PDFs; 3.10 was then
# chosen as the ceiling on the belief that Django 3.2.14 (still pinned upstream) could not go past
# it. Upstream itself now runs Django 3.2.14 on 3.13, with `legacy-cgi` standing in for the `cgi`
# module 3.13 removed (Django 3.2 imports it) -- requirements-openstates.txt carries the same pin.
# Bookworm (Debian 12) is kept, so the apt packages below stay on the same release as before.

FROM python:3.13-slim-bookworm AS builder

# git: clones the two forks below. build-essential/libxml2-dev/libxslt-dev/libssl-dev: in case
# a package in requirements-openstates.txt (lxml, cryptography) has no prebuilt wheel for this
# platform and falls back to a source build -- cheap to include, expensive to discover missing.
RUN apt-get update && apt-get install -y --no-install-recommends \
        git build-essential libxml2-dev libxslt1-dev libssl-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /build

COPY requirements-openstates.txt .
RUN python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir 'pip<24.1' \
    && /opt/venv/bin/pip install --no-cache-dir --no-deps -r requirements-openstates.txt

# Cloned via a BuildKit secret (a GitHub PAT) so the credential is never written into an image
# layer -- the fargate draft's "no credentials baked into the image" requirement, applied to
# the build step too, not just the runtime container. Usage:
#   DOCKER_BUILDKIT=1 docker build --secret id=github_token,env=GITHUB_PERSONAL_ACCESS_TOKEN .
#
# `main`, not a "local-patches" branch: requirements-openstates.txt's own header comment refers
# to one, but checked 2026-08-28 against both live DDP forks -- neither has ever had a branch
# by that name, and the checkout actually installed from is on `main`. That comment is stale;
# worth a one-line fix there too, noted rather than silently carried forward here.
# Cloned straight to /opt, the SAME path they live at in the final image below -- not /build.
# pm-review caught two real bugs in the earlier version of this step, both from cloning to a
# builder-only path and copying the checkout (not just the installed package) across stages:
#   1. A PEP 660 editable install of openstates-core records an absolute path back to its
#      source checkout (a .pth/finder, not a copy of the code). If that path is /build/... and
#      the final image only has /opt/..., the import silently breaks in the stage that matters.
#      Cloning to the final path directly makes the recorded path correct by construction,
#      rather than trusting a path rewrite that has to be remembered forever.
#   2. `git clone` records the token-bearing HTTPS URL in .git/config. The secret mount keeps
#      the token out of the RUN layer itself, but the CHECKOUT it produces still contains it --
#      and the previous version of this file copied the whole checkout, .git included, into
#      the final image. Removing .git right after the install (still in the builder stage, so
#      it never occupies a final-image layer) is what actually keeps the token out, not the
#      secret mount alone.
# OPEN-1478: the scrapers commit is written the same way, to /opt/openstates-scrapers/DDP_SCRAPERS_COMMIT, so cloud_collector's
# start-up line can name it.
# OPEN-579: the core commit is written to /opt/openstates-core/DDP_CORE_COMMIT before .git is deleted, so the
# image records which core it carries (check-core-pin-drift.py compares it with the core installed in api-v3).
ARG OPENSTATES_CORE_REF=main
ARG OPENSTATES_SCRAPERS_REF=main
# OPEN-1148: OPENSTATES_CORE_REF is a branch, a tag or a full 40-character commit sha (the release script's DDP_CORE_REF).
# `git clone --branch` takes no sha, so a sha is fetched into an empty repo and checked out, and the build stops unless
# the checked-out commit IS that sha. The token goes only on the fetch/clone URL, never into the repo's config.
RUN --mount=type=secret,id=github_token \
    TOKEN=$(cat /run/secrets/github_token) && \
    CORE_URL="https://x-access-token:${TOKEN}@github.com/Digital-Democracy-Project/openstates-core.git" && \
    if printf '%s' "$OPENSTATES_CORE_REF" | grep -Eq '^[0-9a-f]{40}$'; then \
        git init -q /opt/openstates-core && \
        git -C /opt/openstates-core fetch -q --depth 1 "$CORE_URL" "$OPENSTATES_CORE_REF" && \
        git -C /opt/openstates-core checkout -q FETCH_HEAD && \
        [ "$(git -C /opt/openstates-core rev-parse HEAD)" = "$OPENSTATES_CORE_REF" ]; \
    else \
        git clone --branch "$OPENSTATES_CORE_REF" --depth 1 "$CORE_URL" /opt/openstates-core; \
    fi && \
    git clone --branch "$OPENSTATES_SCRAPERS_REF" --depth 1 \
        "https://x-access-token:${TOKEN}@github.com/Digital-Democracy-Project/openstates-scrapers.git" \
        /opt/openstates-scrapers && \
    git -C /opt/openstates-core rev-parse HEAD > /opt/openstates-core/DDP_CORE_COMMIT && \
    git -C /opt/openstates-scrapers rev-parse HEAD > /opt/openstates-scrapers/DDP_SCRAPERS_COMMIT && \
    rm -rf /opt/openstates-core/.git /opt/openstates-scrapers/.git

# Editable install for openstates-core only (so DDP's patches take effect, exactly as this
# repo's own venv does it -- see requirements-openstates.txt's header). Verified 2026-08-28:
# builds and installs cleanly, `os-update --help` runs from it immediately afterward -- and,
# after this fix, verified again from the FINAL stage specifically (see PR), since that is the
# copy that matters and the earlier verification only checked the builder stage.
RUN /opt/venv/bin/pip install --no-cache-dir --no-deps -e /opt/openstates-core


FROM python:3.13-slim-bookworm

# poppler-utils: provides `pdftotext`, invoked as a subprocess at RUNTIME by spatula (fl/bills.py's
# SubjectPDF page, openstates-scrapers) -- not a build-time dependency, so it belongs in this final
# stage, not the builder's apt-get above. Found missing by actually running a real FL scrape here
# (2026-08-29): FileNotFoundError: 'pdftotext', after do_update() got past every network call
# cleanly -- the fetch worked, the CLI to parse what it fetched was simply never installed.
# mdbtools: provides `mdb-export`, invoked as a subprocess at RUNTIME by New Mexico's bill scraper
# (nm/bills.py reads the legislature's Microsoft Access file with it). Found missing by the all-states
# probe on Fargate (OPEN-460, 2026-10-31): FileNotFoundError: 'mdb-export', which left NM RED for a
# reason that has nothing to do with the state's site.
# tesseract-ocr + tesseract-ocr-eng: the OCR program (and its English data) that openstates-core's text step runs as a
# subprocess (openstates/fulltext/ocr.py, OPEN-1642) to read scanned, image-only PDFs: Colorado's 273 "Signed Act" copier
# scans. Without it an opted-in state's scan stays an empty row; with it installed nothing else changes (a PDF is OCRed
# only when its own text is next to nothing and its state opts in). poppler-utils' `pdftoppm`, also needed, is above.
# xvfb + xauth: a virtual screen for the probe's opt-in headed browser (verify-jurisdiction --browser-headed, OPEN-1634). docker-entrypoint.sh
# runs the task under `xvfb-run -a` ONLY when that flag is in the command; `xvfb-run` needs xauth, which --no-install-recommends would leave out.
RUN apt-get update && apt-get install -y --no-install-recommends \
        poppler-utils \
        tesseract-ocr \
        tesseract-ocr-eng \
        mdbtools \
        xvfb \
        xauth \
    && rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 1000 scraper && useradd --uid 1000 --gid scraper --shell /bin/bash --create-home scraper

COPY --from=builder /opt/venv /opt/venv
COPY --from=builder /opt/openstates-core /opt/openstates-core
COPY --from=builder /opt/openstates-scrapers /opt/openstates-scrapers

# fl_cookies.py's WAF warm-up launches a real Chromium via Playwright IN this same process
# (unlike MI's design, which only ever reads a cookie someone else already minted -- see
# cloud_collector.py's own _MI_WAF_COOKIE_GLOB comment -- FL has no such external-mint path).
# `playwright==1.60.0` (requirements-openstates.txt) installs the PYTHON PACKAGE only; the
# actual browser binary is a separate download this Dockerfile never ran, found missing by
# actually launching FL here (2026-08-29): `BrowserType.launch: Executable doesn't exist`.
# PLAYWRIGHT_BROWSERS_PATH is set explicitly (rather than the default ~/.cache/ms-playwright)
# because this install runs as root, before USER scraper below switches to the uid the browser
# actually launches under later -- the default path would install into /root's cache, which
# the non-root runtime user can't read. --with-deps pulls Chromium's own OS-level shared
# libraries (fonts, NSS, etc.) that the slim base image does not carry, so the binary can actually
# start rather than fail on a missing .so a moment after this step reports success.
ENV PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers
RUN /opt/venv/bin/playwright install --with-deps chromium \
    && chmod -R a+rX /opt/pw-browsers

# OPEN-1037: intermediate certificates a legislature's server does not send (ilga.gov: "unable to get local issuer
# certificate"). Ramon, 2026-11-30: trust the missing intermediate, check stays on for every site, no exception. Every
# *.pem in scraper-extra-ca/ is appended to the certifi bundle requests uses (see scraper-extra-ca/README.md). An empty
# directory changes nothing.
COPY scraper-extra-ca/ /tmp/scraper-extra-ca/
RUN for f in /tmp/scraper-extra-ca/*.pem; do \
        [ -e "$f" ] || continue; \
        cat "$f" >> "$(/opt/venv/bin/python -c 'import certifi; print(certifi.where())')"; \
    done; \
    rm -rf /tmp/scraper-extra-ca

WORKDIR /app
# cloud_archiver.py (OPEN-192, reopened) and cloud_text_extract.py (OPEN-268) share this image
# rather than needing their own build -- same installed openstates-core, same boto3, same
# S3_BILL_ARCHIVE_BUCKET constant. Selected at task-launch time via docker-entrypoint.sh's
# RUNNER_SCRIPT env var, not a separate image/task definition.
#
# backfill-vote-person-resolution.py (VOTEBOT-7/OPEN-2 recurrence) is already a complete,
# directly-executable script (argparse --dry-run, connects via DATABASE_URL when set) -- unlike
# cloud_text_extract.py it needs no separate thin runner wrapper, so RUNNER_SCRIPT can point at
# it directly. open304-add-lis-identifiers.py (OPEN-304) is the same shape -- a one-off,
# idempotent, safe-to-re-run data patch, same DATABASE_URL convention.
# verify-jurisdiction (OPEN-458) is the onboarding probe; RUNNER_SCRIPT=verify-jurisdiction with `<state> --fargate`
# runs it here so a state's website sees a cloud IP, with no database. It only reads the installed scrapers --
# and, since OPEN-464, jurisdictions.yaml/validate_jurisdictions.py (fargate_refusal() loads the manifest to
# read waf.fargate_safe instead of a hard-coded refused-states set; without these two files copied in, every
# Fargate probe would find no manifest and fail closed for every state, not just the ones that should refuse).
# It also imports qa_primitives.py (OPEN-445), so that file must be in this COPY too.
# cloud_loader.py (OPEN-633) is the load half of a cloud run: RUNNER_SCRIPT=cloud_loader.py with
# `<state> <run_id> [session=...]` imports one collected run into RDS as its own Fargate task, so
# ddp-sync no longer needs openstates-core to run the load itself.
# cloud_unmatched_voters.py (OPEN-881) is the after-load unmatched-voter check as a task: RUNNER_SCRIPT=cloud_unmatched_voters.py
# with `<state> <run_id>` writes the JSON to S3 for ddp-sync to read (the query is qa_primitives.unmatched_voters_result, above).
# cloud_people_refresh.py (OPEN-882) is the weekly people refresh as a task: RUNNER_SCRIPT=cloud_people_refresh.py with
# `<run_id> <state>[,<state>...]` downloads the (public) people repo at start and runs `os-people to-database` per state, writing
# a per-state JSON result to S3 for ddp-sync to read.
# cloud_session_list_check.py (OPEN-1475) is the read-only session-list pre-flight as a task (RUNNER_SCRIPT=cloud_session_list_check.py,
# `<run_id> <state>[,<state>...]`): core's check_session_list() per state, a per-state JSON result to S3; no database login.
# insert-nh-docket-versions.py + nh-insert-task.py (OPEN-1734/OPEN-1030): the held NH insert-only tool and its one-off task runner
# (RUNNER_SCRIPT=nh-insert-task.py, `<memory folders> --state NH ...`): the task's DATABASE_URL comes from apply_rds_task_secret,
# the scrapers are at /opt/openstates-scrapers (the runner passes that as --scrapers). Nothing runs unless a task is launched.
# insert-nh-widen-links.py (OPEN-1774) is run the same way: command `widen-links --state NH ...` (no saved pages).
# fix-sponsor-words.py (OPEN-1791) likewise: command `sponsor-words --states CA,IN,CO,NV ...` (database only; needs the core of OPEN-1791).
# relabel-nh-amend-links.py (OPEN-1790): command `relabel-amend --state NH ...` (database only: no pages, no scrapers).
# rematch-sponsor-chamber.py (OPEN-1792): command `sponsor-chamber --state NC ...` (database only; needs the core of OPEN-1792).
COPY cloud_collector.py legiscan_dataset.py cloud_archiver.py cloud_loader.py cloud_unmatched_voters.py cloud_people_refresh.py cloud_session_list_check.py cloud_text_extract.py backfill-vote-person-resolution.py open304-add-lis-identifiers.py verify-jurisdiction jurisdictions.yaml validate_jurisdictions.py qa_primitives.py import-summary.sh insert-nh-docket-versions.py insert-nh-widen-links.py relabel-nh-amend-links.py fix-sponsor-words.py rematch-sponsor-chamber.py nh-insert-task.py docker-entrypoint.sh ./
RUN chmod +x docker-entrypoint.sh

# Found live 2026-09-09: cloud_archiver.py's archive_bill_versions() (openstates-core) creates
# /app/_archive/bills/raw/<state>/... at runtime to stage a fetched document before uploading it
# to S3. /app itself was root-owned (WORKDIR/COPY above run before USER scraper switches to the
# non-root runtime uid), so every one of those writes failed with `PermissionError: [Errno 13]
# Permission denied: '/app/_archive'` -- and openstates-core's own exception handling for that
# specific failure logs a line and continues without incrementing any counter, so it never
# showed up as fetch_errors either. Every jurisdiction's archive run today looked clean
# (archived=0) while silently discarding every document it had just fetched. Owning /app itself
# is enough -- scraper creates _archive and everything nested under it at runtime, so those
# inherit correct ownership automatically; no need to pre-create the directory here.
RUN chown -R scraper:scraper /app

ENV PATH="/opt/venv/bin:$PATH"
# Not pip-installed -- see the builder stage's note. This is the same PYTHONPATH activate.sh
# sets for the real pipeline, pointed at the cloned checkout's own scrapers/ subdirectory.
ENV PYTHONPATH="/opt/openstates-scrapers/scrapers"
ENV PYTHONUNBUFFERED=1
# OPEN-555: openstates-core's manifest_value() (the WAF fetch limits) and the scrapers (MI/FL limits, UT's session-list
# retry, MA's Speaker table, NC's bare-key session) read their per-state values from this copy of the manifest, each
# falling back to its old constant. Named here so the answer does not depend on the working directory.
ENV DDP_JURISDICTIONS_MANIFEST=/app/jurisdictions.yaml

USER scraper

# SIGTERM handling per the draft's Phase 1: exec form + no shell wrapper, so a container stop
# signals cloud_collector.py's own process directly rather than a shell that swallows it.
ENTRYPOINT ["./docker-entrypoint.sh"]
