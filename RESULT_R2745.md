# RESULT R2745

- 时间：2026-12-10 08:09 CST
- 重叠检查：开跑前 git pull --ff-only 已最新（HEAD=origin/main=58bb1b1 = R2744 follow-graph 提交，其前 435175e = R2744 主提交），meta.round=2744，无 R2745 提交、无 _r2745_x 目录、无雷达扫描进程、无 follow_graph_scan 进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 297：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（打新）；静号 1（Tape/电路 user-search "TapeOut"））。另：本轮关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 28.507（R2744 收盘）→ 收盘 28.139；spendUsdEst≈0.368（含本轮关注图谱 70 次）。
- ufCursor: 1150 @FletchAgent → 1199 @PepeAgentbnb（50 号），next=1200 @envisetech；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（31 成功 / 19 个 404）；必盯 user/tweets 232（213 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 打新 1；静号 Tape/电路 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 29，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：第三方 @ahmedrazaeth 列表点名 @Nylum_xyz（库内）/ @eternamarkets / @AnthroAnts，@Impatiya 列表点名 @QwaddlePad / @nooddies_hood → 仅第三方点名无官号窗口，watch；@shillpadapp 07:57 CST「Shill is live」带 CA → 已上线不收；@JoinKrater 维持 watch；关注图谱 big @Rstar_Protocol / @klasplive / @linkpadfun → 不收/watch。

## ≤2h 窗口

- 本轮窗口 08:06–10:06 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（Tape/电路，scripts/silent_accounts.py plan --round 2745 → userQuery "TapeOut"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（already_in_library 5 / too_many_posts 14 / not_new 1）

## followGraph

- ran: true（08:01 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2744 07:40 CST 底稿）
- smart 新增 1（@0xMufty 个人号）；big 新增 62（去重 56）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（08:02 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 08:09 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2745，added=[]）
- meta.round 2745；meta.previousRound 2744；meta.newThisRound=[]；meta.round2745Added=[]；meta.ufCursorR2745 写入（next 1200 @envisetech）；meta.silentNext=GIWA；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["挖矿"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2745_x/data_pre_apply_r2745.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1200 @envisetech
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["挖矿"]
- silentNext: GIWA（"GIWA launch"）
- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2746 偶数 → DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2745 打新）→ R2746 挖矿。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2745 Tape/电路）→ R2746 GIWA（scripts/silent_accounts.py plan --round 2746 亦为 GIWA "GIWA launch"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 29，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2744 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions、静号、关注图谱以 setsid 后台并行，写不同文件。 2️⃣ UF 50 号：31 成功 / 19 个 404；必盯 232 号：213 成功 / 19 个 404（只记录未删名单）。 3️⃣ KW/mentions 15 次：men_GIWA 首次 429，退避 5s 后重试成功；其余一次成功；无 lane deferred。 4️⃣ 关注图谱：开跑前确认无其它 follow_graph_scan 进程；本轮 08:01 CST 运行 python3 scripts/follow_graph_scan.py，完成（ok，errors 0，calls 70），对比底稿为 R2744 07:40 CST（备份 _r2745_x/fg_baseline/），本轮结果副本 _r2745_x/fg_0801/。 5️⃣ 静号 GetXAPI user/search 用户对象只有 userName，按前轮方式先补 username/screen_name/public_metrics 再 filter，seen 20。 6️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功（finish=stop）。 7️⃣ x_budget resetAtCST 显示 2026-12-11 08:00 CST（共享 remaining 192 未重置）→ 共享 tight，用付费 GetXAPI。
- pushSha: （见提交后补记）
