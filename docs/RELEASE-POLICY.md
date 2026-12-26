# Public release policy

Mandatory [Release Note review](RELEASE-NOTE-GATE.md): follow the previous approved format, list only actual user-visible changes, verify claims and practical instructions, and bind the checked final text before publication and after live readback. Internal qualification details belong in evidence records. Missing or stale reviews block publication, including note-only corrections.

Public products: NOID/QUAN, or the separate Proxima upgrade-6 product. Internal: NOID/QUAN plus Pearl, or Proxima. Pearl kernels must never be compiled into or included with public binaries or archives. Products must not be mixed. Proxima has zero developer fee and preserves compatible mining TLS; download HTTPS verification is unchanged.

Both channels accept compatible third-party user pools. Explicit TCP/TLS schemes select transport; bare host:port uses automatic transport detection. TLS validation failures never downgrade. NOID fee is 1%; QUAN fee is 5% in both channels.

Publish CUDA12 and CUDA13 Linux packages and one HiveOS archive containing both. General correctness, integrity, source/secret boundaries and signature verification apply to every release. The current branch contains only current policy; historical product gates and their release-specific exceptions have been removed. Existing published tags/assets are immutable.

Proxima uses four numeric version components. Its native packages contain the
executable, operator README, EULA, dependency notices and exact build manifest;
its HiveOS archive uses the existing dual-CUDA member set. For v2.2.0.1 the owner
explicitly requested tested-GPU hashrates in the Release Note: disclose only final
public-byte measurements with card counts, power limits and measurement windows.

Native Windows releases may be Windows-only when explicitly requested by the owner. Use a versioned x64 ZIP with native executable, launchers, exact build identity, EULA, dependency notices and release note; preserve the current Linux/HiveOS package and clearly distinguish its installation URL. Native Windows runtime, pool failure/recovery, launcher and package integrity require current physical validation. General integrity, immutability, signatures and note-review requirements still apply.

## Mandatory Flight Sheet Release Gate (Owner Policy, 2026-12-09)

Every public INVminer release MUST update and validate both `hiveos-flysheet/` and `rigeos-win-flysheet/` in this repository (and keep `getrigeos/rigeos-win-client`'s `rigeos-win-flysheet/` synchronized):

1. **Both platforms in `INVminer-Release`**:
   - `hiveos-flysheet/<COIN>/` (`PROX`, `NEB`, `QUAN`, `NOID`) pointing to `invminer-<version>.tar.gz`.
   - `rigeos-win-flysheet/<COIN>/` (`PROX`, `NEB`, `QUAN`, `NOID`) pointing to `INVminer-rigeos-win-<version>.zip`, with explicit guidance in `rigeos-win-flysheet/README.md` to pair with **RigeOS Win Client** (`https://github.com/getrigeos/rigeos-win-client/releases/latest`).
2. **HK and EU separated**: InnovLab Pool flight sheets must be provided separately for **HK (Asia)** (`*.hk.<version>.json`) and **EU (Europe)** (`*.eu.<version>.json`).
3. **`fast` first, DDoS-protected fallback (ALL 4 coins)**: For every coin (`PROX`, `NEB`, `QUAN`, `NOID`), all `fast-*` TLS endpoints must strictly precede DDoS-protected fallback TLS endpoints (`hk.innovlab.cc`, `global.innovlab.cc`, `eu3.innovlab.cc`, etc.), and all InnovLab endpoints must use `stratum+ssl://`.
4. **Live pool-portal verification before every release (Owner Policy, 2026-12-10)**: Before publishing any release or updating flight sheets, verify the live published endpoints, ports, and regional order directly against `https://prox.innovlab.cc/`, `https://neb.innovlab.cc/`, `https://quan.innovlab.cc/`, and `https://noid.innovlab.cc/` (never blindly reuse legacy ports/hosts without checking).
5. **Automated gate**: `python3 scripts/check-flysheets.py --version <version> --check-urls --check-pools` and `bash scripts/check-public-release-repo.sh` must PASS before release completion.

## Mandatory Publisher Signature Release Gate (Owner Policy, 2026-12-12)

Every public INVminer release on `getrigeos/INVminer-Release` MUST carry valid RSA-3072 PKCS1v1.5 SHA-256 detached publisher signatures (`.sig`, 384 bytes each) signed by the trusted publisher key (`invminer-release-2026b.pem`, SPKI SHA-256 `612c43a49ff25ba9ca3dc4e477e32bd76737c84a3e52b971f8677269d3b6c829`) for **all 6 files**:

1. `invminer-<version>.tar.gz.sig`
2. `invminer-v<version>-linux-x86_64-cuda12.tar.gz.sig`
3. `invminer-v<version>-linux-x86_64-cuda13.tar.gz.sig`
4. `invminer-v<version>-windows-x86_64.zip.sig`
5. `SHA256SUMS.txt.sig`
6. `RELEASE-MANIFEST.json.sig` (with `signing.detached_signatures_attached: true`, `signing.algorithm: "RSA-3072 PKCS1v1.5 SHA256"`, `signing.spki_sha256`, and `signature_url` on every asset)

**Hard gates (missing or invalid signatures block release and downstream sync)**:
- Pre-publish (local staging): `python3 scripts/check-release-signatures.py --version <version> --stage-dir <stage_dir>` MUST PASS before `gh release create`.
- Post-publish (live readback): `python3 scripts/check-release-signatures.py --version <version> --live` (automatically invoked by `scripts/check-flysheets.py --version <version> --check-urls --check-pools`) MUST PASS.
- Downstream Windows wrapper (`getrigeos/INVminer-rigeos-win-release/sync_latest.py`) MUST verify `SHA256SUMS.txt.sig`, `RELEASE-MANIFEST.json.sig`, and `invminer-v<version>-windows-x86_64.zip.sig` against the trusted SPKI SHA-256 before wrapping or publishing.

## Mandatory No-Competitor-Comparison Release Note Gate (Owner Policy, 2026-12-26)

Every public INVminer Release Note, repository document, and Discord announcement MUST **NEVER** include any competitor comparison — neither named third-party miners nor anonymous phrasing (such as `vs. Other Public Miners`, `head-to-head`, `competitor`, or `竞品`). Report only INVminer's own measured performance and version-over-version improvements against previous INVminer releases.

**Hard gate**: `python3 scripts/release_note_review.py` (invoked automatically by `bash scripts/check-public-release-repo.sh` and directly via `--check-text` / `--check-live-repo getrigeos/INVminer-Release`) blocks any Release Note containing competitor names, competitor comparisons, or forbidden regional wording.

## Default Discord Release Announcement Template (Owner Policy, 2026-12-10, updated 2026-12-26)

Every Discord release announcement MUST follow [docs/DISCORD-ANNOUNCEMENT-TEMPLATE.md](DISCORD-ANNOUNCEMENT-TEMPLATE.md) by default:
- Never include competitor names or competitor comparisons (compare only against previous INVminer releases).
- Keep the structure compact: headline + 2-line summary + monospace benchmark table + links (no "Key Highlights" section and no multi-line footnotes below the table).
- Always include the InnovLab Pool URL (`https://<coin>.innovlab.cc/`), official InnovLab Discord (`https://discord.gg/NDVsmSJ72X`), GitHub Release link, HiveOS URL, HiveOS/Windows flight sheets, and RigeOS Win Client link (GitHub public links only, strictly under Discord's 2,000-character limit per message).
