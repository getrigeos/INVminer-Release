# rigeos-win-flysheet (For RigeOS Win Client)

> **IMPORTANT**: These Windows flight sheets are designed for **[RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest)** (`v0.1.39+`, latest `v0.1.64`). They reference the official R-scripts wrapper package (`INVminer-rigeos-win-2.3.0.15.zip`) from [getrigeos/INVminer-rigeos-win-release](https://github.com/getrigeos/INVminer-rigeos-win-release/releases/tag/v2.3.0.15), which bundles the unmodified official Windows binaries.
>
> - **Download RigeOS Win Client**: <https://github.com/getrigeos/rigeos-win-client/releases/latest>
> - **Direct Installer (`.exe`)**: <https://github.com/getrigeos/rigeos-win-client/releases/download/rigeosclient-v0.1.64/RigeOS-Win-Client-Setup-0.1.64.exe>

Each JSON file is a paste-ready flight sheet without a wallet. InnovPool / InnovLab sheets are separated by region (**HK** vs **EU**) and ordered with **low-latency `fast-*` TLS endpoints first, followed by DDoS-protected fallback endpoints**.

**Pool domains.** InnovPool and InnovLab serve the same pools. New endpoint tables and examples use `innovpool.com` by default. Existing `innovlab.cc` sheets remain valid. Copy each region’s complete list from **Start Mining** on the chosen coin site, preserving its domain, protocol, port and failover order. [InnovPool](https://innovpool.com/) · [InnovLab](https://innovlab.cc/)

## Recommended Flight Sheets (HK vs EU)

| Coin | Region / Pool | Flight Sheet | Ordered TLS Pools (`fast` first → DDoS-protected fallback) |
| --- | --- | --- | --- |
| **TRAI** | HK (InnovPool) | [TRAI.INVminer.innovlab.win.hk.2.3.0.15.json](TRAI/TRAI.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:24243` → `fast-hk2:24243` → `hk:24243` → `hk2:24243` |
| **TRAI** | EU (InnovPool) | [TRAI.INVminer.innovlab.win.eu.2.3.0.15.json](TRAI/TRAI.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:24243` → `fast2-ru:24243` → `eu3:24243` → `global:24243` |
| **Z0** | HK (InnovPool) | [Z0.INVminer.innovlab.win.hk.2.3.0.15.json](Z0/Z0.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:24143` → `fast-hk2:24143` → `hk:24143` → `hk2:24143` |
| **Z0** | EU (InnovPool) | [Z0.INVminer.innovlab.win.eu.2.3.0.15.json](Z0/Z0.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:24143` → `fast2-ru:24143` → `eu3:24143` → `global:24143` |
| **MCA** | HK (InnovPool) | [MCA.INVminer.innovlab.win.hk.2.3.0.15.json](MCA/MCA.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:23943` → `fast-hk2:23943` → `hk:23943` → `hk2:23943` |
| **MCA** | EU (InnovPool) | [MCA.INVminer.innovlab.win.eu.2.3.0.15.json](MCA/MCA.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:23943` → `fast2-ru:23943` → `eu3:23943` → `global:23943` |
| **NOID** | HK (InnovPool) | [NOID.INVminer.innovlab.win.hk.2.3.0.15.json](NOID/NOID.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:23843` → `fast-hk2:23843` → `hk:23843` → `hk2:23843` |
| **NOID** | EU (InnovPool) | [NOID.INVminer.innovlab.win.eu.2.3.0.15.json](NOID/NOID.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:23843` → `fast2-ru:23843` → `global:23843` |
| **NEB** | HK (InnovPool) | [NEB.INVminer.innovlab.win.hk.2.3.0.15.json](NEB/NEB.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:4370` → `fast-hk2:4370` → `hk:4370` |
| **NEB** | EU (InnovPool) | [NEB.INVminer.innovlab.win.eu.2.3.0.15.json](NEB/NEB.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:4370` → `fast2-ru:4370` → `eu3:4370` → `neb:4370` |
| **PROX** | HK (InnovPool) | [PROX.INVminer.innovlab.win.hk.2.3.0.15.json](PROX/PROX.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:19701` → `fast-hk2:19701` → `hk:19701` |
| **PROX** | EU (InnovPool) | [PROX.INVminer.innovlab.win.eu.2.3.0.15.json](PROX/PROX.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:19701` → `fast2-ru:19701` → `eu3:19701` |
| **QUAN** | HK (InnovPool) | [QUAN.INVminer.innovlab.win.hk.2.3.0.15.json](QUAN/QUAN.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:23543` → `fast-hk2:23543` → `hk:23543` |
| **QUAN** | EU (InnovPool) | [QUAN.INVminer.innovlab.win.eu.2.3.0.15.json](QUAN/QUAN.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:23543` → `fast2-ru:23543` → `eu3:23543` |
| **QUAN** | Kryptex | [QUAN.INVminer.kryptex.win.2.3.0.15.json](QUAN/QUAN.INVminer.kryptex.win.2.3.0.15.json) | `qtc.kryptex.network:8049` → `qtc-hk` → `qtc-eu` |

## Usage with RigeOS Win Client

1. Install and open **[RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest)**.
2. Copy the entire content of your coin & region JSON file above.
3. In RigeOS Win Client, go to **Flight Sheets → Import flight sheet → Paste clipboard**, bind your wallet, and click **Import**.
4. Select the sheet and click **Apply to this rig** (the client automatically downloads and verifies `INVminer-rigeos-win-2.3.0.15.zip`).

For HiveOS / Linux rigs, see [hiveos-flysheet](../hiveos-flysheet/README.md).

---

## 中文说明（需配合 RigeOS Win Client 使用）

> **重要提示**：本目录下的 Windows 飞行表需配合 **[RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest)**（`v0.1.39+`，最新版 `v0.1.64`）使用。飞行表中的 `install_url` 指向 [getrigeos/INVminer-rigeos-win-release](https://github.com/getrigeos/INVminer-rigeos-win-release/releases/tag/v2.3.0.15) 封装包（官方 Windows 二进制原样不改）。
>
> - **下载 RigeOS Win Client**：<https://github.com/getrigeos/rigeos-win-client/releases/latest>
> - **安装包直链（`.exe`）**：<https://github.com/getrigeos/rigeos-win-client/releases/download/rigeosclient-v0.1.64/RigeOS-Win-Client-Setup-0.1.64.exe>

每个 JSON 均为不含钱包的可粘贴飞行表。InnovPool / InnovLab 矿池按区域分为 **HK（亚洲）** 与 **EU（欧洲/俄区）**，均按 **`fast` 节点在前、高防节点在后** 排序，且全程走 TLS（InnovPool / InnovLab 矿池自动认证 **0% 抽水**）。

**矿池域名。** 两个域名提供相同的矿池服务，新编端点表和示例优先使用 `innovpool.com`，现有 `innovlab.cc` 飞行表继续有效。从所选域名的币种站「开始挖矿」复制完整地域列表，保留其域名、协议、端口及主备顺序。[InnovPool](https://innovpool.com/) · [InnovLab](https://innovlab.cc/)

### 推荐飞行表（HK / EU 分区）

| 币种 | 区域 / 矿池 | 飞行表文件 | 有序 TLS 矿池列表（`fast` 在前 → 高防兜底） |
| --- | --- | --- | --- |
| **TRAI** | HK（InnovPool） | [TRAI.INVminer.innovlab.win.hk.2.3.0.15.json](TRAI/TRAI.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:24243` → `fast-hk2:24243` → `hk:24243` → `hk2:24243` |
| **TRAI** | EU（InnovPool） | [TRAI.INVminer.innovlab.win.eu.2.3.0.15.json](TRAI/TRAI.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:24243` → `fast2-ru:24243` → `eu3:24243` → `global:24243` |
| **Z0** | HK（InnovPool） | [Z0.INVminer.innovlab.win.hk.2.3.0.15.json](Z0/Z0.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:24143` → `fast-hk2:24143` → `hk:24143` → `hk2:24143` |
| **Z0** | EU（InnovPool） | [Z0.INVminer.innovlab.win.eu.2.3.0.15.json](Z0/Z0.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:24143` → `fast2-ru:24143` → `eu3:24143` → `global:24143` |
| **MCA** | HK（InnovPool） | [MCA.INVminer.innovlab.win.hk.2.3.0.15.json](MCA/MCA.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:23943` → `fast-hk2:23943` → `hk:23943` → `hk2:23943` |
| **MCA** | EU（InnovPool） | [MCA.INVminer.innovlab.win.eu.2.3.0.15.json](MCA/MCA.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:23943` → `fast2-ru:23943` → `eu3:23943` → `global:23943` |
| **NOID** | HK（InnovPool） | [NOID.INVminer.innovlab.win.hk.2.3.0.15.json](NOID/NOID.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:23843` → `fast-hk2:23843` → `hk:23843` → `hk2:23843` |
| **NOID** | EU（InnovPool） | [NOID.INVminer.innovlab.win.eu.2.3.0.15.json](NOID/NOID.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:23843` → `fast2-ru:23843` → `global:23843` |
| **NEB** | HK（InnovPool） | [NEB.INVminer.innovlab.win.hk.2.3.0.15.json](NEB/NEB.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:4370` → `fast-hk2:4370` → `hk:4370` |
| **NEB** | EU（InnovPool） | [NEB.INVminer.innovlab.win.eu.2.3.0.15.json](NEB/NEB.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:4370` → `fast2-ru:4370` → `eu3:4370` → `neb:4370` |
| **PROX** | HK（InnovPool） | [PROX.INVminer.innovlab.win.hk.2.3.0.15.json](PROX/PROX.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:19701` → `fast-hk2:19701` → `hk:19701` |
| **PROX** | EU（InnovPool） | [PROX.INVminer.innovlab.win.eu.2.3.0.15.json](PROX/PROX.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:19701` → `fast2-ru:19701` → `eu3:19701` |
| **QUAN** | HK（InnovPool） | [QUAN.INVminer.innovlab.win.hk.2.3.0.15.json](QUAN/QUAN.INVminer.innovlab.win.hk.2.3.0.15.json) | `fast-hk1:23543` → `fast-hk2:23543` → `hk:23543` |
| **QUAN** | EU（InnovPool） | [QUAN.INVminer.innovlab.win.eu.2.3.0.15.json](QUAN/QUAN.INVminer.innovlab.win.eu.2.3.0.15.json) | `fast1-ru:23543` → `fast2-ru:23543` → `eu3:23543` |
| **QUAN** | Kryptex | [QUAN.INVminer.kryptex.win.2.3.0.15.json](QUAN/QUAN.INVminer.kryptex.win.2.3.0.15.json) | `qtc.kryptex.network:8049` → `qtc-hk` → `qtc-eu` |

### 配合 RigeOS Win Client 使用步骤

1. 下载并安装 **[RigeOS Win Client](https://github.com/getrigeos/rigeos-win-client/releases/latest)**。
2. 复制上方对应币种与区域的完整 JSON 内容。
3. 在 RigeOS Win Client 中进入 **飞行表 → 导入飞行表 → 粘贴剪贴板**，绑定钱包后点 **导入**。
4. 选中导入的飞行表，点 **应用到本机**（客户端会自动下载并校验 `INVminer-rigeos-win-2.3.0.15.zip` 开挖）。

HiveOS / Linux 矿机请使用 [hiveos-flysheet](../hiveos-flysheet/README.md)。
