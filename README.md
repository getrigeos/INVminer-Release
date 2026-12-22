# INVminer

Public unified GPU miner for **TRAI (Tenrai TenQ, NVIDIA & AMD)**, **PRL (Pearl)**, **QUAN**, **Z0 (QPoW)**, **NEB (1.1.0)**, **MCA (MercaHash V2)**, **NOID**, and **PROX (Proxima upgrade-6)**.

- **Current Release**: [v2.3.0.20](https://github.com/getrigeos/INVminer-Release/releases/tag/v2.3.0.20)
- **Developer Fee**: **0%** on InnovPool / InnovLab (`*.innovpool.com` / `*.innovlab.cc`, TLS) for all InnovPool coins; **1%** on external pools for PRL / QUAN (0% on PF Pool; QUAN also 0% on InnovPool TLS); **2%** on external pools for NEB / MCA / NOID / PROX via embedded signed fee policies (**0%** for TRAI / Z0).
- **Platforms**: HiveOS / mmpOS (`invminer-2.3.0.20.tar.gz`), Linux x86_64 CUDA 12 / CUDA 13, and Windows x64 (`invminer-v2.3.0.20-windows-x86_64.zip`).
- **Support & Community (Discord)**: <https://discord.gg/NDVsmSJ72X>

## Flight Sheets (HK & EU Separated · `fast` First → DDoS-Protected Fallback)

- **HiveOS / Linux Flight Sheets**: [hiveos-flysheet/](hiveos-flysheet/README.md)
  - Separate **HK (Asia)** and **EU (Europe)** sheets for `TRAI`, `Z0`, `MCA`, `NOID`, `NEB`, `PROX`, and `QUAN` (`fast-*` nodes first, DDoS-protected nodes as failover).
  - HiveOS Installation URL: `https://github.com/getrigeos/INVminer-Release/releases/download/v2.3.0.20/invminer-2.3.0.20.tar.gz`
- **Windows Flight Sheets (Use with RigeOS Win Client)**: [rigeos-win-flysheet/](rigeos-win-flysheet/README.md)
  - **Requires [RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest)** ([Setup `.exe`](https://github.com/getrigeos/rigeos-win-client/releases/download/rigeosclient-v0.1.64/RigeOS-Win-Client-Setup-0.1.64.exe)).
  - Separate **HK** and **EU** sheets for `TRAI`, `Z0`, `MCA`, `NOID`, `NEB`, `PROX`, and `QUAN` (`fast-*` first → DDoS-protected fallback), backed by the verified wrapper [INVminer-rigeos-win-release v2.3.0.20](https://github.com/getrigeos/INVminer-rigeos-win-release/releases/tag/v2.3.0.20).

## Quick Pool Reference (InnovPool / InnovLab TLS — 0% Fee)

| Coin | HK (Asia): `fast` first → DDoS-protected | EU (Europe): `fast` first → DDoS-protected |
| --- | --- | --- |
| **TRAI** (`--coin trai`) | `fast-hk1.innovpool.com:24243` → `fast-hk2.innovpool.com:24243` → `hk.innovpool.com:24243` → `hk2.innovpool.com:24243` | `fast1-ru.innovpool.com:24243` → `fast2-ru.innovpool.com:24243` → `eu3.innovpool.com:24243` → `global.innovpool.com:24243` |
| **Z0** (`--coin z0`) | `fast-hk1.innovpool.com:24143` → `fast-hk2.innovpool.com:24143` → `hk.innovpool.com:24143` → `hk2.innovpool.com:24143` | `fast1-ru.innovpool.com:24143` → `fast2-ru.innovpool.com:24143` → `eu3.innovpool.com:24143` → `global.innovpool.com:24143` |
| **MCA** (`--coin mca`) | `fast-hk1.innovpool.com:23943` → `fast-hk2.innovpool.com:23943` → `hk.innovpool.com:23943` → `hk2.innovpool.com:23943` | `fast1-ru.innovpool.com:23943` → `fast2-ru.innovpool.com:23943` → `eu3.innovpool.com:23943` → `global.innovpool.com:23943` |
| **NOID** (`--coin noid`) | `fast-hk1.innovpool.com:23843` → `fast-hk2.innovpool.com:23843` → `hk.innovpool.com:23843` → `hk2.innovpool.com:23843` | `fast1-ru.innovpool.com:23843` → `fast2-ru.innovpool.com:23843` → `global.innovpool.com:23843` |
| **NEB** (`--coin neb`) | `fast-hk1.innovpool.com:4370` → `fast-hk2.innovpool.com:4370` → `hk.innovpool.com:4370` | `fast1-ru.innovpool.com:4370` → `fast2-ru.innovpool.com:4370` → `eu3.innovpool.com:4370` → `neb.innovpool.com:4370` |
| **PROX** (`--coin proxima`) | `fast-hk1.innovpool.com:19701` → `fast-hk2.innovpool.com:19701` → `hk.innovpool.com:19701` | `fast1-ru.innovpool.com:19701` → `fast2-ru.innovpool.com:19701` → `eu3.innovpool.com:19701` |
| **QUAN** (`--coin quan`) | `fast-hk1.innovpool.com:23543` → `fast-hk2.innovpool.com:23543` → `hk.innovpool.com:23543` | `fast1-ru.innovpool.com:23543` → `fast2-ru.innovpool.com:23543` → `eu3.innovpool.com:23543` |

> Existing `innovlab.cc` endpoints remain valid. If plaintext connections are unstable on your network, use SSL.

## Downloads & Verification

- **Official Releases & Checksums**: <https://github.com/getrigeos/INVminer-Release/releases/latest>
- **Signing Keys**: [trust/README.md](trust/README.md) · [trust/PROXIMA.md](trust/PROXIMA.md)
- **Standalone Windows x64 ZIP**: <https://github.com/getrigeos/INVminer-Release/releases/download/v2.3.0.20/invminer-v2.3.0.20-windows-x86_64.zip>
- **Flight Sheet Generator & Diagnostics**: [rigeos.ai](https://rigeos.ai/?src=invminer-readme)

---

## 中文说明

统一版 GPU 矿工，支持 **TRAI（Tenrai TenQ，NVIDIA & AMD）**、**PRL（Pearl）**、**QUAN**、**Z0（QPoW）**、**NEB（1.1.0）**、**MCA（MercaHash V2）**、**NOID** 与 **PROX（Proxima upgrade-6）**。

- **当前版本**：[v2.3.0.20](https://github.com/getrigeos/INVminer-Release/releases/tag/v2.3.0.20)
- **社区支持与反馈（Discord）**：<https://discord.gg/NDVsmSJ72X>
- **抽水策略**：连 InnovPool / InnovLab TLS 矿池（`*.innovpool.com` / `*.innovlab.cc`）全部 InnovPool 币种 **0% 抽水**；外部矿池 PRL / QUAN 为 **1%**（PF 池 0%，QUAN 在 InnovPool TLS 亦为 0%），NEB / MCA / NOID / PROX 为 **2%**（TRAI / Z0 为 **0%**）。如果你所在网络的明文连接不稳定，请使用 SSL。
- **飞行表（HK / EU 分开推荐，`fast` 节点在前、高防节点在后）**：
  - **HiveOS / Linux 飞行表**：[hiveos-flysheet/](hiveos-flysheet/README.md)（HiveOS 安装包 URL：`https://github.com/getrigeos/INVminer-Release/releases/download/v2.3.0.20/invminer-2.3.0.20.tar.gz`）
  - **Windows 飞行表（需配合 RigeOS Win Client 使用）**：[rigeos-win-flysheet/](rigeos-win-flysheet/README.md)（客户端下载：[RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest) · [安装包 `.exe`](https://github.com/getrigeos/rigeos-win-client/releases/download/rigeosclient-v0.1.64/RigeOS-Win-Client-Setup-0.1.64.exe)）
