#!/usr/bin/env python3
"""Bind an editorial review to exact release-note bytes; optionally check live text.

The release agent must actually review the facts and evidence. This checker
validates the review record, not the truth of a performance claim.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

CHECKS = (
    "current_user_visible_changes_only",
    "previous_release_format_reviewed",
    "commands_downloads_fees_and_compatibility_checked",
    "performance_claims_supported",
    "internal_process_details_kept_in_validation_records",
)

# Hard-ban policy (Owner Policy, 2026-12-26):
# Public INVminer Release Notes MUST NEVER contain any competitor comparisons
# or third-party miner names (direct or indirect), nor forbidden regional terms.
FORBIDDEN_COMPETITOR_PATTERNS = (
    ("competitor/third-party miner name", re.compile(
        r"(?:\bforgeminer\b|\bfl4shminer\b|\bflashminer\b|\bsrbminer\b|\bsuprminer\b|"
        r"\bpfminer\b|\bpf\s+miner\b|\bpeakminer\b|\bproxichorizo\b|\bchorizo\b|\borco\b|"
        r"\btenrai-miner\b|\blolminer\b|\bgminer\b|\brigel\b|\bbzminer\b|\bonezerominer\b|"
        r"\bt-rex\b|\bwildrig\b|\bnanominer\b|\bteamredminer\b|\bnbminer\b|\bxmrig\b|"
        r"\bphoenixminer\b|\bminiz\b)",
        re.IGNORECASE,
    )),
    ("competitor comparison phrasing", re.compile(
        r"(?:\bhead-to-head\b|\bcompetitor\b|\brivals?\b|"
        r"\bother\s+public\s+miners?\b|\bthird-party\s+miners?\b|\bother\s+miners?\b|"
        r"竞品|競品|友商|其他公开矿工|其他公開礦工|其他矿工|其他礦工|对比.*矿工|對比.*礦工)",
        re.IGNORECASE,
    )),
)

FORBIDDEN_REGION_PATTERN = re.compile(
    r"(?:mainland\s+china|\bchina\b|中国大陆|中國大陸|大陆用户|大陸用戶)",
    re.IGNORECASE,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_note_content_policy(note_text, label="release note"):
    """Hard gate: reject competitor comparisons, third-party miner names, and forbidden regional terms."""
    violations = []
    for lineno, line in enumerate(note_text.splitlines(), 1):
        for kind, pattern in FORBIDDEN_COMPETITOR_PATTERNS:
            m = pattern.search(line)
            if m:
                violations.append(f"{label}:L{lineno} forbidden {kind} ({m.group(0)!r})")
        m_reg = FORBIDDEN_REGION_PATTERN.search(line)
        if m_reg:
            violations.append(f"{label}:L{lineno} forbidden regional wording ({m_reg.group(0)!r})")
    require(not violations, "release note policy violation: " + "; ".join(violations[:10]))


def check_note(note_path, review_path, version, channel, live_note=None):
    require(re.fullmatch(r"\d+\.\d+\.\d+(?:\.\d+)?", version), "invalid version")
    require(channel in ("public", "internal"), "invalid channel")
    raw = Path(note_path).read_bytes()
    note = raw.decode("utf-8")
    check_note_content_policy(note, label=str(note_path))
    review = json.loads(Path(review_path).read_text())
    require(review.get("schema") == 1, "unsupported review schema")
    require(review.get("version") == version and review.get("channel") == channel,
            "review version/channel mismatch")
    digest = hashlib.sha256(raw).hexdigest()
    require(review.get("note_sha256") == digest, "note changed after review")
    require(re.match(r"# INVminer (?:GPU )?v?" + re.escape(version) + r"(?:\s|$)", note),
            "note title/version mismatch")
    require(isinstance(review.get("reviewed_by"), str) and review["reviewed_by"].strip(),
            "missing editorial reviewer")
    require(isinstance(review.get("reference_release"), str)
            and review["reference_release"].startswith("https://"),
            "missing previous release format reference")
    checks = review.get("checks", {})
    require(isinstance(checks, dict) and all(checks.get(k) is True for k in CHECKS),
            "editorial checklist incomplete")
    sections = re.findall(
        r"^## (?:Changes|更新内容|更新內容)\s*\n(.*?)(?=^## |\Z)", note,
        re.MULTILINE | re.DOTALL,
    )
    require(len(sections) == 1, "expected one Changes section")
    listed = [line[2:].strip() for line in sections[0].splitlines() if line.startswith("- ")]
    require(listed and all(not line.strip() or line.startswith("- ")
                          for line in sections[0].splitlines()),
            "Changes must contain concise bullet items only")
    changes = review.get("changes")
    require(isinstance(changes, list) and all(isinstance(c, dict) for c in changes),
            "missing reviewed change list")
    require([c.get("text") for c in changes] == listed, "Changes differ from reviewed scope")
    for change in changes:
        evidence = change.get("evidence")
        require(isinstance(evidence, list) and evidence
                and all(isinstance(x, str) and x.strip() for x in evidence),
                "missing change evidence reference")
    if live_note is not None:
        check_note_content_policy(live_note, label=f"live:{version}")
        require(isinstance(live_note, str) and live_note.encode("utf-8") == raw,
                "live Release Note differs from reviewed bytes")
    return {"pass": True, "version": version, "channel": channel,
            "note_sha256": digest, "review_sha256": hashlib.sha256(
                Path(review_path).read_bytes()).hexdigest(),
            "live_release_checked": live_note is not None}


def check_live_repo(repo_slug):
    raw = subprocess.check_output(
        ["gh", "api", "--paginate", f"repos/{repo_slug}/releases"],
        text=True,
    )
    dec = json.JSONDecoder()
    pos = 0
    releases = []
    while pos < len(raw):
        while pos < len(raw) and raw[pos].isspace():
            pos += 1
        if pos >= len(raw):
            break
        obj, pos = dec.raw_decode(raw, pos)
        releases.extend(obj)
    violations = []
    for rel in releases:
        tag = rel.get("tag_name") or str(rel.get("id"))
        body = rel.get("body") or ""
        try:
            check_note_content_policy(body, label=f"{repo_slug}@{tag}")
        except ValueError as exc:
            violations.append(str(exc))
    require(not violations, f"{len(violations)} live release(s) failed policy: " + " | ".join(violations[:5]))
    return {"pass": True, "repo": repo_slug, "checked_releases": len(releases)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--note", type=Path)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--version")
    parser.add_argument("--channel", choices=("public", "internal"))
    parser.add_argument("--live-release-json", type=Path)
    parser.add_argument("--check-text", type=Path, help="Standalone policy check on a markdown note file")
    parser.add_argument("--check-live-repo", help="Audit all live GitHub releases in owner/repo")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        if args.check_text:
            check_note_content_policy(args.check_text.read_text(encoding="utf-8"), label=str(args.check_text))
            result = {"pass": True, "checked_text": str(args.check_text)}
        elif args.check_live_repo:
            result = check_live_repo(args.check_live_repo)
        else:
            require(args.note and args.review and args.version and args.channel,
                    "must provide --note, --review, --version, and --channel (or --check-text / --check-live-repo)")
            live = None
            if args.live_release_json:
                response = json.loads(args.live_release_json.read_text())
                expected_tag = ("v" if args.channel == "public" else "01pool-miner-v") + args.version
                require(response.get("tag_name") == expected_tag, "live release tag mismatch")
                key = "body" if args.channel == "public" else "description"
                require(isinstance(response.get(key), str), "missing live Release Note")
                live = response[key]
            result = check_note(args.note, args.review, args.version, args.channel, live)
    except (ValueError, OSError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, "RELEASE_NOTE_REVIEW_FAILED: " + str(error) + "\n")
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
