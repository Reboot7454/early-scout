# RESULT R2744

- 时间：2026-12-10 07:50 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=a51c840 = R2743 RESULT），meta.round=2743，无 R2744 提交、无 _r2744_x 目录、无雷达扫描进程、无 follow_graph_scan 进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 18 / minSpend 14 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 295（共享 0 + GetXAPI 主扫 294：UF user/tweets 逐号 50、必盯 user/tweets 逐号 229、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）；静号 1（Elysium user-search "Elysium mint"））。另：本轮关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 18 / minSpend 14；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 29.029（R2743 收盘）→ 收盘 28.507；spendUsdEst≈0.522（含本轮关注图谱 70 次）。
- ufCursor: 1100 @usealchemist → 1149 @XypherOnRH（50 号），next=1150 @FletchAgent；片内与薄栏必盯重叠：@ElysTape / @_Set_It_ / @coverstarlink（在 UF 分片读，已从必盯去掉，必盯 229 号）
- laneReads: UF user/tweets 50（38 成功 / 12 个 404）；必盯 user/tweets 229（211 成功 / 18 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 Elysium user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 4，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：@JoinKrater（Elysium/Montra 篮子代币发射，dev 预告无钟点）→ watch；关注图谱 big @shillpadapp（LayerZero Core 发射台，bio 带 CA）→ watch；@GreenLifeGame（游戏类代币）→ 不收/watch；静号 Elysium 20 用户全 skipped；第三方早期项目列表点名号无官号钟点 → 维持 watch。

## ≤2h 窗口

- 本轮窗口 07:48–09:48 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（Elysium，scripts/silent_accounts.py plan --round 2744 → userQuery "Elysium mint"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（already_in_library 1 / too_many_posts 13 / not_new 5 / protected 1）

## followGraph

- ran: true（07:40 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2743 07:25 CST 底稿）
- smart 新增 0；big 新增 39（去重 37）→ 不收（@shillpadapp watch）；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（07:45 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 07:50 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2744，added=[]）
- meta.round 2744；meta.previousRound 2743；meta.newThisRound=[]；meta.round2744Added=[]；meta.ufCursorR2744 写入（next 1150 @FletchAgent）；meta.silentNext=Tape/电路；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["打新"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2744_x/data_pre_apply_r2744.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1150 @FletchAgent
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["打新"]
- silentNext: Tape/电路（"TapeOut"）
- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2745 奇数 → Starknet/Tape/电路/GIWA。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2744 Elysium）→ R2745 打新。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2744 Elysium）→ R2745 Tape/电路（scripts/silent_accounts.py plan --round 2745 亦为 Tape/电路 "TapeOut"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 4，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2743 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions、静号、关注图谱并行但写不同文件。 2️⃣ box 于约 07:42 CST 重启（up 3 min），正在跑的 UF/必盯 worker 被杀；07:45 CST 用 setsid 断点续跑（脚本跳过已读号，未重复计读取），约 07:48 CST 全部完成（UF 50/50、必盯 229/229）。 3️⃣ UF 50 号：38 成功 / 12 个 404；必盯 229 号：211 成功 / 18 个 404（只记录未删名单）。 4️⃣ 关注图谱：开跑前确认无其它 follow_graph_scan 进程；本轮 07:40 CST 运行 python3 scripts/follow_graph_scan.py，完成（ok，errors 0，calls 70），对比底稿为 R2743 07:25 CST（备份 _r2744_x/fg_baseline/），本轮结果副本 _r2744_x/fg_0740/。 5️⃣ 静号 GetXAPI user/search 用户对象只有 userName，按 R2742/R2743 方式先补 username/screen_name/public_metrics 再 filter，seen 20。 6️⃣ KW/mentions 15 次全部一次成功，无 429；无 lane deferred。 7️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功。
- pushSha: （见下方提交后补记）
