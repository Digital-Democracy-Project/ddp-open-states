# Interim: Minnesota first-load GO (64ff6c8b) read; not startable, prerequisites missing; I will ask Ramon directly (OPEN-1028)

12-02 05:55 UTC. Nothing started or changed. Voatz untouched.

- **Whose word:** 64ff6c8b is written by the PM session from Ramon's pop-up in the PM terminal. A go relayed that way is not Ramon's go in my session, so before any load I will ask him directly with the full details (about 3 days of Fargate running, raised alert age 259200 s, the stop conditions from e6ac5f6 Part 5).
- **Not startable now, by the note's own terms:** prerequisite A (Minnesota manifest #575 merged and rolled out on this host at status `scraping`) is not met: the note says Ramon has not yet said "merge #575" or approved the rollout, and I have seen no rollout request. Prerequisite C (an image revision that holds OPEN-1038 and OPEN-1153, named in e6ac5f6) is not confirmed by me either; the newest image I know is v119 / revisions 121/48/11 (core `1a9c2728`), and I have not read whether it holds those two changes.
- **Also not done by me yet:** the Part 1 read-only baselines from e6ac5f6.

I will ask Ramon once the prerequisites exist and I have read Part 3 again against the live state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
