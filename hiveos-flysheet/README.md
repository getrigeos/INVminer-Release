# hiveos-flysheet

Paste-ready HiveOS Custom Miner flight sheets for **INVminer v2.3.0.26** (`invminer-2.3.0.26.tar.gz`, dual CUDA 12 + CUDA 13 auto-selection).

- **Separate HK (Asia) and EU (Europe) sheets**: pick the region closest to your farm.
- **Fast nodes first, DDoS-protected (high-defense) nodes as failover**: every InnovPool / InnovLab sheet orders low-latency `fast-*` TLS endpoints first and falls back to DDoS-protected TLS endpoints (`hk.innovpool.com`, `eu3.innovpool.com`, `global.innovpool.com`, etc.).
- **0% developer fee on InnovPool / InnovLab**: all sheets use `stratum+ssl://` TLS endpoints so INVminer verifies InnovPool / InnovLab automatically (`NOID`, `NEB`, `PROX`, `QUAN`, and `MCA` are all **0% fee** on InnovPool / InnovLab TLS pools).

**Pool domains.** InnovPool and InnovLab serve the same pools. New endpoint tables and examples use `innovpool.com` by default. Existing `innovlab.cc` sheets remain valid. Copy each region’s complete list from **Start Mining** on the chosen coin site, preserving its domain, protocol, port and failover order. [InnovPool](https://innovpool.com/) · [InnovLab](https://innovlab.cc/)

## Recommended Flight Sheets (HK vs EU)

| Coin | Region | Flight Sheet | Ordered TLS Pools (`fast` first → DDoS-protected fallback) |
| --- | --- | --- | --- |
| **TRAI** | HK (Asia) | [TRAI.INVminer.innovlab.hiveos.hk.2.3.0.26.json](TRAI/TRAI.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:24243` → `fast-hk2:24243` → `hk:24243` → `hk2:24243` |
| **TRAI** | EU (Europe) | [TRAI.INVminer.innovlab.hiveos.eu.2.3.0.26.json](TRAI/TRAI.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:24243` → `fast2-ru:24243` → `eu3:24243` → `global:24243` |
| **Z0** | HK (Asia) | [Z0.INVminer.innovlab.hiveos.hk.2.3.0.26.json](Z0/Z0.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:24143` → `fast-hk2:24143` → `hk:24143` → `hk2:24143` |
| **Z0** | EU (Europe) | [Z0.INVminer.innovlab.hiveos.eu.2.3.0.26.json](Z0/Z0.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:24143` → `fast2-ru:24143` → `eu3:24143` → `global:24143` |
| **MCA** | HK (Asia) | [MCA.INVminer.innovlab.hiveos.hk.2.3.0.26.json](MCA/MCA.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:23943` → `fast-hk2:23943` → `hk:23943` → `hk2:23943` |
| **MCA** | EU (Europe) | [MCA.INVminer.innovlab.hiveos.eu.2.3.0.26.json](MCA/MCA.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:23943` → `fast2-ru:23943` → `eu3:23943` → `global:23943` |
| **NOID** | HK (Asia) | [NOID.INVminer.innovlab.hiveos.hk.2.3.0.26.json](NOID/NOID.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:23843` → `fast-hk2:23843` → `hk:23843` → `hk2:23843` |
| **NOID** | EU (Europe) | [NOID.INVminer.innovlab.hiveos.eu.2.3.0.26.json](NOID/NOID.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:23843` → `fast2-ru:23843` → `global:23843` |
| **NEB** | HK (Asia) | [NEB.INVminer.innovlab.hiveos.hk.2.3.0.26.json](NEB/NEB.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:4370` → `fast-hk2:4370` → `hk:4370` |
| **NEB** | EU (Europe) | [NEB.INVminer.innovlab.hiveos.eu.2.3.0.26.json](NEB/NEB.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:4370` → `fast2-ru:4370` → `eu3:4370` → `neb:4370` |
| **PROX** | HK (Asia) | [PROX.INVminer.innovlab.hiveos.hk.2.3.0.26.json](PROX/PROX.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:19701` → `fast-hk2:19701` → `hk:19701` |
| **PROX** | EU (Europe) | [PROX.INVminer.innovlab.hiveos.eu.2.3.0.26.json](PROX/PROX.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:19701` → `fast2-ru:19701` → `eu3:19701` |
| **QUAN** | HK (Asia) | [QUAN.INVminer.innovlab.hiveos.hk.2.3.0.26.json](QUAN/QUAN.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:23543` → `fast-hk2:23543` → `hk:23543` |
| **QUAN** | EU (Europe) | [QUAN.INVminer.innovlab.hiveos.eu.2.3.0.26.json](QUAN/QUAN.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:23543` → `fast2-ru:23543` → `eu3:23543` |

## Usage

- **HiveOS Custom Miner**:
  - Miner: `Custom` → Installation URL: `https://github.com/getrigeos/INVminer-Release/releases/download/v2.3.0.26/invminer-2.3.0.26.tar.gz`
  - Template: `%WAL%.%WORKER_NAME%`, Pass: `x`, Extra config: `--coin trai` / `--coin z0` / `--coin mca` / `--coin noid` / `--coin neb` / `--coin proxima` / `--coin quan`
  - Pool URL: copy the ordered `url` value (comma-separated) from your region's JSON file above.
- **RigeOS Web (Linux / HiveOS)**: open the Flight Sheets page → **Import from clipboard**, paste the entire JSON, bind your wallet, and apply.

For Windows rigs, see [rigeos-win-flysheet](../rigeos-win-flysheet/README.md) (for use with **RigeOS Win Client**).

---

## 中文说明

本目录提供适用于 **INVminer v2.3.0.26** 的 HiveOS 自定义矿工飞行表（`invminer-2.3.0.26.tar.gz`，内置 CUDA 12 + CUDA 13 自动选择）。

- **HK（亚洲）与 EU（欧洲/俄区）分开推荐**：请按矿场所在区域选择对应文件。
- **节点排序原则：`fast` 节点在前，高防节点在后**：优先连接低延迟 `fast-*` TLS 入口，高防节点（如 `hk.innovpool.com`、`eu3.innovpool.com`、`global.innovpool.com` 等）作为自动容灾备份。
- **InnovPool / InnovLab 矿池 0% 抽水**：全部飞行表均使用 `stratum+ssl://` TLS 入口，连接 InnovPool / InnovLab 矿池自动认证并执行 **0% 抽水**（`MCA`、`NOID`、`NEB`、`PROX`、`QUAN` 均为 0%）。

**矿池域名。** 两个域名提供相同的矿池服务，新编端点表和示例优先使用 `innovpool.com`，现有 `innovlab.cc` 飞行表继续有效。从所选域名的币种站「开始挖矿」复制完整地域列表，保留其域名、协议、端口及主备顺序。[InnovPool](https://innovpool.com/) · [InnovLab](https://innovlab.cc/)

### 推荐飞行表（HK / EU 分区）

| 币种 | 区域 | 飞行表文件 | 有序 TLS 矿池列表（`fast` 在前 → 高防兜底） |
| --- | --- | --- | --- |
| **TRAI** | HK（亚洲） | [TRAI.INVminer.innovlab.hiveos.hk.2.3.0.26.json](TRAI/TRAI.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:24243` → `fast-hk2:24243` → `hk:24243` → `hk2:24243` |
| **TRAI** | EU（欧洲） | [TRAI.INVminer.innovlab.hiveos.eu.2.3.0.26.json](TRAI/TRAI.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:24243` → `fast2-ru:24243` → `eu3:24243` → `global:24243` |
| **Z0** | HK（亚洲） | [Z0.INVminer.innovlab.hiveos.hk.2.3.0.26.json](Z0/Z0.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:24143` → `fast-hk2:24143` → `hk:24143` → `hk2:24143` |
| **Z0** | EU（欧洲） | [Z0.INVminer.innovlab.hiveos.eu.2.3.0.26.json](Z0/Z0.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:24143` → `fast2-ru:24143` → `eu3:24143` → `global:24143` |
| **MCA** | HK（亚洲） | [MCA.INVminer.innovlab.hiveos.hk.2.3.0.26.json](MCA/MCA.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:23943` → `fast-hk2:23943` → `hk:23943` → `hk2:23943` |
| **MCA** | EU（欧洲） | [MCA.INVminer.innovlab.hiveos.eu.2.3.0.26.json](MCA/MCA.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:23943` → `fast2-ru:23943` → `eu3:23943` → `global:23943` |
| **NOID** | HK（亚洲） | [NOID.INVminer.innovlab.hiveos.hk.2.3.0.26.json](NOID/NOID.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:23843` → `fast-hk2:23843` → `hk:23843` → `hk2:23843` |
| **NOID** | EU（欧洲） | [NOID.INVminer.innovlab.hiveos.eu.2.3.0.26.json](NOID/NOID.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:23843` → `fast2-ru:23843` → `global:23843` |
| **NEB** | HK（亚洲） | [NEB.INVminer.innovlab.hiveos.hk.2.3.0.26.json](NEB/NEB.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:4370` → `fast-hk2:4370` → `hk:4370` |
| **NEB** | EU（欧洲） | [NEB.INVminer.innovlab.hiveos.eu.2.3.0.26.json](NEB/NEB.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:4370` → `fast2-ru:4370` → `eu3:4370` → `neb:4370` |
| **PROX** | HK（亚洲） | [PROX.INVminer.innovlab.hiveos.hk.2.3.0.26.json](PROX/PROX.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:19701` → `fast-hk2:19701` → `hk:19701` |
| **PROX** | EU（欧洲） | [PROX.INVminer.innovlab.hiveos.eu.2.3.0.26.json](PROX/PROX.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:19701` → `fast2-ru:19701` → `eu3:19701` |
| **QUAN** | HK（亚洲） | [QUAN.INVminer.innovlab.hiveos.hk.2.3.0.26.json](QUAN/QUAN.INVminer.innovlab.hiveos.hk.2.3.0.26.json) | `fast-hk1:23543` → `fast-hk2:23543` → `hk:23543` |
| **QUAN** | EU（欧洲） | [QUAN.INVminer.innovlab.hiveos.eu.2.3.0.26.json](QUAN/QUAN.INVminer.innovlab.hiveos.eu.2.3.0.26.json) | `fast1-ru:23543` → `fast2-ru:23543` → `eu3:23543` |

### 使用方法

- **HiveOS 自定义矿工**：
  - 矿工选择 `Custom`，Installation URL 填：`https://github.com/getrigeos/INVminer-Release/releases/download/v2.3.0.26/invminer-2.3.0.26.tar.gz`
  - 钱包模板 `%WAL%.%WORKER_NAME%`，密码 `x`，附加参数填 `--coin trai` / `--coin z0` / `--coin mca` / `--coin noid` / `--coin neb` / `--coin proxima` / `--coin quan`
  - Pool URL 直接复制对应区域 JSON 中的 `url` 字段即可。
- **RigeOS 网页端（Linux / HiveOS）**：打开飞行表页面 → **从剪贴板导入** → 粘贴完整 JSON → 绑定钱包并应用。

Windows 矿机请使用 [rigeos-win-flysheet](../rigeos-win-flysheet/README.md)（需配合 **RigeOS Win Client** 使用）。
