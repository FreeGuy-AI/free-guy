#!/usr/bin/env python3
"""
verify-soul.py -- verify the Ed25519 signature on a signed .soul file.

Canonicalization rule (must match sign-soul.py):
  Strip the ```signature ... ``` fenced code block (including both fences).
  The "## 7. Signature" heading stays. Sign/verify over the UTF-8 bytes
  of the result.

Usage:
    ./bin/verify-soul.py path/to/signed/freeguy.soul

Returns exit 0 on valid signature, 1 on invalid, 2 on usage error.
Per ADR-0011 Track A. Sibling: bin/sign-soul.py.
"""

import re
import sys
from pathlib import Path

try:
    import base58
except ImportError:
    sys.exit("Missing base58. Run: python3 -m pip install --user base58")

try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    from cryptography.exceptions import InvalidSignature
except ImportError:
    sys.exit("Missing cryptography. Run: python3 -m pip install --user cryptography")

import base64
import hashlib

ED25519_MULTICODEC = bytes([0xED, 0x01])
SIG_FENCE_RE = re.compile(r"```signature\n(.*?)\n```", re.DOTALL)
PUBKEY_RE = re.compile(r"\*\*Public key \(Ed25519, multibase\):\*\*\s*`([^`]+)`")
FINGERPRINT_RE = re.compile(r"\*\*Key fingerprint \(SHA-256\):\*\*\s*`([0-9a-f]+)`")


def b64url_decode(s: str) -> bytes:
    s += "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s)


def main():
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} <path-to-signed-soul>")

    path = Path(sys.argv[1])
    if not path.exists():
        sys.exit(f"File not found: {path}")

    soul = path.read_text()

    # Extract public key
    m = PUBKEY_RE.search(soul)
    if not m:
        print(f"[FAIL] No public key field found in {path}")
        sys.exit(1)
    multibase_pubkey = m.group(1)
    if not multibase_pubkey.startswith("z"):
        print(f"[FAIL] Public key not in multibase z-prefix format: {multibase_pubkey[:10]}...")
        sys.exit(1)
    pub_raw_with_prefix = base58.b58decode(multibase_pubkey[1:])
    if not pub_raw_with_prefix.startswith(ED25519_MULTICODEC):
        print(f"[FAIL] Public key not ed25519-pub multicodec")
        sys.exit(1)
    pub_raw = pub_raw_with_prefix[len(ED25519_MULTICODEC):]
    if len(pub_raw) != 32:
        print(f"[FAIL] Public key wrong length: {len(pub_raw)} bytes (expected 32)")
        sys.exit(1)

    # Verify fingerprint matches the embedded pubkey
    fp_m = FINGERPRINT_RE.search(soul)
    if not fp_m:
        print(f"[FAIL] No fingerprint field found")
        sys.exit(1)
    expected_fp = fp_m.group(1)
    actual_fp = hashlib.sha256(pub_raw).hexdigest()
    if expected_fp != actual_fp:
        print(f"[FAIL] Fingerprint mismatch")
        print(f"  Embedded: {expected_fp}")
        print(f"  Computed: {actual_fp}")
        sys.exit(1)

    # Extract signature
    sig_m = SIG_FENCE_RE.search(soul)
    if not sig_m:
        print(f"[FAIL] No signature fenced block found")
        sys.exit(1)
    sig_body = sig_m.group(1)
    sig_line_m = re.search(r"signature:\s*(\S+)", sig_body)
    if not sig_line_m:
        print(f"[FAIL] No 'signature:' line inside signature fence")
        sys.exit(1)
    signature_bytes = b64url_decode(sig_line_m.group(1))

    # Canonicalize: strip the entire signature fence block
    canonical = SIG_FENCE_RE.sub("", soul)

    # Verify
    pub = Ed25519PublicKey.from_public_bytes(pub_raw)
    try:
        pub.verify(signature_bytes, canonical.encode("utf-8"))
    except InvalidSignature:
        print(f"[FAIL] Signature verification failed for {path}")
        print(f"  Public key:  {multibase_pubkey}")
        print(f"  Fingerprint: {actual_fp}")
        sys.exit(1)

    print(f"[PASS] Valid Ed25519 signature on {path}")
    print(f"  Public key:  {multibase_pubkey}")
    print(f"  Fingerprint: {actual_fp}")
    sys.exit(0)


if __name__ == "__main__":
    main()
