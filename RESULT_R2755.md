# RESULT R2755

- 时间：2026-12-10 11:28 CST
- 重叠检查：开跑 11:16 CST git fetch：HEAD=origin/main=bd93464（R2754 RESULT 补记），meta.round=2754；无 _r2755 目录、无 UF/必盯/KW 雷达进程。follow_graph/ 于 11:15:31–11:16:43 CST 被另一次 python3 scripts/follow_graph_scan.py --help 运行更新（脚本不用 argparse，--help 实际完成扫描，同 R2752 情况），锁已释放、无进程在跑；该次结果已并入本轮关注图谱比对。判定无同轮重叠，开跑 R2755。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 298：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（打新）；静号 1（Elysium user-search "Elysium mint"）。另：关注图谱 70（本轮 11:19 扫描）。）
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 24.76 → 收盘 24.392；spendUsdEst≈0.368（含本轮关注图谱 70 次）。
- ufCursor: 1650 @burybud → 1699 @petaliaworld（50 号），next=1700 @squeez7z；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（38 成功 / 12 个 404）；必盯 user/tweets 232（212 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 打新 1；静号 Elysium user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：先思考开启，finish=stop，得到可解析 JSON（content 529 字符，reasoning 3471 tokens）：admit 0，watch 2，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- 复核：
- 关注图谱 smart 新增 0：无
- 关注图谱 big 新增 38（去重 38）：11:15 扫描 29 + 11:19 本轮扫描 9；多为新注册空号/个人号/KOL/交易或基础设施号（@ChuanOneQ 量化交易、@just_atlas 支付/交易应用、@Ton_BotChain bot、@wade_dappweb 软件工作室、@memexinsider / @KRAghedo / @VictorRich5360 KOL）→ 不收；DS followGraphAdmit []
- 静号 user-search "Elysium mint" 20 用户：sentToReview 0；skipped 20（already_in_library 1 / too_many_posts 13 / not_new 5 / protected 1）：@elysiumant 库内、ElySouls（R2733 watch）、无关老号/个人号

## watch

- @CelesteDroper：个人开发者称 Bulla launchpad 在 GIWA Sepolia 更新；未见项目独立官号自述及 mint/预售窗口 → watch
- @onepumpcc：仅第三方 @0xBugx2 介绍 Canton 活动奖励型发射台，未见官号确认的新开盘/预售窗口 → watch
- @JoinKrater / @useCraftpad / @Lean4pad / @Ordcraft_World / @OrdVibeHQ / @0xlukewae / @QwaddlePad / @Reionchain / @LibertySwapFi：前轮 watch 维持，本轮无官号确认 mint/预售窗口
- @ElySouls：静号 Elysium 命中（3333 NFT coming soon on @Enter_Elysium），静号过滤 too_many_posts；R2733 已 watch，无窗口

## ≤2h 窗口

- 本轮窗口 11:15–13:15 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS、Wasteland Skulls。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。第三方日历 only 不算 ≤2h。

## silentAccounts

- ran: true（Elysium，scripts/silent_accounts.py plan --round 2755 → userQuery "Elysium mint"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（already_in_library 1 / too_many_posts 13 / not_new 5 / protected 1）

## followGraph

- ran: true（11:15 CST 非本轮 --help 扫描（smart 0 / big 29）+ 11:19 CST 本 executor 运行 python3 scripts/follow_graph_scan.py（未加 --help，ok，errors 0，calls 70；smart 0 / big 9）；对比底稿 _r2755_x/fg_baseline/（11:00 CST，R2754 快照））
- smart 新增 0；big 新增 38（去重 38）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（11:19 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 11:27 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2755，added=[]）
- meta.round 2755；meta.previousRound 2754；meta.newThisRound=[]；meta.round2755Added=[]；meta.ufCursorR2755 写入（next 1700 @squeez7z）；meta.silentNext=Tape/电路；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["挖矿"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2755_x/data_pre_apply_r2755.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口、推送成功后确认）；alert 留空

## 下一轮轮换（R2756 偶数）

- ufNext: 1700 @squeez7z
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["挖矿"]
- silentNext: Tape/电路

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2756 偶数 → DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2755 打新）→ R2756 挖矿。静号 11 栏循环（R2755 Elysium）→ R2756 Tape/电路（scripts/silent_accounts.py plan --round 2756 → Tape/电路 "TapeOut"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：先思考开启，finish=stop，得到可解析 JSON（content 529 字符，reasoning 3471 tokens）：admit 0，watch 2，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：
 1️⃣ 重叠检查：开跑 11:16 CST git fetch：HEAD=origin/main=bd93464（R2754 RESULT 补记），meta.round=2754；无 _r2755 目录、无 UF/必盯/KW 雷达进程。follow_graph/ 于 11:15:31–11:16:43 CST 被另一次 python3 scripts/follow_graph_scan.py --help 运行更新（脚本不用 argparse，--help 实际完成扫描，同 R2752 情况），锁已释放、无进程在跑；该次结果已并入本轮关注图谱比对。判定无同轮重叠，开跑 R2755。
 2️⃣ 关注图谱：11:15 CST 非本轮的 --help 扫描已更新 follow_graph/snapshot.json（smart 0 / big 29）；本 executor 11:19 CST 运行 python3 scripts/follow_graph_scan.py（未加 --help），完成 ok，errors 0，calls 70（smart 0 / big 9）。底稿取 _r2755_x/fg_baseline/（= _r2754_x 11:00 快照，R2754 结果），按快照集合差合并两次扫描：smart 新增 0，big 新增 38（去重 38）。
 3️⃣ 按 R2734–R2754 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions（顺序：薄栏独立 KW → 静号 → 核心栏 KW → mentions）、关注图谱后台并行，写不同文件。
 4️⃣ UF 50 号：38 成功 / 12 个 404；必盯 232 号：212 成功 / 20 个 404（只记录未删名单）。UF 分片 1650-1699 内与薄栏必盯重叠 0。个别 user/tweets 超时（ERR None）按退避重试成功。
 5️⃣ KW/mentions 15 次全部一次成功（无 429/503）；无 lane deferred。
 6️⃣ 静号 GetXAPI user/search "Elysium mint" 返回 20 个用户，未翻页；规范化（补 username/screen_name/public_metrics）后 filter：sentToReview 0，skipped 20。
 7️⃣ DS 思考开启本轮 finish=stop，直接得到可解析 JSON；dsFallback=false。
 8️⃣ GetXAPI 开跑 balance_total 24.76（低于 R2754 收盘 24.83，差额 0.07 来自 11:15 非本轮 follow-graph --help 扫描 70 次）。
 9️⃣ x_budget resetAtCST 2026-12-11 08:00 CST（共享 remaining 192）→ 共享 tight，用付费 GetXAPI 按 ample 力度扫全栏；未调用共享 X 连接器，未申请审批。
- pushSha: adf34a7
