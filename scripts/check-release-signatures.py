#!/usr/bin/env python3
"""Mandatory publisher detached-signature release gate for getrigeos/INVminer-Release.

Owner policy (2026-12-12):
Every official INVminer release MUST carry valid RSA-3072 PKCS1v1.5 SHA-256 detached
signatures (.sig) signed by the trusted publisher key (invminer-release-2026b.pem,
SPKI SHA-256 612c43a49ff25ba9ca3dc4e477e32bd76737c84a3e52b971f8677269d3b6c829) for:
  - invminer-<version>.tar.gz.sig
  - invminer-v<version>-linux-x86_64-cuda12.tar.gz.sig
  - invminer-v<version>-linux-x86_64-cuda13.tar.gz.sig
  - invminer-v<version>-windows-x86_64.zip.sig
  - SHA256SUMS.txt.sig
  - RELEASE-MANIFEST.json.sig
and MUST publish invminer-release-2026b.pem plus a RELEASE-MANIFEST.json with
signature_url on every asset and detached_signatures_attached=true.

Usage:
  # Pre-publish local staging gate (cryptographically verifies all 6 files + SHA256SUMS)
  python3 scripts/check-release-signatures.py --version 2.3.0.2 --stage-dir /path/to/stage

  # Post-publish live GitHub Release gate
  python3 scripts/check-release-signatures.py --version 2.3.0.2 --live
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

TRUSTED_SPKI_SHA256 = "612c43a49ff25ba9ca3dc4e477e32bd76737c84a3e52b971f8677269d3b6c829"
REPO = "getrigeos/INVminer-Release"
PUBKEY_NAME = "invminer-release-2026b.pem"
RSA3072_SIG_BYTES = 384


def required_packages(version: str) -> list[str]:
    return [
        f"invminer-{version}.tar.gz",
        f"invminer-v{version}-linux-x86_64-cuda12.tar.gz",
        f"invminer-v{version}-linux-x86_64-cuda13.tar.gz",
        f"invminer-v{version}-windows-x86_64.zip",
    ]


def spki_sha256(pem_path: Path) -> str:
    der = subprocess.check_output(
        ["openssl", "pkey", "-pubin", "-in", str(pem_path), "-outform", "DER"],
        stderr=subprocess.PIPE,
    )
    return hashlib.sha256(der).hexdigest()


def verify_sig(pem_path: Path, data_path: Path, sig_path: Path) -> None:
    if not sig_path.is_file() or sig_path.stat().st_size != RSA3072_SIG_BYTES:
        raise ValueError(
            f"invalid signature file {sig_path.name}: expected {RSA3072_SIG_BYTES} bytes, "
            f"got {sig_path.stat().st_size if sig_path.is_file() else 'missing'}"
        )
    res = subprocess.run(
        ["openssl", "dgst", "-sha256", "-verify", str(pem_path), "-signature", str(sig_path), str(data_path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if res.returncode != 0:
        raise ValueError(f"signature verification FAILED for {data_path.name}: {res.stderr.strip() or res.stdout.strip()}")


def validate_manifest(manifest_path: Path, version: str, packages: list[str]) -> dict:
    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    if m.get("version") != version:
        raise ValueError(f"RELEASE-MANIFEST.json version={m.get('version')!r}, expected {version!r}")
    signing = m.get("signing") or {}
    if signing.get("spki_sha256") != TRUSTED_SPKI_SHA256:
        raise ValueError(f"RELEASE-MANIFEST.json signing.spki_sha256 mismatch: {signing.get('spki_sha256')!r}")
    if signing.get("detached_signatures_attached") is not True:
        raise ValueError("RELEASE-MANIFEST.json signing.detached_signatures_attached must be true")
    if "RSA-3072" not in str(signing.get("algorithm", "")):
        raise ValueError(f"RELEASE-MANIFEST.json signing.algorithm missing RSA-3072: {signing.get('algorithm')!r}")
    assets = m.get("assets") or {}
    base = f"https://github.com/{REPO}/releases/download/v{version}"
    for pkg in packages:
        info = assets.get(pkg)
        if not isinstance(info, dict):
            raise ValueError(f"RELEASE-MANIFEST.json missing asset entry: {pkg}")
        expected_sig_url = f"{base}/{pkg}.sig"
        if info.get("signature_url") != expected_sig_url:
            raise ValueError(f"RELEASE-MANIFEST.json {pkg} signature_url={info.get('signature_url')!r}, expected {expected_sig_url!r}")
    return m


def fetch(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "invminer-signature-gate"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            if resp.status >= 400:
                raise ValueError(f"GET {url} returned HTTP {resp.status}")
            dest.write_bytes(resp.read())
    except urllib.error.HTTPError as e:
        raise ValueError(f"GET {url} failed: HTTP {e.code}") from e


def verify_stage(version: str, stage_dir: Path) -> None:
    packages = required_packages(version)
    pem = stage_dir / PUBKEY_NAME
    if not pem.is_file():
        raise ValueError(f"missing publisher public key: {pem}")
    fp = spki_sha256(pem)
    if fp != TRUSTED_SPKI_SHA256:
        raise ValueError(f"{PUBKEY_NAME} SPKI SHA-256 mismatch: got {fp}, expected {TRUSTED_SPKI_SHA256}")

    sums_path = stage_dir / "SHA256SUMS.txt"
    manifest_path = stage_dir / "RELEASE-MANIFEST.json"
    if not sums_path.is_file() or not manifest_path.is_file():
        raise ValueError("stage dir missing SHA256SUMS.txt or RELEASE-MANIFEST.json")

    manifest = validate_manifest(manifest_path, version, packages)

    # Verify SHA256SUMS.txt entries match actual package bytes & manifest
    sums_map: dict[str, str] = {}
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        digest, fname = line.split(None, 1)
        sums_map[fname.strip()] = digest.strip().lower()
    for pkg in packages:
        p = stage_dir / pkg
        if not p.is_file():
            raise ValueError(f"missing package in stage dir: {p}")
        actual = hashlib.sha256(p.read_bytes()).hexdigest()
        if sums_map.get(pkg) != actual:
            raise ValueError(f"SHA256SUMS.txt mismatch for {pkg}: {sums_map.get(pkg)} != {actual}")
        if manifest["assets"][pkg].get("sha256") != actual:
            raise ValueError(f"RELEASE-MANIFEST.json sha256 mismatch for {pkg}")

    for name in [*packages, "SHA256SUMS.txt", "RELEASE-MANIFEST.json"]:
        verify_sig(pem, stage_dir / name, stage_dir / f"{name}.sig")
        print(f"SIG_STAGE_OK {name}.sig")

    print(f"SIGNATURE_GATE PASSED mode=stage version={version} key_spki={fp}")


def verify_live(version: str, stage_dir: Path | None) -> None:
    packages = required_packages(version)
    base = f"https://github.com/{REPO}/releases/download/v{version}"
    with tempfile.TemporaryDirectory(prefix="invminer-sig-gate-") as td:
        tmp = Path(td)
        pem = tmp / PUBKEY_NAME
        fetch(f"{base}/{PUBKEY_NAME}", pem)
        fp = spki_sha256(pem)
        if fp != TRUSTED_SPKI_SHA256:
            raise ValueError(f"live {PUBKEY_NAME} SPKI SHA-256 mismatch: got {fp}, expected {TRUSTED_SPKI_SHA256}")

        for meta in ("SHA256SUMS.txt", "RELEASE-MANIFEST.json"):
            fetch(f"{base}/{meta}", tmp / meta)
            fetch(f"{base}/{meta}.sig", tmp / f"{meta}.sig")
            verify_sig(pem, tmp / meta, tmp / f"{meta}.sig")
            print(f"SIG_LIVE_OK {meta}.sig")

        validate_manifest(tmp / "RELEASE-MANIFEST.json", version, packages)

        for pkg in packages:
            sig_path = tmp / f"{pkg}.sig"
            fetch(f"{base}/{pkg}.sig", sig_path)
            if sig_path.stat().st_size != RSA3072_SIG_BYTES:
                raise ValueError(f"live {pkg}.sig size={sig_path.stat().st_size}, expected {RSA3072_SIG_BYTES}")
            if stage_dir and (stage_dir / pkg).is_file():
                verify_sig(pem, stage_dir / pkg, sig_path)
                print(f"SIG_LIVE_VERIFIED_OK {pkg}.sig")
            else:
                print(f"SIG_LIVE_PRESENT_OK {pkg}.sig ({RSA3072_SIG_BYTES}B)")

    print(f"SIGNATURE_GATE PASSED mode=live version={version} key_spki={fp}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify mandatory INVminer publisher detached signatures.")
    ap.add_argument("--version", required=True, help="Release version without leading v (e.g. 2.3.0.2)")
    ap.add_argument("--stage-dir", type=Path, help="Local staging directory containing packages, manifests, .pem and .sig files")
    ap.add_argument("--live", action="store_true", help="Verify published GitHub Release assets and signatures")
    args = ap.parse_args()

    if not args.stage_dir and not args.live:
        ap.error("must specify --stage-dir and/or --live")

    try:
        if args.stage_dir and not args.live:
            verify_stage(args.version, args.stage_dir)
        elif args.live:
            verify_live(args.version, args.stage_dir)
    except Exception as exc:
        sys.exit(f"SIGNATURE_GATE FAILED: {exc}")


if __name__ == "__main__":
    main()
