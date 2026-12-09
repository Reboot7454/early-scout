# RESULT R2678

- 时间：2026-12-09 08:09 CST
- provider: getxapi（共享 X 未调用；07:56 与 08:01 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted；08:00 CST 重置后 remaining 仍为 19，未补满，按规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：28 次成功读 = 24 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 Elysium mentions 1 + 核心栏 5 含打新 + 薄栏 mentions LayerZero/DogeEVM/BTC 3 + 其余 mentions Elysium 1）+ 4 次 user/tweets（@TheEyesBTC、@Quantum_koala01、@KitzyClubz、@glasslaunch）。静号 user/search “Elysium mint” 主轮 429 x5、重试再 429 x5（退避 5/15/30/60s）→ deferred。余额 38.744 → 38.716，差 ≈ $0.028，balance_total 38.716
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 900 @ditherglyphs → 950 @bianjiayou（50 号，900-949，4 条 from: 查询，全部一次成功）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium（按 meta.mentionsNext / mentionsNextRest）；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]（两组交替）
- kwDeferred: ["silent user/search Elysium mint（429 x10）"]

## 新收录

- **proof-of-wojak — Proof of Wojak（@proofofwojak），挖矿，Solana**
  - 官号（2026-11-29 22:32 CST 建号，62 粉，37 帖，蓝标；资料栏网站 https://proofofwojak.fun）12-08 05:47 CST 帖 “The 5 types of Wojak miner … One free Wojak a day … $POW …”（https://x.com/proofofwojak/status/2130056524651450502）。
  - 官网 https://proofofwojak.fun/ 200，标题 “PROOF OF WOJAK · Mine your own Wojak”；前端 “Your first Wojak every day lands in your wallet as an NFT. Free.”、“Minted as a compressed NFT in the Proof of Wojak collection”（Solscan / Tensor 链接 → Solana）；“$POW on pump.fun”；页面标 “PREVIEW · ON PROOFOFWOJAK.FUN”。官网前端无 x.com 回链。
  - 库内此前无此项目（历史 WOJAGENT / wojak-agent @WOJAK_AGENTID 为另一项目）。DS 首筛 admit、DS 复核 finalAdmit 均含 @proofofwojak。focus=false，candidate.round=2678。
- 观察但未收录：
  - @motiondotxyz、@Prowl_Garden（仅第三方 @ahmedrazaeth watchlist 点名，无官号动态与钟点）
  - @JangdokFi（GIWA 储备货币，前几轮已观察未收；本轮仅 X Article）
  - @Pairdfamily、@pecunfinance（Elysium 上线/迁移无钟点，维持）
  - @qpadstarknet、@CoffrDotFun、@trench_warrior3、@Dosa_coin、@UseCoinbarrel、@ZeroKnownHQ、@corpus_protocol、@giwapunk（本轮无新证据，维持上轮观察）

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新帖仍 07:00 CST 费用说明，无新帖；06:00 CST 帖 WL LIVE / Public 5PM PST / 8PM EST → 09:00 CST；无改期/提前。R2675 已通知进入 ≤2h → 不重复。
- Quantum Koala（@Quantum_koala01）Public 12-09 07:00 CST：已开闸（07:01 CST “Public mint is LIVE”），无改期。R2664 已通知 → 不重复。
- KitzyClubz GTD 12-09 22:00 CST：不在 ≤2h，无改期。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- 库内候选 schedule 时间字段在 now～+2h 之间仅 theeyesbtc publicAtCST 09:00 CST → 无新进入 ≤2h。

## silentAccounts

- ran: true（Elysium 轮换 index 5：silent mentions 成功 20 帖；user/search “Elysium mint” 429 x10 → deferred）
- seen/sentToReview/admitted/skipped: 41/0/0/41（{"already_in_library": 15, "profile_unresolved": 10, "deferred_overflow": 16}）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 08:09 CST

## notify

true — 新收录 Proof of Wojak（@proofofwojak）。

```
【早期打新雷达 R2678】
新收录 Proof of Wojak（@proofofwojak，挖矿 / Solana）：网页按住按钮真实挖矿的像素 Wojak，每天首只免费、以 compressed NFT 进钱包；持 $POW（pump.fun）提升每日产出（10 万/100 万/1000 万 → 3/10/30 只）。官号 12-08 05:47 CST 发 “The 5 types of Wojak miner”；官网 https://proofofwojak.fun/ 在线，标 PREVIEW。新号 62 粉，官网未回链官推，注意防仿站。
≤2h：The Eyes Public 12-09 09:00 CST（R2675 已通知，无改期）。
面板：https://reboot7454.github.io/early-scout/
```

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2678，含 proof-of-wojak）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: 见下方 git 推送后补记
