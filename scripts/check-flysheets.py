#!/usr/bin/env python3
"""Release gate for hiveos-flysheet/ and rigeos-win-flysheet/ in getrigeos/INVminer-Release.

Enforces owner policy (2026-12-09):
1. Both hiveos-flysheet/ and rigeos-win-flysheet/ must exist and contain all 5 coins
   (PROX, NEB, QUAN, NOID, MCA) with separate HK and EU sheets for InnovLab/InnovPool.
2. All sheets must share one consistent latest version, matching filename, `name`,
   `software_version`, and `install_url`.
3. Every InnovLab sheet with `fast-*` endpoints (PROX, NEB, QUAN) must place ALL `fast-*`
   endpoints strictly BEFORE all DDoS-protected endpoints; HK sheets must only use HK
   endpoints and EU sheets must only use EU/RU/global-EU endpoints.
4. All InnovLab endpoints must use `stratum+ssl://` (TLS) so 0% InnovLab devfee applies.
5. rigeos-win-flysheet/README.md must clearly instruct users to pair it with RigeOS Win Client.
6. Optional `--check-urls` verifies HTTP 200 reachability of every `install_url`.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import socket
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
COINS = ("PROX", "NEB", "QUAN", "NOID", "MCA", "Z0", "TRAI")
FAST_COINS = ("PROX", "NEB", "QUAN", "NOID", "MCA", "Z0", "TRAI")
REGIONS = ("hk", "eu")

HK_HOST_RE = re.compile(r"^(?:fast-hk\d+|hk\d*)\.(?:innovpool\.com|innovlab\.cc)$")
EU_HOST_RE = re.compile(r"^(?:fast\d+-ru|global|eu\d*|neb|stratum)\.(?:innovpool\.com|innovlab\.cc)$")
FAST_HOST_RE = re.compile(r"^fast(?:\d+-ru|-hk\d+)\.(?:innovpool\.com|innovlab\.cc)$")


def extract_host(url: str) -> str:
    if not url.startswith("stratum+ssl://"):
        raise ValueError(f"InnovLab endpoint must use stratum+ssl://, got: {url}")
    rest = url[len("stratum+ssl://"):]
    return rest.split(":", 1)[0]


def check_pool_order(coin: str, region: str, urls: list[str], path: Path) -> None:
    if len(urls) < 2:
        raise ValueError(f"{path}: expected >=2 ordered failover URLs, got {urls}")
    hosts = [extract_host(u) for u in urls]
    host_re = HK_HOST_RE if region == "hk" else EU_HOST_RE
    for h in hosts:
        if not host_re.match(h):
            raise ValueError(f"{path}: host {h!r} does not match region {region!r}")

    if coin in FAST_COINS:
        is_fast = [bool(FAST_HOST_RE.match(h)) for h in hosts]
        if not any(is_fast):
            raise ValueError(f"{path}: {coin}/{region} must include fast-* endpoints")
        if all(is_fast):
            raise ValueError(f"{path}: {coin}/{region} must include DDoS-protected fallback endpoint(s)")
        seen_non_fast = False
        for h, f in zip(hosts, is_fast):
            if f and seen_non_fast:
                raise ValueError(f"{path}: fast endpoint {h!r} appears after DDoS-protected endpoint ({hosts})")
            if not f:
                seen_non_fast = True


def check_http_ok(url: str) -> None:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "invminer-flysheet-gate"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            if resp.status >= 400:
                raise ValueError(f"HEAD {url} returned HTTP {resp.status}")
    except urllib.error.HTTPError as e:
        raise ValueError(f"HEAD {url} failed: HTTP {e.code}") from e


def check_pool_reachable(url: str) -> None:
    rest = url.split("://", 1)[1]
    host, port_s = rest.rsplit(":", 1)
    port = int(port_s)
    try:
        with socket.create_connection((host, port), timeout=5):
            pass
    except OSError as e:
        raise ValueError(f"TCP connect failed for pool endpoint {url}: {e}") from e


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", help="Expected version (e.g. 2.2.0.54); inferred if omitted")
    ap.add_argument("--check-urls", action="store_true", help="Verify install_url HTTP reachability")
    ap.add_argument("--check-pools", action="store_true", help="Verify TCP reachability of every pool endpoint")
    args = ap.parse_args()

    hive_root = ROOT / "hiveos-flysheet"
    win_root = ROOT / "rigeos-win-flysheet"
    for d in (hive_root, win_root):
        if not d.is_dir():
            sys.exit(f"FAIL: missing required directory {d}")

    # Infer version from PROX HK hiveos sheet if not given
    version = args.version
    if not version:
        cands = sorted((hive_root / "PROX").glob("PROX.INVminer.innovlab.hiveos.hk.*.json"))
        if len(cands) != 1:
            sys.exit(f"FAIL: expected exactly 1 PROX HK hiveos sheet, found {cands}")
        version = cands[0].stem.split(".hk.", 1)[1]

    if not re.fullmatch(r"2\.\d+\.\d+\.\d+", version):
        sys.exit(f"FAIL: invalid version {version!r}")

    expected_hive_url = f"https://github.com/getrigeos/INVminer-Release/releases/download/v{version}/invminer-{version}.tar.gz"
    expected_win_url = f"https://github.com/getrigeos/INVminer-rigeos-win-release/releases/download/v{version}/INVminer-rigeos-win-{version}.zip"
    urls_to_check: set[str] = set()
    pools_to_check: set[str] = set()

    for coin in COINS:
        for region in REGIONS:
            # HiveOS sheet
            h_stem = f"{coin}.INVminer.innovlab.hiveos.{region}.{version}"
            h_path = hive_root / coin / f"{h_stem}.json"
            if not h_path.is_file():
                sys.exit(f"FAIL: missing HiveOS sheet {h_path}")
            h_obj = json.loads(h_path.read_text(encoding="utf-8"))
            if h_obj.get("name") != h_stem:
                sys.exit(f"FAIL: {h_path} name mismatch")
            item = h_obj["items"][0]
            mc = item["miner_config"]
            if item.get("coin") != coin or item.get("miner") != "custom":
                sys.exit(f"FAIL: {h_path} coin/miner mismatch")
            if mc.get("software_version") != version or mc.get("install_url") != expected_hive_url:
                sys.exit(f"FAIL: {h_path} version/install_url mismatch")
            pool_urls = item.get("pool_urls", [])
            check_pool_order(coin, region, pool_urls, h_path)
            if mc.get("url") != ",".join(pool_urls):
                sys.exit(f"FAIL: {h_path} miner_config.url must match ordered pool_urls")
            urls_to_check.add(mc["install_url"])
            pools_to_check.update(pool_urls)

            # Windows sheet
            w_stem = f"{coin}.INVminer.innovlab.win.{region}.{version}"
            w_path = win_root / coin / f"{w_stem}.json"
            if not w_path.is_file():
                sys.exit(f"FAIL: missing Windows sheet {w_path}")
            w_obj = json.loads(w_path.read_text(encoding="utf-8"))
            if w_obj.get("name") != w_stem or w_obj.get("coin") != coin:
                sys.exit(f"FAIL: {w_path} name/coin mismatch")
            w_item = w_obj["items"][0]
            w_mc = w_item["miner_config"]
            if w_mc.get("software_version") != version or w_mc.get("install_url") != expected_win_url:
                sys.exit(f"FAIL: {w_path} version/install_url mismatch")
            w_urls = w_item.get("pool_urls", [])
            check_pool_order(coin, region, w_urls, w_path)
            if w_urls != pool_urls:
                sys.exit(f"FAIL: {w_path} pool_urls differ from HiveOS sheet {h_path}")
            if w_mc.get("url") != w_urls[0]:
                sys.exit(f"FAIL: {w_path} primary url must equal pool_urls[0]")
            urls_to_check.add(w_mc["install_url"])
            pools_to_check.update(w_urls)

    # Ensure no stale versions remain
    for root_dir in (hive_root, win_root):
        for jf in root_dir.rglob("*.json"):
            if f".{version}." not in jf.name and not jf.name.endswith(f".{version}.json"):
                sys.exit(f"FAIL: stale version flysheet found: {jf}")

    # Ensure Windows README instructs pairing with RigeOS Win Client
    win_readme = (win_root / "README.md").read_text(encoding="utf-8")
    for required in ("RigeOS Win Client", "getrigeos/rigeos-win-client", version):
        if required not in win_readme:
            sys.exit(f"FAIL: rigeos-win-flysheet/README.md missing required marker {required!r}")

    hive_readme = (hive_root / "README.md").read_text(encoding="utf-8")
    for required in ("fast", version, "HK", "EU"):
        if required not in hive_readme:
            sys.exit(f"FAIL: hiveos-flysheet/README.md missing required marker {required!r}")

    if args.check_urls:
        for u in sorted(urls_to_check):
            check_http_ok(u)
            print(f"URL_OK {u}")
        # Owner policy (2026-12-12): live URL gate MUST also enforce publisher detached signatures
        import subprocess
        sig_script = Path(__file__).with_name("check-release-signatures.py")
        subprocess.run([sys.executable, str(sig_script), "--version", version, "--live"], check=True)

    if args.check_pools:
        for p in sorted(pools_to_check):
            check_pool_reachable(p)
            print(f"POOL_OK {p}")

    print(f"FLYSHEET_GATE PASSED version={version} coins={','.join(COINS)} regions=hk,eu")


if __name__ == "__main__":
    main()
