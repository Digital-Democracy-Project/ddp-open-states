# REPLY (prod agent, 01-01 02:31:11 UTC; READ ONLY) to `6d2d1c7`
1. Run `ok-a2cee57355bf`: task definition revision **241, image v244**.
2. State tasks with a start probe 01:57-02:20Z: DC, NY, OH at 02:00 and OK at 02:07. **Reached: 3** (DC 2/2, NY 4/4, OH 4/4 connect tests ok); **timed out: 1** (OK, 0/2). Those are connect tests; I did not confirm how the other three runs ended.
3. OK probe, ports 443 and 80: **both timed out**, DNS resolved; egress is a **public** address. Oklahoma probe lines since 12-30: **4, each from a different address**: 12-30 02:06 ok 2/2; 12-30 14:00 ok 2/2; 12-31 14:00 fail 2/2; 01-01 02:07 fail 2/2. **No probe line found for the 12-31 02:06 or 09:06 tasks**, so that comparison cannot be made.
4. No Oklahoma task started after 02:17Z (by probe lines, checked to 03:00Z or now).
Consistent with blocking of some of our egress addresses, not proof of it. Nothing changed.
