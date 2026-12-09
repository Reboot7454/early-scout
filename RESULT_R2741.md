# RESULT R2741

- 时间：2026-12-10 07:00 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=6e54936 = R2740 RESULT），meta.round=2740，无 R2741 提交、无雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 18 / minSpend 14 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 295（共享 0 + GetXAPI 主扫 294：UF user/tweets 逐号 50、必盯 user/tweets 逐号 229、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（挖矿）；静号 1（台子/Meme user-search "launchpad"））。另：KW/mentions 2 次 429 重试；本轮实际运行关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 18 / minSpend 14；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 30.157 → 收盘 29.759；spendUsdEst≈0.398（含本轮关注图谱 70 次）。
- ufCursor: 950 @bianjiayou → 999 @VantAgent（50 号，950-999），next=1000 @Play_Quan；片内与薄栏必盯重叠：@UnseenOrdo / @DigiGolds / @packswap_xyz（在 UF 分片读，已从必盯去掉，必盯 229 号）
- laneReads: UF user/tweets 50（32 成功 / 18 个 404）；必盯 user/tweets 229（211 成功 / 18 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 挖矿 1；静号 台子/Meme user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 13，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：关注图谱 smart @Spate_ 已带 CA（pump）→ 不收；big @qevenfun（Solana 后量子发射台，1 帖无钟点）/ @TraceOnRh（基础设施）→ watch；静号 launchpad 20 用户全 skipped；第三方早期项目列表（@Impatiya / @Nolan_xyzz / @weingfo）点名号无官号钟点 → 维持 watch。

## ≤2h 窗口

- 本轮窗口 06:49–08:49 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。@lichward_（库内，游戏）06:47 CST「LAST POST BEFORE WE GO LIVE」无钟点，不算 ≤2h。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（台子/Meme，scripts/silent_accounts.py plan --round 2741 → userQuery "launchpad"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 20）

## followGraph

- ran: true（本轮 06:50 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2740 06:28 CST 底稿）
- smart 新增 1（@Spate_ 已带 CA）；big 新增 64（去重 53）→ 不收（@qevenfun / @TraceOnRh watch）；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（06:51 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 07:00 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2741，added=[]）
- meta.round 2741；meta.previousRound 2740；meta.newThisRound=[]；meta.round2741Added=[]；meta.ufCursorR2741 写入（next 1000 @Play_Quan）；meta.silentNext=GO盘；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["台子/Meme"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2741_x/data_pre_apply_r2741.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1000 @Play_Quan
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["台子/Meme"]
- silentNext: GO盘（"GO launch"）
- 依据：薄栏 mentions 两组交替：R2730/2732/2734/2736/2738/2740 = DogeEVM/LayerZero/BTC，R2731/2733/2735/2737/2739/2741 = Starknet/Tape/电路/GIWA → R2742 回到 DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2735→R2741 依次 打新/挖矿/台子/GO盘/Elysium/打新/挖矿）→ R2742 台子/Meme。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2739 打新、R2740 挖矿、R2741 台子/Meme）→ R2742 GO盘（scripts/silent_accounts.py plan --round 2742 亦为 GO盘 "GO launch"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 13，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2740 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯、KW/mentions、静号、关注图谱五路并行但写不同文件。 2️⃣ UF 50 号：32 成功 / 18 个 404；必盯 229 号：211 成功 / 18 个 404（只记录未删名单）。 3️⃣ 必盯串行较慢（约 4 分钟 62/229）→ 另起 3 个并行分段 worker，全部段写不同文件，06:57 CST 229/229 完成。 4️⃣ 关注图谱：本轮实际运行 scripts/follow_graph_scan.py（06:50 CST，ok，errors 0，calls 70），对比底稿为 R2740 06:28 CST 捕获（运行前已备份到 _r2741_x/fg_baseline/）。 5️⃣ 静号 GetXAPI user/search 用户对象只有 userName，按 R2739/R2740 方式先补 username/screen_name/public_metrics 再 filter，seen 20。 6️⃣ KW/mentions 15 次中 kwcore_Elysium、men_Tape/电路 各遇 1 次 429，5s 退避后重试成功；无 lane deferred。 7️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功。
- pushSha: （见下方提交后补记）
