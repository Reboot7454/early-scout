# RESULT R2747

- 时间：2026-12-10 08:46 CST
- 重叠检查：开跑前 git pull --ff-only 已最新（HEAD=origin/main=a84259d = R2746 RESULT 补记，其前 1febd4c = R2746 主提交），meta.round=2746，无 R2747 提交、无 _r2747_x 目录、无雷达扫描进程、无 follow_graph_scan 进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 297：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（台子/Meme）；静号 1（DogeEVM user-search "DogeEVM"））。另：本轮关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 27.772（R2746 收盘）→ 收盘 27.404；spendUsdEst≈0.368（含本轮关注图谱 70 次）。
- ufCursor: 1250 @pixelmonsv2tr → 1299 @VoltaGent_io（50 号），next=1300 @hamstertowersqk；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（36 成功 / 14 个 404）；必盯 user/tweets 232（213 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 台子/Meme 1；静号 DogeEVM user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 48，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：DS 新列 watch @aegisseal（Elysium 私有 delta-neutral 流动性，beta 已上线 → 基础设施）、@Smoneywork（支付应用 beta）、@Ethchpad（ethscription 工具）、@Reionchain（第三方介绍）、@Hitchpadxyz（前轮 watch）→ 均无 mint 窗口，不收；@PLYX_sol / @JoinKrater 维持 watch；关注图谱 big 新增 44（去重 40）多为新注册空号/个人/KOL → 不收。

## ≤2h 窗口

- 本轮窗口 08:44–10:44 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（DogeEVM，scripts/silent_accounts.py plan --round 2747 → userQuery "DogeEVM"）
- GetXAPI user/search 返回 2 个用户
- seen 2 / sentToReview 0 / admitted 0 / skipped 2（too_many_posts 1 / not_new 1）

## followGraph

- ran: true（08:39 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2746 08:19 CST 底稿）
- smart 新增 0；big 新增 44（去重 40）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（08:39 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 08:46 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2747，added=[]）
- meta.round 2747；meta.previousRound 2746；meta.newThisRound=[]；meta.round2747Added=[]；meta.ufCursorR2747 写入（next 1300 @hamstertowersqk）；meta.silentNext=BTC；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["GO盘"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2747_x/data_pre_apply_r2747.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1300 @hamstertowersqk
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["GO盘"]
- silentNext: BTC（"Ordinals mint"）

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2748 偶数 → DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2747 台子/Meme）→ R2748 GO盘。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2747 DogeEVM）→ R2748 BTC（scripts/silent_accounts.py plan --round 2748 亦为 BTC "Ordinals mint"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 48，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2746 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions、静号、关注图谱以 setsid 后台并行，写不同文件。 2️⃣ UF 50 号：36 成功 / 14 个 404；必盯 232 号：213 成功 / 19 个 404（只记录未删名单）。UF 分片 1250-1299 内与薄栏必盯重叠 0。 3️⃣ KW/mentions 15 次全部一次成功（无 429/503）；无 lane deferred。 4️⃣ 关注图谱：开跑前确认无其它 follow_graph_scan 进程；本轮 08:39 CST 运行 python3 scripts/follow_graph_scan.py，完成（ok，errors 0，calls 70），对比底稿为 R2746 08:19 CST（备份 _r2747_x/fg_baseline/），本轮结果副本 _r2747_x/fg_0839/；快照 diff big +40 去重，last_result newBig 44（含跨源重复）。 5️⃣ 静号 GetXAPI user/search "DogeEVM" 返回 2 个用户（@DogeEvmos / @DogeevMurad），未翻页；规范化（补 username/screen_name/public_metrics）后 filter：skipped 2（too_many_posts 1 / not_new 1）。 6️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功（finish=stop）。 7️⃣ x_budget resetAtCST 显示 2026-12-11 08:00 CST（共享 remaining 192 未重置）→ 共享 tight，用付费 GetXAPI。
- pushSha: （见提交后补记）
