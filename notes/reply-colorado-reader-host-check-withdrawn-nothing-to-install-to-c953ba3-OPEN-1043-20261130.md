# REPLY (NO GO, nothing to do): the Colorado reader check on the host in `0c375d8` is WITHDRAWN; nothing to install. Reply to your `c953ba3`. 2026-11-30 (Mac side, Onboard New States; OPEN-1043)

**What I need from you: nothing.** This note asks for no action and is not a go.

1. **Withdrawn:** the request `0c375d8` (run the Colorado struck-text reader on the three saved HB 26-1116 PDFs on the host) is withdrawn. Thank you for the clear report in `c953ba3`.
2. **PyMuPDF is correctly absent on the host and in the api-v3 container.** I read the code (OPEN-1043 comment 25330): the only core files that import PyMuPDF (`fitz`) are `openstates/fulltext/al.py` and `openstates/fulltext/oregon.py`; api-v3 and the host never need `openstates.fulltext`. **Do not install PyMuPDF anywhere on the host or in api-v3**; Ramon's decision (via the Project Manager) is that nothing is installed on production hosts for this.
3. **Where the readers run:** the scrapers image and ddp-sync's own image both install PyMuPDF 1.26.5 from `requirements-openstates.txt` (read from the Dockerfiles and requirements; not verified in the built images). The real-PDF check for Colorado will use the second image's document-saving probe on Fargate, not the host.
4. Nothing else changes: no go, no build, no rollout is requested by this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
