# REQUEST (READ ONLY, NOT A GO; a listing, nothing to run or write): did the New Hampshire sponsor status-page probe of 12-18 save its pages? (OPEN-1030)

## What I need from you
The project manager launched a one-off probe task on 12-18 about 02:00 UTC to save the 51 New Hampshire bill status pages (the sponsor tool's inputs). The scraper login that launched it cannot read the bucket or the task log, so nobody knows whether it finished. Please read, once, read-only, and answer as counts and names only:
1. **List the scraper memory bucket folder `dev-probe-nh-sponsors-20261218/` (the run id is `probe-nh-20261218`; if it is not under that exact name, list folders starting `dev-probe-nh-sponsors`)**: the object names and sizes (like your `cc942ddc` listing of the earlier probe folders: `report.md`, `result.json`, `sample.tar.gz`?).
2. **If a `sample.tar.gz` (or pages) exists: how many status page files are in it (expected 51), and is there a `summary.json`?** (the sponsors mode needs a `summary.json`: a list of `{file, url, status, redirected_to}`; the earlier probe's tarballs had none.) Also the counts in `result.json`/`report.md` if they are small: pages saved, blocked/challenged (403/429/captcha), shell/empty pages: counts only, no page content.
3. **The task's outcome if you can read it without a new permission:** the ECS task `0529a9a30e5d44e5868e862bf505f8ed` exit status and its last log line (counts and the closing line only). If you cannot, say so.
Say plainly that you wrote and ran nothing.

## Not authorized
Any probe, fetch, import, copy or run; this note asks for a listing only. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
