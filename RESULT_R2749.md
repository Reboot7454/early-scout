# RESULT R2749

- 时间：2026-12-10 09:28 CST
- 重叠检查：开跑前 git pull --ff-only 已最新（HEAD=origin/main=4b948b1 = R2748 RESULT 补记，其前 fb21d83 = R2748 主提交），meta.round=2748，无 R2749 提交、无 _r2749_x 目录、无雷达扫描进程、无 follow_graph_scan 进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 297：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（Elysium）；静号 1（Starknet user-search "Starknet mint"））。另：本轮关注图谱 70；复核 MineMeerkats / stashlydotfun 2；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 27.035（R2748 收盘）→ 收盘 26.665；spendUsdEst≈0.370（含本轮关注图谱 70 次）。
- ufCursor: 1350 @stockmonapp → 1399 @roboagent_（50 号），next=1400 @Agentdeskonsol；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（42 成功 / 8 个 404）；必盯 user/tweets 232（212 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions Elysium 1；静号 Starknet user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 79，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：关注图谱 smart 新增 @0xkyute（个人开发者）/ @getkompyutah（AI agent Linux 桌面，基础设施）→ 不收；big 新增 @MineMeerkats（binance 关注）/ @stashlydotfun（solana 关注）复核 user/tweets 均 0 帖、bio 空 → 空号 defer；@BrutusGridBrawl 游戏；@BitcoinFrogs 2023 老 Ordinals → 不收。

## ≤2h 窗口

- 本轮窗口 09:21–11:21 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。第三方日历 only（未官号确认）不算 ≤2h：The Manings 03:00、Weens on Robinhood ≈03:45。

## silentAccounts

- ran: true（Starknet，scripts/silent_accounts.py plan --round 2749 → userQuery "Starknet mint"）
- GetXAPI user/search 返回 13 个用户
- seen 13 / sentToReview 1 / admitted 0 / skipped 12（too_many_posts 4 / not_new 7 / protected 1）；sentToReview @Starknet_Inu（1 帖 $Inu meme）→ 不收

## followGraph

- ran: true（09:20 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2748 08:57 CST 底稿）
- smart 新增 2；big 新增 43（去重 42）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（09:21 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 09:28 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2749，added=[]）
- meta.round 2749；meta.previousRound 2748；meta.newThisRound=[]；meta.round2749Added=[]；meta.ufCursorR2749 写入（next 1400 @Agentdeskonsol）；meta.silentNext=打新；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["打新"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2749_x/data_pre_apply_r2749.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1400 @Agentdeskonsol
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["打新"]
- silentNext: 打新

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2750 偶数 → DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2749 Elysium）→ R2750 打新。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2749 Starknet）→ R2750 打新（scripts/silent_accounts.py plan --round 2750 亦为 打新 "fair mint"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 79，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2748 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions（薄栏 KW → 静号 → 核心栏 KW → mentions 顺序）、关注图谱以 setsid 后台并行，写不同文件。 2️⃣ UF 50 号：42 成功 / 8 个 404；必盯 232 号：212 成功 / 20 个 404（只记录未删名单；较 R2748 多 Zer0LaunchPad / DigiGolds 404）。UF 分片 1350-1399 内与薄栏必盯重叠 0。 3️⃣ KW/mentions 15 次：men_GIWA 与 men_Elysium 各遇 1 次 429，5s 退避后重试成功；无 lane deferred。 4️⃣ 关注图谱：开跑前确认无其它 follow_graph_scan 进程；本轮 09:20 CST 运行 python3 scripts/follow_graph_scan.py，完成（ok，errors 0，calls 70），对比底稿为 R2748 08:57 CST（备份 _r2749_x/fg_baseline/），本轮结果副本 _r2749_x/fg_0920/。 5️⃣ 静号 GetXAPI user/search "Starknet mint" 返回 13 个用户，未翻页；规范化后 filter：sentToReview 1（@Starknet_Inu → 不收），skipped 12。 6️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功（finish=stop）。 7️⃣ x_budget resetAtCST 显示 2026-12-11 08:00 CST（共享 remaining 192 未重置）→ 共享 tight，用付费 GetXAPI。 8️⃣ The Eyes 官号 12-10 06:29 CST 前后暂停铸造（第三方转述）→ 非新开窗口。
- pushSha: PENDING
