# RESULT R2674

- 时间：2026-12-09 06:56 CST（触发 2026-12-09 06:45 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: 94a4346
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：24 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 mentions 挖矿 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 2 次 user/tweets（@Quantum_koala01、@TheEyesBTC）= 26 次成功读。静号 user/search 挖矿 “GPU mine” 连续 5 次 HTTP 429（退避 5s/15s/30s/60s）→ lane deferred。余额 38.858 → 38.832，差 ≈ $0.026，balance_total 38.832
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 700 @bubbletradin → 750 @XiangHao91647（50 号，700-749，4 条 from: 查询）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]
- kwDeferred: 静号 user/search 挖矿 “GPU mine”（429 x5）

## 新收录

- 无。DS 首筛（思考开启，JSON 可解析）admit=[@quantumlogxyz]；DS 复核 finalAdmit=[] —— @quantumlogxyz 是库内旧卡 quantumlogs（R2443，Qlog）的重复项，R2670 已记录其 LIVE 合约 0xadfe76ce…a1a4。
- 上一轮 newThisRound（R2673 为空）已清除；meta.newThisRound = []。

观察但未收录：
- @quantumlogxyz：库内旧卡 quantumlogs 重复，旧卡更新
- @mezzanine_fi（mezz.finance，收益分层协议）：06:47 CST “Tomorrow at 9AM EST (2PM UTC) our second market goes live!” → 约 12-10 22:00 CST 第二个市场，不是 mint；与库内旧卡 mezzanine（@MezzanineMarket）不同项目
- @Pairdfamily（“明天上线 Elysium”，无钟点/合约）、@corpus_protocol（仅 11 粉第三方）、@mutual_sol（未公布 mint 价）、@usekrisis（TapeOut rug 检测器，无窗口）、@tecnocoin（仅第三方）、AnewOneFun（仅第三方）：维持前轮判断

## ≤2h 窗口

- Quantum Koala（@Quantum_koala01）：官号时间线（user/tweets）最新仍 12-09 05:03 CST WL LIVE 帖；Public 12-09 07:00 CST，无改期/提前。R2664 已通知 → 不重复。
- The Eyes（@TheEyesBTC）：官号时间线最新仍 12-09 06:14 CST “THE FIRST APE HAS BEEN FOUND.”；06:00 CST 帖写 Public mint 5PM PST / 8PM EST → Public 12-09 09:00 CST（06:56 CST 时距约 2 小时 4 分，尚未进入 ≤2h；07:00 CST 起进入），无改期/提前，Public 尚未通知过。
- KitzyClubz：GTD 12-09 22:00 CST，不在 ≤2h。

## silentAccounts

- ran: true（挖矿轮换：user/search “GPU mine” 429 x5 deferred；mentions 成功，20 帖）
- seen/sentToReview/admitted/skipped: 22/0/0/22（profile_unresolved 10，deferred_overflow 11，already_in_library 1）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 06:56 CST

## notify

false — 无真新收录；≤2h 仅 Quantum Koala Public 07:00 CST（已通知，无改期）。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2674）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
