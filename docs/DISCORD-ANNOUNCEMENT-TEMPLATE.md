# INVminer Discord Release Announcement Template (Default)

All future INVminer Discord release announcements MUST follow this template by default unless explicitly instructed otherwise by the owner.

## Rules

1. **No competitor names**: Always compare neutrally as `vs. Other Public Miners (same blocks)` / `对比同块其他公开矿工`. Do not name specific competitor miners.
2. **Compact structure**:
   - Title + 2-line summary (fee policy + key change/compatibility).
   - Monospace ```text benchmark table (`0 invalid / 0 rejected`) + at most 1 short comparability note.
   - **No** separate "Key Highlights / 核心亮点" bullet section, and **no** multi-line per-GPU/per-block footnotes below the table.
3. **Required links (GitHub + InnovLab only)**:
   - Use the coin’s InnovPool URL for new announcements (e.g. `https://noid.innovpool.com/`). The matching `innovlab.cc` site remains available. Copy the full regional endpoint list from **Start Mining** on the linked site. Use the same host suffix in commands, fast nodes and protected backups in both languages.
   - InnovLab official Discord (`https://discord.gg/NDVsmSJ72X`).
   - GitHub Release page (`https://github.com/getrigeos/INVminer-Release/releases/tag/v<VERSION>`).
   - HiveOS Custom Miner URL (`https://github.com/getrigeos/INVminer-Release/releases/download/v<VERSION>/invminer-<VERSION>.tar.gz`).
   - HiveOS Flight Sheets (`https://github.com/getrigeos/INVminer-Release/tree/main/hiveos-flysheet/<COIN>`).
   - Windows Flight Sheets (`https://github.com/getrigeos/INVminer-Release/tree/main/rigeos-win-flysheet/<COIN>`).
   - RigeOS Win Client (`https://github.com/getrigeos/rigeos-win-client/releases`).
   - **Never** include any COS / non-GitHub download links.
4. **SSL wording**: Always use:
   - EN: `If plaintext connections are unstable on your network, use SSL.`
   - ZH: `如果你所在网络的明文连接不稳定，请使用 SSL。`
5. **Discord character limit**: Keep each language message **under 2,000 characters** and post English and Chinese as separate messages.

---

## English Template

````markdown
🚀 **INVminer v<VERSION> — All-GPU <COIN> Miner (Linux / HiveOS / Windows)**

**0% dev fee on InnovLab Pool (TLS) · <EXT_FEE> on external pools**
<ONE_LINE_KEY_CHANGE_AND_POOL_COMPATIBILITY>

📊 **Measured on Identical Mainnet Blocks (`0 invalid / 0 rejected`)**
```text
GPU                   INVminer v<VERSION>   vs. Other Public Miners (same blocks)
---------------------------------------------------------------------------------
<GPU_1>               <HASHRATE_1>          <ADVANTAGE_1>
<GPU_2>               <HASHRATE_2>          <ADVANTAGE_2>
```
*(Optional 1-line comparability note, e.g., NEB hashrate depends on block models — always compare side-by-side on the same blocks.)*

### Links & Downloads
- **InnovLab <COIN> Pool (0% dev fee via TLS)**: https://<coin_lower>.innovpool.com/
- **InnovLab Discord**: https://discord.gg/NDVsmSJ72X
- **GitHub Release (Linux / HiveOS / Windows)**: https://github.com/getrigeos/INVminer-Release/releases/tag/v<VERSION>
- **HiveOS Custom Miner URL**:
  `https://github.com/getrigeos/INVminer-Release/releases/download/v<VERSION>/invminer-<VERSION>.tar.gz`
- **HiveOS Flight Sheets (HK / EU, fast-first SSL)**: https://github.com/getrigeos/INVminer-Release/tree/main/hiveos-flysheet/<COIN>
- **Windows Flight Sheets (with RigeOS Win Client)**: https://github.com/getrigeos/INVminer-Release/tree/main/rigeos-win-flysheet/<COIN>
- **RigeOS Win Client**: https://github.com/getrigeos/rigeos-win-client/releases

> Tip: Use `stratum+ssl://` on InnovLab Pool for **0% dev fee**. If plaintext connections are unstable on your network, use SSL.
````

---

## 中文模板

````markdown
🚀 **INVminer v<VERSION> 正式版 — 全系显卡领先的 <COIN> 矿工（Linux / HiveOS / Windows）**

**InnovLab 矿池（TLS）0% 抽水 · 外部矿池 <EXT_FEE> 抽水**
<一句话核心改动与矿池兼容性说明>

📊 **同主网区块实测表现（`0` 无效份额，同卡同块）**
```text
显卡                  INVminer v<VERSION>   对比同块其他公开矿工
------------------------------------------------------------------
<GPU_1>               <HASHRATE_1>          领先 <ADVANTAGE_1>
<GPU_2>               <HASHRATE_2>          领先 <ADVANTAGE_2>
```
*（可选单行说明，例如：NEB 算力会随区块模型变化，欢迎在同区块下直接实测对比。）*

### 链接与下载
- **InnovLab <COIN> 矿池（TLS 0% 抽水）**：https://<coin_lower>.innovpool.com/
- **InnovLab 官方 Discord**：https://discord.gg/NDVsmSJ72X
- **GitHub 正式发布页（Linux / HiveOS / Windows）**：https://github.com/getrigeos/INVminer-Release/releases/tag/v<VERSION>
- **HiveOS 自定义矿工包链接**：
  `https://github.com/getrigeos/INVminer-Release/releases/download/v<VERSION>/invminer-<VERSION>.tar.gz`
- **HiveOS 飞行表（HK / EU 分开，fast 在前 + SSL）**：https://github.com/getrigeos/INVminer-Release/tree/main/hiveos-flysheet/<COIN>
- **Windows 飞行表（配合 RigeOS Win Client 使用）**：https://github.com/getrigeos/INVminer-Release/tree/main/rigeos-win-flysheet/<COIN>
- **RigeOS Win Client 下载**：https://github.com/getrigeos/rigeos-win-client/releases

> 提示：连接 InnovLab 矿池请使用 `stratum+ssl://` 享受 **0% 抽水**。如果你所在网络的明文连接不稳定，请使用 SSL。
````
