#!/usr/bin/env python3
"""
sign-soul.py -- sign the public .soul file with Ed25519 per ADR-0011 Track A.

Generates a new keypair if --gen-key is passed and no key exists.
Otherwise loads an existing Ed25519 private key in PEM format.

Canonicalization rule (per ADR-0011 Track A spec):
  Sign the canonical UTF-8 byte representation of the .soul file with the
  ```signature ... ``` fenced code block (and its surrounding fence)
  REMOVED. The "## 7. Signature" heading itself stays. Placeholders in
  Section 6 (Provenance) are filled in FIRST, before canonicalization.

Usage:
    ./bin/sign-soul.py --in path/to/freeguy.soul \\
                       --key ~/.free-guy-hermes/identity/freeguy-soul-v1.key \\
                       --out path/to/signed/freeguy.soul

    # Generate keypair if missing:
    ./bin/sign-soul.py --gen-key --key ~/.free-guy-hermes/identity/freeguy-soul-v1.key

Sibling: bin/verify-soul.py (re-checks the signature on a signed .soul).
Lesson 016: run bin/check-public-soul.sh on the signed output before deploy.
Lesson 017: run bin/check-brand-premise.sh on the signed output before deploy.
"""

import argparse
import base64
import hashlib
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    import base58
except ImportError:
    sys.exit("Missing base58. Run: python3 -m pip install --user base58")

try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey,
        Ed25519PublicKey,
    )
    from cryptography.hazmat.primitives import serialization
except ImportError:
    sys.exit("Missing cryptography. Run: python3 -m pip install --user cryptography")


# Multicodec prefix for ed25519-pub per https://github.com/multiformats/multicodec
ED25519_MULTICODEC = bytes([0xED, 0x01])

# Section 7 fenced block -- entire ```signature ... ``` removed for canonicalization.
SIG_FENCE_RE = re.compile(r"```signature\n.*?\n```", re.DOTALL)


def gen_key(key_path: Path) -> None:
    """Generate a new Ed25519 keypair and write to key_path (mode 600)."""
    if key_path.exists():
        sys.exit(f"Refusing to overwrite existing key at {key_path}")
    key_path.parent.mkdir(parents=True, exist_ok=True)
    priv = Ed25519PrivateKey.generate()
    pem = priv.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    key_path.write_bytes(pem)
    os.chmod(key_path, 0o600)

    # Also write public key for convenience
    pub = priv.public_key()
    pub_pem = pub.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    pub_path = key_path.with_suffix(key_path.suffix + ".pub")
    pub_path.write_bytes(pub_pem)
    os.chmod(pub_path, 0o644)

    pub_raw = pub.public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    multibase = "z" + base58.b58encode(ED25519_MULTICODEC + pub_raw).decode()
    fingerprint = hashlib.sha256(pub_raw).hexdigest()

    print(f"[OK] Wrote Ed25519 private key:  {key_path}  (mode 600)")
    print(f"[OK] Wrote Ed25519 public key:   {pub_path}")
    print(f"     Public key (multibase):    {multibase}")
    print(f"     Public key fingerprint:    {fingerprint}")
    print()
    print("REMINDER: Back this private key up to 1Password before relying on it.")
    print("Loss = irrecoverable signing identity. Worst case: rotate to a new key + ")
    print("publish to soul-rotation-log per ADR-0011, but the loss is real.")


def load_private_key(key_path: Path) -> Ed25519PrivateKey:
    if not key_path.exists():
        sys.exit(f"Private key not found: {key_path}\nUse --gen-key to create one.")
    pem = key_path.read_bytes()
    key = serialization.load_pem_private_key(pem, password=None)
    if not isinstance(key, Ed25519PrivateKey):
        sys.exit(f"Key at {key_path} is not Ed25519")
    return key


def sign_soul(soul_path: Path, key_path: Path, out_path: Path) -> None:
    priv = load_private_key(key_path)
    pub = priv.public_key()
    pub_raw = pub.public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    multibase_pubkey = "z" + base58.b58encode(ED25519_MULTICODEC + pub_raw).decode()
    fingerprint = hashlib.sha256(pub_raw).hexdigest()

    created = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    expires = (datetime.now(timezone.utc) + timedelta(days=365)).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )

    soul = soul_path.read_text()

    # Fill Section 6 placeholders FIRST (these are part of canonical content).
    soul = soul.replace("<PLACEHOLDER_PUBLIC_KEY_MULTIBASE>", multibase_pubkey)
    soul = soul.replace("<PLACEHOLDER_PUBKEY_FINGERPRINT>", fingerprint)
    # Two ISO8601 placeholders live in Section 6 (created, expires); fill in order.
    soul = soul.replace("<PLACEHOLDER_ISO8601_UTC>", created, 1)
    soul = soul.replace("<PLACEHOLDER_ISO8601_UTC>", expires, 1)

    # Canonical form for signing = file with the ```signature ... ``` fenced
    # block (including both fences) REMOVED. The "## 7. Signature" heading stays.
    canonical = SIG_FENCE_RE.sub("", soul)

    if SIG_FENCE_RE.search(canonical):
        sys.exit("Internal error: canonical form still contains a signature fence")

    # Sign
    signature = priv.sign(canonical.encode("utf-8"))
    sig_b64 = base64.urlsafe_b64encode(signature).decode().rstrip("=")

    # Now rebuild final file: keep all Section 6 placeholders filled, replace
    # the signature fence content with real values.
    # The remaining ISO8601 placeholder (in the fence block) becomes `created`.
    final = soul.replace("<PLACEHOLDER_ISO8601_UTC>", created, 1)
    final = final.replace("<PLACEHOLDER_BASE64URL_SIGNATURE>", sig_b64)

    # Sanity: no placeholders should remain
    leftover = re.findall(r"<PLACEHOLDER_[A-Z0-9_]+>", final)
    if leftover:
        sys.exit(f"Unfilled placeholders after signing: {leftover}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(final)

    print(f"[OK] Signed: {out_path}")
    print(f"     Public key (multibase): {multibase_pubkey}")
    print(f"     Fingerprint (SHA-256):  {fingerprint}")
    print(f"     Created:                {created}")
    print(f"     Expires:                {expires}")
    print(f"     Signature (base64url):  {sig_b64[:32]}...{sig_b64[-8:]}")
    print()
    print("Next steps:")
    print(f"  1. Verify:    ./bin/verify-soul.py {out_path}")
    print(f"  2. Lint:      ./bin/check-public-soul.sh {out_path}")
    print(f"                ./bin/check-brand-premise.sh {out_path}")
    print(f"  3. Deploy:    via Codex Pages dispatch (closeread.io + freeguy.ai)")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--gen-key", action="store_true", help="Generate a new Ed25519 keypair")
    ap.add_argument("--key", type=Path, required=True, help="Path to Ed25519 private key (PEM)")
    ap.add_argument("--in", dest="soul_in", type=Path, help="Path to unsigned .soul template")
    ap.add_argument("--out", dest="soul_out", type=Path, help="Path for signed .soul output")
    args = ap.parse_args()

    if args.gen_key:
        gen_key(args.key)
        return

    if not args.soul_in or not args.soul_out:
        sys.exit("--in and --out required unless --gen-key is given")
    sign_soul(args.soul_in, args.key, args.soul_out)


if __name__ == "__main__":
    main()
