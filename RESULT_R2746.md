# RESULT R2746

- 时间：2026-12-10 08:28 CST
- 重叠检查：开跑前 git pull --ff-only 已最新（HEAD=origin/main=d089ca8 = R2745 RESULT 补记，其前 dcd0294 = R2745 主提交），meta.round=2745，无 R2746 提交、无 _r2746_x 目录、无雷达扫描进程、无 follow_graph_scan 进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 297（共享 0 + GetXAPI 主扫 296：UF user/tweets 逐号 50、必盯 user/tweets 逐号 231、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（挖矿）；静号 1（GIWA user-search "GIWA launch"））。另：本轮关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 28.139（R2745 收盘）→ 收盘 27.772；spendUsdEst≈0.367（含本轮关注图谱 70 次）。
- ufCursor: 1200 @envisetech → 1249 @artezydotfun（50 号），next=1250 @pixelmonsv2tr；片内与薄栏必盯重叠：@globemkts（只读一次；必盯 231 号）
- laneReads: UF user/tweets 50（38 成功 / 12 个 404）；必盯 user/tweets 231（212 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 挖矿 1；静号 GIWA user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 19，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：@PLYX_sol 官号称网站即将上线、$PLYX 将在 Pumpfun 发射，无钟点 → watch；@JoinKrater 维持 watch；关注图谱 big 新增 47（去重 42）多为新注册空号/个人/KOL → 不收。

## ≤2h 窗口

- 本轮窗口 08:24–10:24 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（GIWA，scripts/silent_accounts.py plan --round 2746 → userQuery "GIWA launch"）
- GetXAPI user/search 返回 1 个用户
- seen 1 / sentToReview 0 / admitted 0 / skipped 1（already_in_library 1）

## followGraph

- ran: true（08:19 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2745 08:02 CST 底稿）
- smart 新增 0；big 新增 47（去重 42）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（08:19 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 08:27 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2746，added=[]）
- meta.round 2746；meta.previousRound 2745；meta.newThisRound=[]；meta.round2746Added=[]；meta.ufCursorR2746 写入（next 1250 @pixelmonsv2tr）；meta.silentNext=DogeEVM；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["台子/Meme"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2746_x/data_pre_apply_r2746.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1250 @pixelmonsv2tr
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["台子/Meme"]
- silentNext: DogeEVM（"DogeEVM"）

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2747 奇数 → Starknet/Tape/电路/GIWA。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2746 挖矿）→ R2747 台子/Meme。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2746 GIWA）→ R2747 DogeEVM（scripts/silent_accounts.py plan --round 2747 亦为 DogeEVM "DogeEVM"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 19，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2745 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions、静号、关注图谱以 setsid 后台并行，写不同文件。 2️⃣ UF 50 号：38 成功 / 12 个 404；必盯 231 号：212 成功 / 19 个 404（只记录未删名单）。UF 分片 1200-1249 内与薄栏必盯重叠 @globemkts 只读一次（计入 UF）。 3️⃣ KW/mentions 15 次：kwthin_Tape/电路、kwcore_Elysium 各首次 429，退避 5s 后重试成功；其余一次成功；无 lane deferred。 4️⃣ 关注图谱：开跑前确认无其它 follow_graph_scan 进程；本轮 08:19 CST 运行 python3 scripts/follow_graph_scan.py，完成（ok，errors 0，calls 70），对比底稿为 R2745 08:02 CST（备份 _r2746_x/fg_baseline/），本轮结果副本 _r2746_x/fg_0819/；快照 diff 与 last_result 一致（big 47）。 5️⃣ 静号 GetXAPI user/search "GIWA launch" 仅返回 1 个用户（@VordaLaunch，库内），未翻页；规范化后 filter：skipped 1（already_in_library）。 6️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功（finish=stop）。 7️⃣ x_budget resetAtCST 显示 2026-12-11 08:00 CST（共享 remaining 192 未重置）→ 共享 tight，用付费 GetXAPI。
- pushSha: （见提交后补记）
