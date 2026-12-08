# RESULT R2673

- 时间：2026-12-09 06:33 CST（触发 2026-12-09 06:24 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: PENDING
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：25/25 个栏位读成功，全部一次成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 打新 user/search “fair mint” 1（20 用户）+ 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 2 次 user/tweets（@Quantum_koala01、@TheEyesBTC）。余额 38.885 → 38.858，差 ≈ $0.027，balance_total 38.858
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 650 @DropMinters → 700 @bubbletradin（50 号，650-699，4 条 from: 查询）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- kwDeferred: 无

## 新收录

- 无。DS 首筛（思考开启，JSON 可解析）admit=[]；DS 复核 finalAdmit=[]。
- 上一轮 newThisRound（R2672 为空）已清除；meta.newThisRound = []。

观察但未收录：
- @Elyroute（建号 2026-10-31，138 粉，elyroute.xyz 页面回链 @Elyroute）：06:19 CST “$ELYROUTE is LIVE on @Enter_Elysium 0x01b40e55…”。库内旧卡 elyroute（R2346）是 @elyrouteu / elyroute.space / 0x2da4…c195，账号、域名、合约都不同，疑似同名仿冒或另一团队；已是 LIVE 代币，无 mint 窗口 → 不收
- @SYR0xyz（库内旧卡 syro，R1900）：官号 05:01 / 05:11 CST 称从 LayerZero 转向，bonding-curve 发射台已在 Starknet 主网上线 → 旧卡更新，不是新项目
- @MetaforgeDAO：与库内 GobzPunk 合作 2,500 免费像素哥布林，仅 Discord 抽奖、无钟点
- @trade_nyx：本轮再出现 06:11 CST 同一帖 “$NYX has NOT launched yet”，无钟点、无合约
- @JangdokFi：GIWA KW 中仍只有 04:42 CST X Article；@quarkpad：本轮未出现新帖；AnewOneFun / @Pairdfamily / @modelosfinance / @piglets_hq / @ama_protocol：维持前轮判断

## ≤2h 窗口

- Quantum Koala（@Quantum_koala01）：官号时间线（user/tweets）最新仍 12-09 05:03 CST WL LIVE 帖；Public 12-09 07:00 CST，无改期/提前。R2664 已通知 → 不重复。
- The Eyes（@TheEyesBTC）：官号时间线最新仍 12-09 06:14 CST “THE FIRST APE HAS BEEN FOUND.”；06:00 CST 帖写 Public mint 5PM PST / 8PM EST → Public 12-09 09:00 CST（距约 2 小时 26 分，不在 ≤2h），无改期/提前。WL 06:00 已过（R2665 已通知）。
- KitzyClubz：GTD 12-09 22:00 CST，不在 ≤2h。

## silentAccounts

- ran: true（打新轮换：user/search “fair mint” 一次成功，20 用户；mentions 成功，20 帖）
- seen/sentToReview/admitted/skipped: 33/0/0/33（posts_unknown 20，already_in_library 6，profile_unresolved 7）
- 说明：scripts/silent_accounts.py 的 username_of 不读 GetXAPI 的 userName 字段；本轮在送入 filter 前把 userName 映射为 username，20 个 user/search 用户才计入 seen（前几轮未映射，user/search 用户未被计入）。

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 06:33 CST

## notify

false — 无真新收录；≤2h 窗口均已通知过且无改期。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2673）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
