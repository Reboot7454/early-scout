# RESULT R2682

- 时间：2026-12-09 09:23 CST
- provider: getxapi（共享 X 未调用；09:15 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted；按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫，不砍栏）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：29 次成功读 = 25 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 BTC user/search 1 + 静号 BTC mentions 1 + 核心栏 5 含打新 + 薄栏 mentions LayerZero/DogeEVM/BTC 3 + 其余 mentions Elysium 1）+ 4 次 user/tweets（@TheEyesBTC、@KitzyClubz、@glasslaunch、@Quantum_koala01）。静号 user/search “Ordinals mint” 首轮 429 x5 延后，补跑 1 次成功。余额 38.632 → 38.603，spendUsdEst ≈ $0.029，balance_total 38.603
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1100 @usealchemist → 1150 @FletchAgent（50 号，1100-1149，4 条 from: 查询，全部一次成功；分片 50 号全部已在库）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]
- kwDeferred: []

## 新收录

- **kickback — Kickback ($KICK)（@elykickback），Elysium 生态**
  - 官号 2026-12-08 17:55 UTC（12-09 01:55 CST）建号，20 粉 / 22 帖，蓝标；资料栏网站 https://kickbackpad.online。
  - 官号 12-09 08:30 CST “$KICK is live on Montra … Launch a coin for any X account. Every trade pays its fees on chain into that account's vault on Elysium. The owner signs in with X and claims.”（https://x.com/elykickback/status/2130460120047874262）；12-09 09:13 CST “Turn on Pay in USDC at launch.”（https://x.com/elykickback/status/2130470924139057534）。
  - 官网 kickbackpad.online HTTPS 200，标题 “Kickback · Coins that pay X accounts”，页面 “Live on Elysium · Coins on Montra”，官网链接 x.com/elykickback → 双向互证。
  - $KICK CA 0x8a953bC4e230cF8dd67D638b43C3712701a9936f（官号公布，未链上独立核验）。
  - 库内此前无此项目。DS 首筛 admit、DS 复核 finalAdmit 均含 @elykickback。focus=false，candidate.round=2682。
- 观察但未收录：@UlmaraeEly（官网无回链，4 粉）、@JoinKrater（无开盘时间，官网 500）、@ScalarHL、@Pairdfamily（“tomorrow”=12-09 无钟点）、@pecunfinance、Clearpad（个人号线程）。

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新仍 12-09 09:03 CST “PUBLIC MINT IS LIVE”，无新帖、无改期。R2675 已通知 → 不重复。
- Quantum Koala Public 12-09 07:00 CST 已开闸（R2664 已通知）。DotAIPack Genesis 08:00 CST 已开（R2679 新收录并通知）。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST：官号无新帖；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。

## silentAccounts

- ran: true（BTC 轮换 index 9：user/search “Ordinals mint” 首轮 429 x5 后补跑成功，20 个 0 粉 0 帖壳号；silent mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 21/0/0/21（{"already_in_library": 2, "profile_unresolved": 10, "deferred_overflow": 9}）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 09:23 CST

## notify

true — 真新收录 Kickback（@elykickback）。

【早期打新雷达 R2682】
新收录 1：Kickback（@elykickback）— Elysium 上基于 Montra 的发币台，可为任意 X 账号发币，交易手续费按链上规则回流到该 X 账号金库；$KICK 已上线 Montra。官推与官网 kickbackpad.online 双向互证。
注意：账号 12-08（UTC）新建、20 粉，合约未独立核验，Elysium 新盘波动大。
≤2h：仅 The Eyes Public 12-09 09:00 CST 已开闸（R2675 已通知，不重复）。
面板 https://reboot7454.github.io/early-scout/

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2682，含 kickback）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: (pending)
