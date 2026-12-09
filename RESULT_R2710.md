# RESULT R2710

- 时间：2026-12-09 20:48 CST
- provider: getxapi（共享 X 开跑 x_budget：stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按规则立刻切付费 GetXAPI 按 ample 力度扫全栏。本轮未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 36（共享 0 + GetXAPI 36 成功读：UF 3、必盯 16、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3、其余 mentions 1、静号 2）；另复核 user/tweets 4。UF/必盯批次 429×38、502×1、超时×1，退避后按 from: 拆分成功。关注图谱本轮未重跑（用 20:18 CST 结果）。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 37.173（20:20 CST，20:18 关注图谱之后）→ 收工 37.129；本轮 spendUsdEst≈0.044（含 20:18 关注图谱 70 次则 37.243→37.129 ≈0.114）
- ufCursor: 2496 @PrecedeHQ → 2546 @torpor_sol（50 号，2496-2545，末号 @KongkowHQ；片内 @HeukgiOnGiwa / @dogecatfun / @AskSparkyAI / @TracedXyz 同时在薄栏必盯，只在 UF 读一次；必盯 = 薄栏 Watch 并集 232 − 4 = 228 号）
- laneReads: UF 3（50 号）；必盯 16（9 组分片，其中 7 组因 429 拆成 a/b）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 LayerZero user-search 1 + mentions 1（与薄栏 mentions LayerZero 同 query）
- mentions 轮换：本轮薄栏 mentions DogeEVM / LayerZero / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet","Tape/电路","GIWA"]，mentionsNextRest=["GO盘"]
- 静号轮换：本轮 LayerZero（"LayerZero OFT"，silent_accounts.py plan --round 2710 核对一致）；下一轮 silentNext=Elysium（"Elysium mint"）
- UF 下一轮：2546 @torpor_sol
- kwDeferred: []

## 新收录

- 无。
- 不收/watch：关注图谱 @zpqtoken ZPQ（12-09 19:50 CST 建号，0 粉/1 帖，Zero Chain zpq-20 PoW 后量子签名，「Soon on Zero」，无官网/无钟点 → watch）；@neuralesefun Neuralese（Solana machine-native launchpad，官网 200，API 写 Submission stays closed → watch）；@Rillphase（数据终端 → 不收）；@REDPEELX / @PoolSolanaX（已发币）；@acenft333（404）；聪明号新增关注为个人号/Discord 官号；@MagicNetPets（Ordinals upcoming，无日期 → 继续观察）；@useGIWAdex（pump CA 已发币）。

## ≤2h 窗口

- 本轮窗口 20:20–22:20 CST。新的（未通知过的）≤2h 窗口：无。
- 已通知不重复：HOODKIN 21:30（R2708）；Chainbitz ≈21:49（R2709）；KitzyClubz GTD 22:00（R2709）；DRACHENFLUG 22:00（R2709）；RATS 开盘 22:00（R2702）。
- 窗口外：Hoodwale 23:00、CAPTIVEZ 23:45、Public Facing GTD 00:00、Wasteland Skulls WL 02:00、The Manings 03:00、Weens 04:00 CST（第三方日历）。Smoker Kid 两份日历 14:00/15:00 UTC 冲突且仅第三方 → 不通知。

## silentAccounts

- ran: true（LayerZero，GetXAPI user/search "LayerZero OFT" 返回 11 个用户 + mentions 20 帖）
- seen/sentToReview/admitted/skipped: 11/0/0/11

## followGraph

- ran: true（采用 20:18 CST 已运行那次的结果；本轮未重跑 follow_graph_scan.py）
- newSmartFollows: 4（@cryptokillua99 / @Mirro7777 / @Nakazutra 聪明号 Degen_Hardy；@discord 聪明号 paigubobi）；newBigFollowers: 107（去重 96）；admitted: 0
- DeepSeek 复核：全部 skip/watch。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 20:23 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2710）
- meta.round 2710；meta.newThisRound=[]；meta.round2710Added=[]；meta.ufCursorR2710 写入；meta.silentNext=Elysium；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: false（无真新收录、无新的 ≤2h 窗口）
- alert: （空）

- pushSha: 4fab416
