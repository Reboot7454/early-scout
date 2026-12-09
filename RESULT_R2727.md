# RESULT R2727

- 时间：2026-12-10 02:03 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=e899f5f = R2726 RESULT），meta.round=2726，无 _r2727_x、无 R2727 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b；片内 2 个薄栏必盯重叠号 GIWAForge / GenPad_Ai 只在 UF 读一次，must 230 = 232-2）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（台子/Meme）；静号 1（Starknet user-search "Starknet mint"））。另：UF user/tweets 逐号补读 50 号（38 成功 + 12 个 404）、must4b user/tweets 补读 13 号（12 成功 + 1 个 404 @tapefinancerwa）、候选复核 user/tweets 4（@eta_cash / @stankmarkets / @qpadstarknet / @kaiten_lol）、关注图谱 70、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 34.896 → 收盘 34.721；spendUsdEst≈0.175（含关注图谱 70 次）。
- ufCursor: 250 @GIWAForge → 299 @cellmaxxers（50 号，250-299），next=300 @hahastage
- laneReads: UF 4（+ user/tweets 补读）；必盯 18（+ must4b user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 台子/Meme 1；静号 Starknet user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量首筛 admit 3：@eta_cash（叙事交易应用/篮子代币，交易终端类；官号称 narrative token and meme trading opens Dec 10 12:00 CET = 19:00 CST，≤2h 外）→ 复核 reject；@qpadstarknet（Starknet 发射台，官号 12-08 02:32 CST「$QPAD is officially LIVE! CA: 0x078e…」；R2635–R2679 多轮观察未收）→ 复核 reject；@stankmarkets（Starknet 发射台，官号 12-09 20:36 CST「$STANK is live on Solana CA: Yup7jT…pump」）→ 复核 reject。
- 关注图谱：@kaiten_lol（DS 复核输出 followGraphAdmit，但同时写明「已上 Solana 主网 + 首发 $KAITEN 已发币」；官号 12-10 01:34–01:46 CST 宣布主网上线）→ 按「已发币上线不收」不收；@tradiondotfun（已带 CA）、@pawdit（$PAWD）、@unwindfi（perps 基础设施）→ 不收；其余多为个人号/空号/新注册号。

## ≤2h 窗口

- 本轮窗口约 02:03–04:03 CST。
- 无新的官号确认 ≤2h 窗口（DS 批量 le2h []；DS 复核 le2hNew 列了 @kaiten_lol 01:46 CST 主网上线，属已发生的上线事件且在窗口前，非新的未来窗口）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，无官号确认 → 不通知。
- Hood Pixel Army mint 12-10 22:00 CST（R2725 新卡）：≤2h 外。
- @eta_cash 官号：Narrative token and meme trading opens Dec 10 12:00 CET = 19:00 CST → ≤2h 外。

## silentAccounts

- ran: true（Starknet，scripts/silent_accounts.py plan --round 2727 → userQuery "Starknet mint"）
- GetXAPI user/search 返回 13 个用户（多为社区号/无关个人号，如 @StarknetIN @Starknet_IND）
- seen 13 / sentToReview 0 / admitted 0 / skipped 13（posts_unknown 12，protected 1）

## followGraph

- ran: true（本轮 01:56 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前 01:54 备份 _r2727_x/fg_backup/）
- 与底稿（R2726 01:38 CST）比对：smart 新增 11；big 新增 70（去重 62）
- newSmartFollows: 11；newBigFollowers: 70（去重 62）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（01:57 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 02:03 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2727，added=[]）
- meta.round 2727；meta.previousRound 2726；meta.newThisRound=[]；meta.round2727Added=[]；上一轮 newThisRound 本就为空；meta.ufCursorR2727 写入（next 300 @hahastage）；meta.silentNext=打新；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 300 @hahastage
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["GO盘"]
- silentNext: 打新（"fair mint"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0 字符，推理 6000 tokens 用尽）→ 思考关闭+json_object 得完整 JSON：admit 3（@eta_cash / @qpadstarknet / @stankmarkets），watch 7，le2h []。候选复核：思考开启 finish=length → 思考关闭+json_object：三项均 reject；followGraphAdmit 列 @kaiten_lol 但理由自相矛盾（已发币上线）→ 按规则不收。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 被少数作者刷屏（uf0a 18/20 @rhiablo、uf0b 17/20 @m0z13universe、uf1a 17/20 @memepithq、uf1b 12/13 @ownerlessfun）→ user/tweets 逐号补读 50 号：38 成功，12 个 404（@GlitchOnHood @rh_ofsherwood @wildlife_uni @playpaperwheels @layertrade @envarai_ @scripdrop @huntfieldrh @ciowworld @gra8dtv @useprobly @cellmaxxers；只记录，未删名单）。② must4b from: 仅 1 条 → user/tweets 补读 13 号：12 成功，1 个 404（@tapefinancerwa）。③ 首次后台启动 _r2727_x/fetch.py 时工作目录在 _r2727_x，sys.path 找不到 scripts → 改为绝对路径后重跑，无额外消耗。④ silent filter 首次用原始 payload seen=0（脚本 username_of 不认 userName）→ 补 handle/bio 字段后 seen=13。⑤ known.py：本轮从 data.json 抽取的 cards 集合比上轮 known 少 24，按上轮做法取并集。
- pushSha: 9db4b6e（数据 commit；RESULT 内 pushSha 于随后小提交补写）
