# UPDATE (NOT A GO, nothing to run): Connecticut current facts, 2026-12-10 (OPEN-1031)

**What I need from you:** nothing. This only corrects numbers in my earlier Connecticut notes (rollout 446dcbeb, first scrape 86c6638). No go exists for Connecticut. Holds as written.

1. **Image:** newest registered is v166 = ddp-scrapers:163, -db:90, -ca:53, scrapers main 7762c2d6, core fcb67055 (PM note 0985ffa8; the PM's read, not a prod read). Replaces v164 (:161) in my first-scrape note. Gate A against 7762c2d6: #496 7a52d679, #503 d18a5947, #508 d4aaf88d all ancestors; `git diff 0d9f934c 7762c2d6 -- scrapers/ct` is empty. The go must name the image it intends.
2. **Rollout counts:** the California rider in 446dcbeb is gone: California is live on the host at 6d63a892 (report 82c6a69d). Measured on the Mac with `git merge-tree` of origin/main 85c77d01 and #675 head 4b84c92f: jurisdictions.yaml on main equals 6d63a892 (0 differing lines), so #675 on top is exactly **5 added / 5 removed**, all in the `ct:` block (status probing to scraping, load_on_fargate, archive.enabled, people_refresh, cloud_path), no riders. The dry run on the host reports the real lines.
3. **Unchanged:** people loaded (469, verified); #675 is an open held draft, CLEAN; first scrape before 2027-01-06 (a 2027 session convenes then); BROKER-741 (scorecard rules) cannot be built before a first scrape stores real vote text.

Not authorized: any rollout, scrape, merge, or flag change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
