"""OPEN-1037: the intermediate certificates the scrapers image adds to its CA bundle (scraper-extra-ca/).

Core checks every certificate by default (OPEN-800); a site that does not send its intermediate (Illinois, ilga.gov: "unable to get
local issuer certificate") is fixed by trusting that intermediate, not by an exception (Ramon, 2026-11-30). These tests keep the folder
honest: every file is one valid, unexpired CA certificate (not a site's own certificate, not a self-signed root, not a key), the
Dockerfile step that appends them to the certifi bundle exists and does what it says (run here on a copy of the bundle), and the
folder reaches the build context. The folder holds no certificate until the intermediate has been read from the chain (OPEN-1037).
"""
import datetime
import glob
import os
import re
import subprocess

import pytest

x509 = pytest.importorskip("cryptography.x509")
from cryptography.hazmat.primitives import hashes, serialization  # noqa: E402
from cryptography.hazmat.primitives.asymmetric import ec  # noqa: E402
from cryptography.x509.oid import NameOID  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "scraper-extra-ca")
FILES = sorted(glob.glob(os.path.join(FOLDER, "*.pem")))
DOCKERFILE = open(os.path.join(HERE, "Dockerfile")).read()


# Files that are a root (a trust anchor) rather than an intermediate: named here on purpose, so a self-signed file anywhere else is refused.
ROOTS = {"www.cga.ct.gov-godaddy-tls-root-r1.pem"}


def check_intermediate(path):
    """The rule every file in scraper-extra-ca/ must meet (a named root may be self-signed)."""
    text = open(path).read()
    assert len(re.findall(r"-----BEGIN CERTIFICATE-----", text)) == 1, "exactly one certificate per file"
    assert "PRIVATE KEY" not in text
    cert = x509.load_pem_x509_certificate(text.encode())
    now = datetime.datetime.now(datetime.timezone.utc)
    assert cert.not_valid_before_utc <= now <= cert.not_valid_after_utc, "expired or not yet valid"
    constraints = cert.extensions.get_extension_for_class(x509.BasicConstraints).value
    assert constraints.ca, "a site's own certificate is not an intermediate"
    if os.path.basename(path) in ROOTS:
        assert cert.issuer == cert.subject, "a file named as a root must be self-signed"
        cert.verify_directly_issued_by(cert)
    else:
        assert cert.issuer != cert.subject, "a self-signed root is not an intermediate"


@pytest.mark.parametrize("path", FILES or [None], ids=[os.path.basename(p) for p in FILES] or ["no certificate yet"])
def test_every_file_in_the_folder_is_an_intermediate_ca_certificate(path):
    if path is None:
        pytest.skip("scraper-extra-ca/ holds no certificate yet (OPEN-1037 waits for the chain read)")
    check_intermediate(path)


def test_the_ohio_file_is_the_named_sectigo_r36_intermediate():
    """OPEN-1110: pin the one certificate Ohio needs, so a wrong file (Illinois' R40, a leaf) cannot take its place."""
    path = os.path.join(FOLDER, "legislature.ohio.gov-sectigo-ov-r36.pem")
    cert = x509.load_pem_x509_certificate(open(path, "rb").read())
    assert cert.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value == "Sectigo Public Server Authentication CA OV R36"
    assert cert.fingerprint(hashes.SHA256()).hex() == "6542d176bed50f193c0ce297ae44ecd8a0a86bec2ede682769344059b4e78530"


def test_the_connecticut_file_is_the_named_godaddy_dv_r1v1_intermediate():
    """OPEN-1165: pin the one certificate www.cga.ct.gov's current certificate names as its issuer (not a leaf, not another GoDaddy one)."""
    path = os.path.join(FOLDER, "www.cga.ct.gov-godaddy-tls-dv-r1v1.pem")
    cert = x509.load_pem_x509_certificate(open(path, "rb").read())
    assert cert.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value == "GoDaddy TLS Intermediate CA DV - R1v1"
    assert cert.issuer.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value == "GoDaddy TLS Root CA - R1"
    assert cert.fingerprint(hashes.SHA256()).hex() == "7a43bc7747d0633fbd90ff900c9242417c027dbdca05af72da9a70e3518dbe2e"


def test_the_connecticut_root_is_the_named_godaddy_root_r1_and_closes_the_intermediates_chain():
    """OPEN-1165: the intermediate's issuer is not in certifi and urllib3 sets no partial chain, so the pair is the fix: pin the root and
    check the intermediate is signed by it."""
    root = x509.load_pem_x509_certificate(open(os.path.join(FOLDER, "www.cga.ct.gov-godaddy-tls-root-r1.pem"), "rb").read())
    inter = x509.load_pem_x509_certificate(open(os.path.join(FOLDER, "www.cga.ct.gov-godaddy-tls-dv-r1v1.pem"), "rb").read())
    assert root.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value == "GoDaddy TLS Root CA - R1"
    assert root.issuer == root.subject
    assert root.fingerprint(hashes.SHA256()).hex() == "25cf3da8e9b97addbf92543c2b82527c8a4e2cff2062a6483040d4b64ace719f"
    inter.verify_directly_issued_by(root)


def test_the_connecticut_g2_file_is_the_intermediate_the_served_leaf_names_and_closes_the_chain_to_certifi():
    """OPEN-1172: www.cga.ct.gov sends only its leaf, issued by Go Daddy Secure Certificate Authority - G2. Pin that intermediate, match the
    leaf's authority key id to its subject key id, and verify leaf -> intermediate -> a root already in certifi, offline (signatures only: the
    saved leaf expires 2027-01-17 and this test must not start failing then)."""
    import certifi  # a missing certifi must fail this test, not skip it
    inter = x509.load_pem_x509_certificate(open(os.path.join(FOLDER, "www.cga.ct.gov-godaddy-secure-ca-g2.pem"), "rb").read())
    leaf = x509.load_pem_x509_certificate(open(os.path.join(HERE, "test_fixtures", "www.cga.ct.gov-leaf-20261201.pem"), "rb").read())
    assert inter.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value == "Go Daddy Secure Certificate Authority - G2"
    assert inter.fingerprint(hashes.SHA256()).hex() == "973a41276ffd01e027a2aad49e34c37846d3e976ff6a620b6712e33832041aa6"
    ski = inter.extensions.get_extension_for_class(x509.SubjectKeyIdentifier).value.digest
    aki = leaf.extensions.get_extension_for_class(x509.AuthorityKeyIdentifier).value.key_identifier
    assert ski == aki == bytes.fromhex("40c2bd278ecc348330a233d7fb6cb3f0b42c80ce")
    assert not leaf.extensions.get_extension_for_class(x509.BasicConstraints).value.ca
    leaf.verify_directly_issued_by(inter)
    roots = [
        c for c in x509.load_pem_x509_certificates(open(certifi.where(), "rb").read()) if c.subject == inter.issuer
    ]
    assert [r.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value for r in roots] == [
        "Go Daddy Root Certificate Authority - G2"
    ]
    inter.verify_directly_issued_by(roots[0])


def test_a_self_signed_file_not_named_as_a_root_is_refused(tmp_path):
    with pytest.raises(AssertionError):
        check_intermediate(make(tmp_path, "unnamed-root", ca=True, self_signed=True))


# ── the rule itself, on certificates made here ────────────────────────────────────────────────────────────────────────


def make(tmp_path, name, ca, self_signed=False, days_before=1, days_after=365, key_in_file=False):
    key = ec.generate_private_key(ec.SECP256R1())
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
    issuer = subject if self_signed else x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Some Root")])
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(issuer)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - datetime.timedelta(days=days_before))
        .not_valid_after(now + datetime.timedelta(days=days_after))
        .add_extension(x509.BasicConstraints(ca=ca, path_length=None), critical=True)
        .sign(key, hashes.SHA256())
    )
    pem = cert.public_bytes(serialization.Encoding.PEM)
    if key_in_file:
        pem += key.private_bytes(
            serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()
        )
    path = tmp_path / f"{name}.pem"
    path.write_bytes(pem)
    return str(path)


def test_a_valid_intermediate_passes(tmp_path):
    check_intermediate(make(tmp_path, "intermediate", ca=True))


@pytest.mark.parametrize(
    "kwargs,why",
    [
        ({"ca": False}, "a site's own certificate"),
        ({"ca": True, "self_signed": True}, "a self-signed root"),
        ({"ca": True, "days_before": 400, "days_after": -1}, "expired"),
        ({"ca": True, "days_before": -2, "days_after": 365}, "not yet valid"),
        ({"ca": True, "key_in_file": True}, "a private key in the file"),
    ],
)
def test_a_file_that_is_not_an_intermediate_is_refused(tmp_path, kwargs, why):
    with pytest.raises(AssertionError):
        check_intermediate(make(tmp_path, "bad", **kwargs))


def test_two_certificates_in_one_file_are_refused(tmp_path):
    a, b = make(tmp_path, "one", ca=True), make(tmp_path, "two", ca=True)
    both = tmp_path / "both.pem"
    both.write_text(open(a).read() + open(b).read())
    with pytest.raises(AssertionError):
        check_intermediate(str(both))


# ── the Dockerfile step ───────────────────────────────────────────────────────────────────────────────────────────────


def build_step():
    start = DOCKERFILE.index("COPY scraper-extra-ca/")
    end = DOCKERFILE.index("rm -rf /tmp/scraper-extra-ca")
    return DOCKERFILE[start:end]


def run_loop(extra_dir, bundle):
    """The step's `for` loop as the Dockerfile has it, with the image's paths swapped for these two."""
    step = build_step()
    loop = step[step.index("for f in") : step.index("done;") + len("done;")].replace("\\\n", " ")
    loop = loop.replace("/tmp/scraper-extra-ca", str(extra_dir))
    loop = loop.replace("\"$(/opt/venv/bin/python -c 'import certifi; print(certifi.where())')\"", f"'{bundle}'")
    subprocess.run(["sh", "-c", loop], check=True)


def test_the_step_appends_every_pem_to_the_bundle_and_nothing_else(tmp_path):
    extra, bundle = tmp_path / "extra", tmp_path / "cacert.pem"
    extra.mkdir()
    bundle.write_text("ORIGINAL\n")
    (extra / "README.md").write_text("not a certificate\n")
    (extra / "a.pem").write_text("CERT-A\n")
    (extra / "b.pem").write_text("CERT-B\n")
    run_loop(extra, bundle)
    assert bundle.read_text() == "ORIGINAL\nCERT-A\nCERT-B\n"


def test_an_empty_folder_changes_nothing(tmp_path):
    extra, bundle = tmp_path / "extra", tmp_path / "cacert.pem"
    extra.mkdir()
    bundle.write_text("ORIGINAL\n")
    (extra / "README.md").write_text("only a readme\n")
    run_loop(extra, bundle)
    assert bundle.read_text() == "ORIGINAL\n"


def test_the_step_runs_after_the_venv_is_in_place_and_reads_the_images_bundle():
    assert DOCKERFILE.index("COPY --from=builder /opt/venv /opt/venv") < DOCKERFILE.index("COPY scraper-extra-ca/")
    assert "/opt/venv/bin/python -c 'import certifi; print(certifi.where())'" in build_step()


def test_the_folder_is_copied_to_the_place_the_loop_reads_and_removed_afterwards():
    step = build_step()
    assert "COPY scraper-extra-ca/ /tmp/scraper-extra-ca/\n" in step
    assert "for f in /tmp/scraper-extra-ca/*.pem" in step
    assert DOCKERFILE.count("rm -rf /tmp/scraper-extra-ca") == 1


def test_the_folder_reaches_the_build_context():
    names = {line.strip().rstrip("/") for line in open(os.path.join(HERE, ".dockerignore")).read().split("\n")}
    assert "scraper-extra-ca" not in names and "*.pem" not in names
