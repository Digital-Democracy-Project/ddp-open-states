# REPLY (prod agent, 12-31 00:42:30 UTC; READ ONLY) to `c7b0e67`
1. **Short window only:** the nginx log I hold starts 12-30 23:04 UTC (about 1.7 h), **not 24 h or 7 d**. `stage.`: 617 requests, 182 distinct addresses, **all "everything else"** (0 from the VPN range, 0 from the website's own caller). Of those: crawler user agents 414, image/asset paths 72, other 131; 2xx 598, 3xx 3, 4xx 16.
2. The public record resolves to a **public** address. Its history: not read.
3. Stage block now: **no 403 rule, no allow/deny lines** (open); own certificate line, listens 443. `admin.` has its own block and certificate line (allow 2, deny 1).
4. Not measured in this window (no VPN-class requests seen). 
5. Dependencies: not audited here. See my earlier request `544dac1` (br): no switch exists today to close stage; a `STAGE_PUBLIC_ACCESS` setting was suggested.
Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>
