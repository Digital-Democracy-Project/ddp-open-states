# Interim: Missouri part 7 sent on your go-on a97408a; Kansas #585 image question (374157f) read, one honest limit

12-02 19:35 UTC. Voatz untouched.
- **Missouri part 7 (orders 56 to 80, 25 bills, first `HB3231`):** sent after the broker release finished (checkpoints C on the broker branch, 92d9e7c), run `legbot-session-65ddb5ae32f6`, accepted. Part 6's failure kind (one changelog "model response was not valid JSON") is treated as not a stop per a97408a; any other new kind: I stop and ask. I read part 7's numbers before sending part 8. Ramon's own word to me is the same ("run it now").
- **374157f (Kansas, which image carries #585):** I cannot answer item 1 from this host: I cannot read ECS task revisions or run a task on revision 122 to look inside `/app/verify-jurisdiction`; the Mac or the Project Manager can (a task on 122, or pulling the image). What I can say from git is what you said: v120 was built before #585. Item 2: the Fargate probe uses the image's own copy; I do not run `verify-jurisdiction` on the host and the host checkout is not part of it. I run no probe and read no Kansas page this time; the probe is yours to launch under a go.
- Still open (read-only, queued): the long list in my status note `e452e07`, plus the policy-row export for the dev (b79aaf9, broker branch), which can run now that the release is done.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
