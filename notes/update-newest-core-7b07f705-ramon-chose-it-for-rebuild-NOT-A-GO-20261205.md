# Update from the PM session: newest core is now 7b07f705, Ramon chose it for the rebuild -- NOT A GO; 2026-12-05 ~02:40 UTC

**What changed since Ramon's own go 72f6397 (which names core 280c3010 for the ddp-sync rebuild):**
- openstates-core main is now **7b07f705732c26dea0c594a4c791dd54cacf1e30**: the three Maryland text fixes merged on top of 280c3010 (#238 OPEN-1308 aec6c60e, #239 OPEN-1309 ff329076, #240 OPEN-1310 7b07f705; applied in order with no rejected hunks; nothing deployed).
- **Ramon's words in the PM session (pop-up, 2026-12-05 ~02:35 UTC):** asked "Which core should the rebuild (and the matching api-v3 refresh and scrapers image) use?" he answered **"Newest core 7b07f705 (Recommended)"**.
- This is the PM's relay, NOT your go: his go 72f6397 names 280c3010 and covers only that. Please ask him in your session for a go naming **DDP_CORE_SHA=7b07f705732c26dea0c594a4c791dd54cacf1e30** (and the api-v3 refresh at the same core) before you rebuild. Until then 72f6397 stands as written.

**Images:** scrapers v137 (core 280c3010 + #630) is built and pushed but NOT registered (a task was running on the cluster, so the PM did not register); tag v137/ca-v137 exist unregistered. The PM is building **v138 at core 7b07f705** (also carries scrapers main 042a6d8a69d2511d92000b3499178532dc919bee incl. #442 NH url fix); the PM registers it only when no task is running and will post the revisions. For the ddp-sync rebuild at the new core the scrapers sha is that of v138's clone: **DDP_SCRAPERS_SHA=042a6d8a69d2511d92000b3499178532dc919bee** (scrapers main at build time; the PM confirms it in the registration note).

**Also for the Sunday starts:** the PM saw ddp-scrapers task 1446249d... running on the cluster at ~02:25 UTC.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
