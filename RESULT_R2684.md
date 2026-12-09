# RESULT R2684

- 时间：2026-12-09 09:51 CST
- provider: getxapi（共享 X 未调用；scripts/x_budget.py 读到共享 remaining 19，near-exhausted，softCap 8；按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫，不砍栏）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：32 次成功读 = 25 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 打新 user/search 1 + 静号 打新 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions LayerZero/DogeEVM/BTC 3 + 其余 mentions Elysium 1）+ 7 次 user/tweets（@FrostyWaddle_RH、@piglets_hq、@TheEyesBTC、@KitzyClubz、@glasslaunch、@Quantum_koala01、@dotaipack）。本轮无 429/5xx。余额 38.572 → 38.54，spendUsdEst ≈ $0.032
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1200 @envisetech → 1250 @pixelmonsv2tr（50 号，1200-1249，4 条 from: 查询 11/20/20/20 帖；分片 50 号全部已在库）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]
- 静号轮换：本轮 打新（index 0）；下一轮 silentNext=挖矿（x_budget.silent_rotation(2685)）
- kwDeferred: []

## 新收录

- **frosty-waddles — Frosty Waddles（@FrostyWaddle_RH，打新 / Robinhood Chain）**
  - 理由：Robinhood Chain 企鹅 NFT，684 限量免费 mint；官号 12-09 08:55 CST 首帖 “THE FROSTY WADDLES COLONY IS FORMED … Apply GTD HERE”，08:56 CST 预告 selection details / checker；官网 https://frostywaddle.world/ 200 并回链 x.com/FrostyWaddle_RH；官号蓝标、2026-10-20 建号、2,590 粉 / 2 帖，极早期。DS 首筛与复核（均思考开启）均判 admit，dsFallback=false。
  - links.x = links.twitter = https://x.com/FrostyWaddle_RH；focus=false；candidate.round=2684；newThisRound=true
  - 风险：mint 钟点未公布（官网 Soon，倒计时全 0）；官号资料栏网站为空（官网→官推单向回链）；团队/合约未披露，已见第三方返利推广。
- 观察但未收录：@piglets_hq（官号 12-09 00:03 CST WL 申请开启，无 mint 钟点；多轮观察 → 维持）、@RATSBNB（仅 31 粉第三方喊单号推 CheesePad 预售）、@Pairdfamily、@pecunfinance、@modelosfinance、Clearpad（个人号 testnet）、@TheSuitedApes（第三方复盘提及）。

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新仍 12-09 09:03 CST “PUBLIC MINT IS LIVE”，无新帖、无改期。R2675 已通知 → 不重复。
- Quantum Koala Public 12-09 07:00 CST 已开闸（R2664 已通知）。DotAIPack Genesis 08:00 CST 已开（R2679 新收录并通知），官号无新帖。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST：官号无新帖；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- scanwin 扫库内 schedule：now～+2.5h 无新的 mint/open 窗口。

## silentAccounts

- ran: true（打新轮换 index 0：user/search “fair mint” 首次成功，20 个 0 粉 0 帖壳号；silent mentions 成功 20 帖，命中 @FrostyWaddle_RH 第三方 WL 推广）
- seen/sentToReview/admitted/skipped: 31/0/0/31（{"posts_unknown": 20, "already_in_library": 7, "profile_unresolved": 4}；deferred：RATSBNB、FrostyWaddle_RH、TheSuitedApes、piglets_hq）。filter 脚本送审 0；Frosty Waddles 由执行端 user/tweets 核实官号后送 DS 首筛/复核判 admit。

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 09:51 CST

## notify

true — 真新收录 Frosty Waddles（@FrostyWaddle_RH）；≤2h 仅 The Eyes Public 已开闸（R2675 已通知）；推送无失败。

alertMessage：
```
【早期打新雷达 R2684】
新收录：Frosty Waddles（@FrostyWaddle_RH）— Robinhood Chain 企鹅 NFT，限量 684 枚免费 mint（仅 gas），官网 frostywaddle.world 已回链官推，12-09 08:55 CST 首发 GTD 申请入口，账号蓝标+2 帖极早期。风险：mint 时间未公布（倒计时全 0），团队与合约未披露，已见第三方返利链接。
面板：https://reboot7454.github.io/early-scout/
```

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2684）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: （推送后回填）
