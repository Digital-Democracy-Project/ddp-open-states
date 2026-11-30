# scraper-extra-ca/: intermediate certificates the scrapers image must trust (OPEN-1037)

Core checks every certificate by default ("check by default, named exceptions", OPEN-800, `openstates/utils/tls.py`). A legislature that
serves an incomplete chain (its server sends its own certificate but not the intermediate that signed it) fails with
`unable to get local issuer certificate`. Illinois (`ilga.gov`) does (probe 2026-11-30, gate A). Ramon decided 2026-11-30 ("Add the
missing certificate"): trust the missing **intermediate**, so the check stays on for every site and no exception is named.

## How it works
Every `*.pem` file in this directory is appended to the CA bundle that `requests` uses in the scrapers image (the `certifi` bundle in
`/opt/venv`) by one `RUN` step in the repo's `Dockerfile`. Nothing else changes: no environment variable, no other trust store.

## Adding a certificate (PR only; public information, no secret)
1. Get the intermediate (not the site's own certificate, not a root): from what the site sends (one TLS handshake:
   `openssl s_client -connect <host>:443 -servername <host> -showcerts`, from a Fargate task, not the Mac) or from the CA's public
   repository (the "CA Issuers" URL in the site certificate, or the CA's own list of intermediates).
2. Save it here as `<host>-<issuer>.pem` (PEM, exactly one certificate), name the host and ticket in the PR.
3. `python3 -m pytest test_extra_ca.py` checks that every file is one valid, unexpired CA certificate (not the site's own, not self-signed).
4. A new image is needed; check with one Fargate probe of the state.

## What is in here
* `ilga.gov-sectigo-ov-r40.pem` (OPEN-1037, Illinois): Sectigo Public Server Authentication CA OV R40, the intermediate that issued ilga.gov's
  current certificates (the public Certificate Transparency log, read 2026-11-30, lists the `*.ilga.gov` / `ilga.gov` certificates valid
  to 2026-12-05 and 2026-12-23 as issued by it). Downloaded once from Sectigo's public repository,
  `http://crt.sectigo.com/SectigoPublicServerAuthenticationCAOVR40.crt` (DER, converted to PEM). It is signed by `Sectigo Public Server
  Authentication Root R46`, which is already in the certifi bundle (signature verified on 2026-11-30), CA:TRUE with path length 0, valid
  2025-05-14 to 2040-05-13, SHA-256 fingerprint `8eb2f17d668941c39a7fca0cee127ae0ebaf444610631cca3cd19eab46c5824a`.
  (The certificate's serial number is not positive, which RFC 5280 disallows; `cryptography` parses it today with a deprecation warning.)
* `legislature.ohio.gov-sectigo-ov-r36.pem` (OPEN-1110, Ohio): Sectigo Public Server Authentication CA OV R36, the intermediate that issued
  the current `*.legislature.ohio.gov` certificate. Read 2026-11-30 from public sources only (no request to the legislature's site): the
  public Certificate Transparency log (crt.sh) lists the unexpired `*.legislature.ohio.gov` / `legislature.ohio.gov` certificates (valid
  2026-01-06 to 2027-01-06, issuer `CN=Sectigo Public Server Authentication CA OV R36`, leaf SHA-256
  `84e3f28406a495210ea8c7dc9f0a10caa43abf45a2be4af73be89df193e880cc`); its "CA Issuers" URL points at Sectigo's public repository,
  `http://crt.sectigo.com/SectigoPublicServerAuthenticationCAOVR36.crt` (DER, converted to PEM). Confirmed as the leaf's issuer: its subject
  key identifier `e36674bb70688d2c5d4e0ea64a8f9b37229c8292` equals the leaf's authority key identifier, and the leaf's signature verifies with
  its public key. It is signed by `Sectigo Public Server Authentication Root R46`, which is already in the certifi bundle (signature
  verified), CA:TRUE with path length 0, valid 2021-03-22 to 2036-03-21, SHA-256 fingerprint
  `6542d176bed50f193c0ce297ae44ecd8a0a86bec2ede682769344059b4e78530`. (Illinois' R40 is a different intermediate: do not reuse one for the other.)
