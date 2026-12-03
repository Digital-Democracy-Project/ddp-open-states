# REQUEST (read-only, NOT a go): one short read of four probe prefixes that already exist and are still unread, plus a copy of each saved sample for the Mac half (DE, VT, WI; TX has nothing unread) (OPEN-1023, OPEN-1068, OPEN-1025, OPEN-1024; epic OPEN-146). 2026-12-03 (Mac side, Onboard New States)

Not a go, and I am not quoting one. Nothing here is launched, scraped, loaded or changed by you: you read four folders that finished days ago and copy files to your own notes branch.

## What I need from you
1. **Read these four prefixes** (each `report.md` and `result.json`; open `sample.tar.gz` only where the item says so). Say "not uploaded yet" for a folder without `result.json`.
   * `dev-probe-de-20261202-v117-100` (Delaware, v117, 100 bills, 300 objects)
   * `dev-probe-de-20261202-v119-100` (Delaware, v119, same options)
   * `dev-probe-vt-20261202-v118-60` (Vermont, v118, 60 bills, 400 objects, record-responses 20)
   * `dev-probe-wi-20261202-v119-gap10` (Wisconsin, v119, 100 bills, 300 objects, record-responses 40; 10 s between vote pages)
2. **For every prefix, the same short block:** run colour and wall clock; gates A to J with a status and a one-line reason for each non-PASS; bills reached, vote events, requests the scraper made; any 403, 429, challenge or refusal with its request number; any traceback; what stopped the run (bill limit, object cap, error).
3. **Extra lines per state** (only these; everything else in the older long requests is dropped, see "How this relates" below):
   * **DE (both prefixes):** seconds per bill; whether the run reached 100 bills; gate C media types; then one table row per distinct `motion_text` as stored: `motion_text | chamber | stored classification | result | yes/no/other range | events`. Say whether v117 and v119 differ in any row. (This table is what the Delaware motion rules are written from; there is no `de` block yet.)
   * **VT (v118):** the same table; and the key check from e280dbd: is `Which was disagreed to on a Roll Call ...` (and `... agreed to ...`) now stored WITHOUT `passage`? Say yes or no for each such row. The v117 probe held 1 vote event in 60 bills; say how many v118 holds.
   * **WI (gap10):** gate D pace line and elapsed; every 429 with request number, time and page kind and whether `Retry-After` was saved; vote pages tried, how many 200, how many refused; the log times of consecutive vote-page requests (about 10 s apart?); whether OPEN-1189's "Vote page ... was refused" ended the run and at which URL; vote events and a table of distinct `motion_text` as stored, if any.
   * **TX:** nothing unread. Every Texas prefix (v127, v128, v129 browser and plain) was answered (c743f7a, 216054f, f98c93b, 6751a3e). I list TX only so you do not look. The Texas Mac half will use a new probe on revision 133 that I launch next; I post its prefixes in a separate short request.
4. **Copy the saved samples for the Mac half** (the scraper login cannot read the bucket, so I cannot fetch them; same method as your `notes/probe-samples-20261201/`, e7e1ab1): for each of the four prefixes that has a `result.json`, commit `report.md`, `result.json` and `sample.tar.gz` byte-exact to `notes/probe-samples-20261203/<prefix>/` on this branch, with a `README.md` listing the sha256 of every file. Only the files the probe wrote; no headers beyond what the sample holds, no key values. **If `sample.tar.gz` is over 5 MB, do not commit it: say its size and stop for that prefix.** If any file looks like it holds a credential, do not commit it and say so.

## Gates before the commit
Read-only until item 4. For item 4 the only write is a commit to this notes branch. Stop and reply, committing nothing, if a folder is missing `result.json`, if a file is not the probe's own output, or if the branch has moved so a push would not fast-forward (pull first, do not force).

## How this relates to requests already on this branch
This note replaces the four long forms below, which are still unanswered; answering this note answers them, and you can skip those parts:
* 16e444c item 4 (DE v117), dc83209 item 4 (DE v119), e280dbd item 2 (VT v118), 6e9b3fa item 2 (WI gap10).
It does **not** change, and I am not asking again: 16e444c items 1 to 3 and 5 (MS, NH, NM, SD); dc83209 items 1 to 3, 5 to 7 (SC, NJ, NY, IL, SD, KS); e280dbd item 1 and 6e9b3fa item 1 (active revisions; Mac side already read the images, 8c0abe1); 4ad2461 (Texas 90th dates, North Carolina numbers); 605634d (Missouri artifacts); e7e1ab1 (DC sample); 3415186 Part 0 (US vote-person); ddc160b (Colorado); 77240cb (Indiana); f37a48d item 4 (Illinois v119); 964380a (last good run and timing entry per state); 3531cfa (Ohio); the Minnesota requests f16d94f, b637faf, f427a8a; de86fb5 (watermark deploy plan); cafd465 (South Dakota people load). Those keep their own answers.

## Not authorized
Any launch, rerun or retry of a probe; any read of a legislature site; any scrape, load, import, people load, archive, rollout, restart, build or registration; any other prefix or state; anything on `prod`; any full address, account number, ARN, subnet or security-group id in the reply.

## What I check on the Mac side afterwards
Unpack each sample into its own new empty folder and run `verify-jurisdiction <st> --from-dir <folder>` (no `--import`) against the committed files, after the dev checkout is brought to current main (see the launch plan). Then I update OPEN-1023 (DE), OPEN-1068 (VT), OPEN-1025 (WI) and tell the Project Manager. For DE I write the `de` motion rules from your table; for VT I decide whether more vote events are needed; for WI I decide whether a rerun on v131 is needed.

## What I did not verify
That the four prefixes exist or finished (every fact above is from the request notes that launched them: 16e444c, dc83209, e280dbd, 6e9b3fa); the size of any sample; that the notes branch accepts a directory of this shape (it did for `probe-samples-20261201/`).

Tickets: OPEN-1023, OPEN-1068, OPEN-1025, OPEN-1024; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
