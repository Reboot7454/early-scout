# RESULT R2750

- 时间：2026-12-10 09:40 CST
- 重叠检查：开跑前 git pull --ff-only 已最新（HEAD=origin/main=e6eb669 = R2749 RESULT 补记，其前 4e75d37 = R2749 主提交），meta.round=2749，无 R2750 提交、无 _r2750_x 目录、无雷达扫描进程、无 follow_graph_scan 进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 297：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（打新）；静号 1（打新 user-search "fair mint"））。另：本轮关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 26.665（R2749 收盘）→ 收盘 26.297；spendUsdEst≈0.368（含本轮关注图谱 70 次）。
- ufCursor: 1400 @Agentdeskonsol → 1449 @ELYMONS_（50 号），next=1450 @unicornxdotfun；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（37 成功 / 13 个 404）；必盯 user/tweets 232（212 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 打新 1；静号 打新 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=stop（content 524 字符，推理 5687 tokens）直接得到可解析 JSON：admit 0，watch 2，le2h []，followGraphAdmit []，silentAdmit []。
- 复核：DS watch @CompWallsCoin（关注图谱 big，bio 称 CA NOT OUT YET、周赛/PVP → 游戏/币类，无帖无钟点 → watch，不收）、@JoinKrater（维持 watch）；关注图谱 smart 新增 0；big 新增 27（去重 21）多为新注册空号/个人/KOL，@QObserverAi 基础设施、@smarttxnn 个人工具号 → 不收。

## ≤2h 窗口

- 本轮窗口 09:36–11:36 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。第三方日历 only（未官号确认）不算 ≤2h：The Manings 03:00、Weens on Robinhood ≈03:45。

## silentAccounts

- ran: true（打新，scripts/silent_accounts.py plan --round 2750 → userQuery "fair mint"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 8 / not_new 12）

## followGraph

- ran: true（09:31 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2749 09:20 CST 底稿）
- smart 新增 0；big 新增 27（去重 21）→ 不收（@CompWallsCoin watch）；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（09:32 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 09:40 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2750，added=[]）
- meta.round 2750；meta.previousRound 2749；meta.newThisRound=[]；meta.round2750Added=[]；meta.ufCursorR2750 写入（next 1450 @unicornxdotfun）；meta.silentNext=挖矿；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["挖矿"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2750_x/data_pre_apply_r2750.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1450 @unicornxdotfun
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["挖矿"]
- silentNext: 挖矿（"GPU mine"）

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2751 奇数 → Starknet/Tape/电路/GIWA。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2750 打新）→ R2751 挖矿。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2750 打新）→ R2751 挖矿（scripts/silent_accounts.py plan --round 2751 亦为 挖矿 "GPU mine"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=stop（content 524 字符，推理 5687 tokens）直接得到可解析 JSON：admit 0，watch 2，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2749 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions（薄栏 KW → 静号 → 核心栏 KW → mentions 顺序）、关注图谱以 setsid 后台并行，写不同文件。 2️⃣ UF 50 号：37 成功 / 13 个 404；必盯 232 号：212 成功 / 20 个 404（只记录未删名单；必盯 404 名单与 R2749 相同）。UF 分片 1400-1449 内与薄栏必盯重叠 0。 3️⃣ KW/mentions 15 次全部一次成功（无 429/503）；无 lane deferred。 4️⃣ 关注图谱：开跑前确认无其它 follow_graph_scan 进程；本轮 09:31 CST 运行 python3 scripts/follow_graph_scan.py，完成（ok，errors 0，calls 70），对比底稿为 R2749 09:20 CST（备份 _r2750_x/fg_baseline/），本轮结果副本 _r2750_x/fg_0933/。 5️⃣ 静号 GetXAPI user/search "fair mint" 返回 20 个用户，未翻页；规范化后 filter：sentToReview 0，skipped 20。 6️⃣ DS 思考开启本轮直接 finish=stop 且输出可解析 JSON，未需思考关闭重试。 7️⃣ x_budget resetAtCST 显示 2026-12-11 08:00 CST（共享 remaining 192 未重置）→ 共享 tight，用付费 GetXAPI。
- pushSha: （见提交后补记）
