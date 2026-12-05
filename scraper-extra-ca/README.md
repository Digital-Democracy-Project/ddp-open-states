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
* `www.cga.ct.gov-godaddy-tls-dv-r1v1.pem` (OPEN-1165, Connecticut): GoDaddy TLS Intermediate CA DV - R1v1, the intermediate that issued the
  current `cga.ct.gov` certificate (the public Certificate Transparency log, read 2026-12-01 with Ramon's word, lists it as issuer; older
  certificates used "Go Daddy Secure Certificate Authority - G2"). Downloaded once from the leaf's own "CA Issuers" address in GoDaddy's public
  repository (`gd_tls_issuing_dv-r1v1.crt`, converted to PEM); no request to the legislature's site. Subject `C=US, O=GoDaddy.com`, CA:TRUE with
  path length 0, valid 2025-08-28 to 2040-08-24, SHA-256 fingerprint `7a43bc7747d0633fbd90ff900c9242417c027dbdca05af72da9a70e3518dbe2e`. Checked
  offline: its subject key id equals the leaf's authority key id, and the leaf's signature verifies with its public key (the leaf used is the
  Certificate Transparency copy, a precertificate, so this proves the issuer, not a full handshake).
  **This file alone does not make the check pass; the pair with the root below does.** Its issuer, `GoDaddy TLS Root CA - R1`, is not in the
  image's certifi bundle (certifi 2026.05.20 holds only `Go Daddy Root Certificate Authority - G2`), and requests/urllib3 1.26 in the image does
  not set `VERIFY_X509_PARTIAL_CHAIN` (Python's own `ssl.create_default_context()` does; urllib3's does not), so a root must end the chain.
  Tested in the v112 image with a made-up root/intermediate/leaf chain: bundle plus intermediate only fails with "unable to get issuer
  certificate"; adding the root as well returns 200.
* `www.cga.ct.gov-godaddy-tls-root-r1.pem` (OPEN-1165, Connecticut): GoDaddy TLS Root CA - R1, the root that signed the intermediate above.
  One download from GoDaddy's own public repository (`http://certificates.godaddy.com/repository/gd_tls_root-r1.crt`, the "CA Issuers" address
  inside the intermediate; DER, converted to PEM) with Ramon's word, 2026-12-01; nothing from the legislature's site. Self-signed (subject =
  issuer `C=US, O=GoDaddy.com, CN=GoDaddy TLS Root CA - R1`), CA:TRUE, RSA 4096, valid 2025-08-28 to 2040-08-24, SHA-256
  `25cf3da8e9b97addbf92543c2b82527c8a4e2cff2062a6483040d4b64ace719f`; the intermediate's signature verifies with it. This is the only
  self-signed file allowed here (`ROOTS` in `test_extra_ca.py` names it). It adds trust in this root for the whole image, as the intermediate does.
* `www.cga.ct.gov-godaddy-secure-ca-g2.pem` (OPEN-1172, Connecticut): Go Daddy Secure Certificate Authority - G2, the intermediate that issued the
  certificate www.cga.ct.gov actually sends today. The v113 probe still failed with the two R1 files above in place because the server sends only
  its own certificate (`*.cga.ct.gov`, valid to 2027-01-17), issued by this G2 intermediate, not by R1v1 (read from one TLS handshake, 2026-12-01).
  Downloaded once from GoDaddy's public repository, `http://certificates.godaddy.com/repository/gdig2.crt` (the leaf's "CA Issuers" address; DER,
  converted to PEM); nothing from the legislature's site. Subject `CN=Go Daddy Secure Certificate Authority - G2, O=GoDaddy.com, Inc.,
  L=Scottsdale, ST=Arizona, C=US`, CA:TRUE, valid 2011-05-03 to 2031-05-03, SHA-256 fingerprint
  `973a41276ffd01e027a2aad49e34c37846d3e976ff6a620b6712e33832041aa6`. Checked offline: its subject key id `40c2bd278ecc348330a233d7fb6cb3f0b42c80ce`
  equals the leaf's authority key id, the leaf's signature verifies with its public key, and it is signed by `Go Daddy Root Certificate Authority -
  G2`, which is already in the certifi bundle (signature verified), so this one file closes the chain (no root is added: Go Daddy Root Certificate Authority - G2 is already in certifi). Cross-check: GoDaddy's own repository page (`https://certs.godaddy.com/repository`) lists `gdig2.crt` and `gdig2.crt.pem`; the PEM listing, fetched once, has the same SHA-256 as the DER file (the page publishes no fingerprint). This adds one trusted certificate to the image's bundle. The R1v1 pair stays: the leaf may be
  reissued from the newer chain before it expires. `test_fixtures/www.cga.ct.gov-leaf-20261201.pem` is the public leaf as served (kept outside
  this folder so it is never added to the bundle); `test_extra_ca.py` checks the chain leaf -> this file -> certifi root against it.
