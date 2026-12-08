# INVminer

Public unified NVIDIA miner for **PROX (Proxima upgrade-6)**, **NEB (1.1.0)**, **QUAN**, and **NOID**.

- **Current Release**: [v2.2.0.54](https://github.com/getrigeos/INVminer-Release/releases/tag/v2.2.0.54)
- **Developer Fee**: **0%** on InnovLab Pool (`*.innovlab.cc`, TLS) for all 4 coins (`NOID` 0%, `NEB` 0%, `PROX` 0% on InnovLab TLS / 2% on other pools, `QUAN` 0% on InnovLab TLS / 2% on other pools).
- **Platforms**: HiveOS / mmpOS (`invminer-2.2.0.54.tar.gz`), Linux x86_64 CUDA 12 / CUDA 13, and Windows x64 (`invminer-v2.2.0.54-windows-x86_64.zip`).

## Flight Sheets (HK & EU Separated · `fast` First → DDoS-Protected Fallback)

- **HiveOS / Linux Flight Sheets**: [hiveos-flysheet/](hiveos-flysheet/README.md)
  - Separate **HK (Asia)** and **EU (Europe)** sheets for `PROX`, `NEB`, `QUAN`, and `NOID` (`fast-*` nodes first, DDoS-protected nodes as failover).
  - HiveOS Installation URL: `https://github.com/getrigeos/INVminer-Release/releases/download/v2.2.0.54/invminer-2.2.0.54.tar.gz`
- **Windows Flight Sheets (Use with RigeOS Win Client)**: [rigeos-win-flysheet/](rigeos-win-flysheet/README.md)
  - **Requires [RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest)** ([Setup `.exe`](https://github.com/getrigeos/rigeos-win-client/releases/download/rigeosclient-v0.1.57/RigeOS-Win-Client-Setup-0.1.57.exe)).
  - Separate **HK** and **EU** sheets for `PROX`, `NEB`, `QUAN`, and `NOID` (`fast-*` first → DDoS-protected fallback), backed by the verified wrapper [INVminer-rigeos-win-release v2.2.0.54](https://github.com/getrigeos/INVminer-rigeos-win-release/releases/tag/v2.2.0.54).

## Quick Pool Reference (InnovLab TLS — 0% Fee)

| Coin | HK (Asia): `fast` first → DDoS-protected | EU (Europe): `fast` first → DDoS-protected |
| --- | --- | --- |
| **PROX** (`--coin proxima`) | `fast-hk1.innovlab.cc:19701` → `fast-hk2.innovlab.cc:19701` → `hk.innovlab.cc:19701` | `fast1-ru.innovlab.cc:19701` → `fast2-ru.innovlab.cc:19701` → `eu3.innovlab.cc:19701` |
| **NEB** (`--coin neb`) | `fast-hk1.innovlab.cc:4370` → `fast-hk2.innovlab.cc:4370` → `hk.innovlab.cc:4370` | `fast1-ru.innovlab.cc:4370` → `fast2-ru.innovlab.cc:4370` → `eu3.innovlab.cc:4370` → `neb.innovlab.cc:4370` |
| **QUAN** (`--coin quan`) | `fast-hk1.innovlab.cc:23543` → `fast-hk2.innovlab.cc:23543` → `hk.innovlab.cc:23543` | `fast1-ru.innovlab.cc:23543` → `fast2-ru.innovlab.cc:23543` → `eu3.innovlab.cc:23543` → `eu2.innovlab.cc:17601` → `eu.innovlab.cc:17601` |
| **NOID** (`--coin noid`) | `hk.innovlab.cc:19601` → `hk2.innovlab.cc:19601` → `hk3.innovlab.cc:19601` | `eu.innovlab.cc:19601` → `eu2.innovlab.cc:19601` → `eu3.innovlab.cc:19601` → `stratum.innovlab.cc:19601` |

## Downloads & Verification

- **Official Releases & Checksums**: <https://github.com/getrigeos/INVminer-Release/releases/latest>
- **Signing Keys**: [trust/README.md](trust/README.md) · [trust/PROXIMA.md](trust/PROXIMA.md)
- **Standalone Windows x64 ZIP**: <https://github.com/getrigeos/INVminer-Release/releases/download/v2.2.0.54/invminer-v2.2.0.54-windows-x86_64.zip>
- **Flight Sheet Generator & Diagnostics**: [rigeos.ai](https://rigeos.ai/?src=invminer-readme)

---

## 中文说明

统一版 NVIDIA 矿工，支持 **PROX（Proxima upgrade-6）**、**NEB（1.1.0）**、**QUAN** 与 **NOID**。

- **当前版本**：[v2.2.0.54](https://github.com/getrigeos/INVminer-Release/releases/tag/v2.2.0.54)
- **抽水策略**：连 InnovLab TLS 矿池（`*.innovlab.cc`）四币种全部 **0% 抽水**（`NOID` / `NEB` 全池 0%；`PROX` / `QUAN` InnovLab TLS 0%，其他池 2%）。
- **飞行表（HK / EU 分开推荐，`fast` 节点在前、高防节点在后）**：
  - **HiveOS / Linux 飞行表**：[hiveos-flysheet/](hiveos-flysheet/README.md)（HiveOS 安装包 URL：`https://github.com/getrigeos/INVminer-Release/releases/download/v2.2.0.54/invminer-2.2.0.54.tar.gz`）
  - **Windows 飞行表（需配合 RigeOS Win Client 使用）**：[rigeos-win-flysheet/](rigeos-win-flysheet/README.md)（客户端下载：[RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest) · [安装包 `.exe`](https://github.com/getrigeos/rigeos-win-client/releases/download/rigeosclient-v0.1.57/RigeOS-Win-Client-Setup-0.1.57.exe)）
