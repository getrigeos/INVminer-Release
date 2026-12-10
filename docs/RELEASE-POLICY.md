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

## Default Discord Release Announcement Template (Owner Policy, 2026-12-10)

Every Discord release announcement MUST follow [docs/DISCORD-ANNOUNCEMENT-TEMPLATE.md](DISCORD-ANNOUNCEMENT-TEMPLATE.md) by default:
- Never name specific competitor miners (`vs. Other Public Miners (same blocks)` / `对比同块其他公开矿工`).
- Keep the structure compact: headline + 2-line summary + monospace benchmark table + links (no "Key Highlights" section and no multi-line footnotes below the table).
- Always include the InnovLab Pool URL (`https://<coin>.innovlab.cc/`), official InnovLab Discord (`https://discord.gg/NDVsmSJ72X`), GitHub Release link, HiveOS URL, HiveOS/Windows flight sheets, and RigeOS Win Client link (GitHub public links only, strictly under Discord's 2,000-character limit per message).
