# RESULT R2677

- 时间：2026-12-09 07:47 CST（触发 07:30 CST）
- provider: getxapi（共享 X 未调用；07:43 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted，早于 08:00 CST 重置，按用户 2026-12-08 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：29 次成功读 = 25 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 LayerZero user/search 1 + 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions Starknet/Tape电路/GIWA 3 + 其余 mentions GO盘 1）+ 4 次 user/tweets（@TheEyesBTC、@Quantum_koala01、@KitzyClubz、@glasslaunch）。静号 user/search “LayerZero OFT” 前 3 次 429、退避后第 4 次成功。余额 38.773 → 38.744，差 ≈ $0.029，balance_total 38.744
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 850 @Oddwings_ → 900 @ditherglyphs（50 号，850-899，4 条 from: 查询，全部一次成功）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘（按 meta.mentionsNext / mentionsNextRest，未跑错轮换）；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]（两组交替）
- kwDeferred: 无（静号 user/search 429 x3 后重试成功）

## 新收录

- **codemen — CodeMen（@CodemenTech），台子/Meme，Robinhood Chain**
  - 官号 12-09 07:29 CST 原帖 “RWA Launches are live on CodeMen. Launch a token backed by a basket of tokenized stocks on Robinhood Chain.”（https://x.com/CodemenTech/status/2130444656630718530），7 种 EARN 股票篮子可选；费用 50% 进篮子背书、35% 归创作者、10% $CODEMEN 回购销毁、5% 金库。
  - 官网 https://codemen.fun/ 200，页面含 x.com/CodemenTech（官网回链官推）；官推资料栏网站 codemen.fun。
  - 库内此前无此项目。DS 首筛 admit、DS 复核 finalAdmit 均含 @CodemenTech。focus=false，candidate.round=2677。
  - 注意：CodeMen 是 2026-06 建号的已有发币台（资料栏 “Launchpad for memes backed by Perps”），本次是新增 “RWA Launches” 功能上线。
- 观察但未收录：
  - @qpadstarknet（Starknet 发币台，官网 “LIVE · MAINNET”，官号多为回复他人，无开盘/mint 钟点；此前为静号 deferred handle）
  - @CoffrDotFun（Solana 金库底价 meme 台子；官网 “Coming soon … in development on a Solana test network”）
  - @trench_warrior3（Safe Zone 将登陆 Starknet，仅 “Soon”，非项目主号）
  - @Dosa_coin、@UseCoinbarrel、@pecunfinance、@Pairdfamily、@ZeroKnownHQ、@corpus_protocol、@giwapunk（维持上轮观察）

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新帖仍 07:00 CST 费用说明，无新帖；06:00 CST 帖 WL LIVE / Public 5PM PST / 8PM EST → 09:00 CST；无改期/提前。R2675 已通知进入 ≤2h → 不重复。
- Quantum Koala（@Quantum_koala01）Public 12-09 07:00 CST：已开闸（07:01 CST “Public mint is LIVE”），无改期。R2664 已通知 → 不重复。
- KitzyClubz GTD 12-09 22:00 CST（官号 GTD 2:00 PM UTC）：不在 ≤2h，无改期。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- 库内候选 schedule 07:30–09:50 CST 之间无其他 mint/open 窗口 → 无新进入 ≤2h。

## silentAccounts

- ran: true（LayerZero 轮换：user/search “LayerZero OFT” 429 x3 后成功 11 用户；mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 12/0/0/12（{"already_in_library": 3, "profile_unresolved": 9}）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 07:47 CST

## notify

true — 新收录 CodeMen（@CodemenTech）。

```
【早期打新雷达 R2677】
新收录 CodeMen（@CodemenTech，台子/Meme / Robinhood Chain）：官号 12-09 07:29 CST 官宣 “RWA Launches are live on CodeMen”，可发行由 7 种代币化股票篮子背书的新币；费用 50% 进篮子背书、35% 归创作者、10% 回购销毁 $CODEMEN、5% 进金库。官网 https://codemen.fun/ 回链官推。
≤2h：The Eyes Public 12-09 09:00 CST（R2675 已通知，无改期）。
面板：https://reboot7454.github.io/early-scout/
```

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2677，含 codemen）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: ed3120d
