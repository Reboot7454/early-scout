# RESULT R2729

- 时间：2026-12-10 02:40 CST
- 重叠检查：开跑前 git pull --rebase 已最新（HEAD=origin/main=b6ee961 = R2728 RESULT），meta.round=2728，无 _r2729_x、无 R2729 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b；片内 1 个薄栏必盯重叠号 gazuaxyz 只在 UF 读一次，must 231 = 232-1）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（Elysium）；静号 1（挖矿 user-search "GPU mine"））。另：UF user/tweets 逐号补读 50 号（34 成功 + 16 个 404）、必盯 from: 覆盖差的 11 段 user/tweets 补读 142 号（131 成功 + 11 个 404）、关注图谱 70、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 34.528 → 收盘 34.228；spendUsdEst≈0.300（含关注图谱 70 次与必盯补读 142 号）。
- ufCursor: 350 @Fox3RH → 399 @charmasks（50 号，350-399），next=400 @HoodiesRH
- laneReads: UF 4（+ user/tweets 逐号补读 50 号）；必盯 18（+ 11 段 user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions Elysium 1；静号 挖矿 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量首筛 admit 0；watch 6：@MineGPU（静号，Robinhood Chain 浏览器 GPU 挖矿，bio 带 CA，库内）、@Mine_GPU / @gpuminefun / @GPUminesol（静号，bio 带 pump CA，已发币）、@qradar_sol（关注图谱，Solana 后量子扫描工具，基础设施）、@kasorapp（关注图谱，Solana devnet 卡牌借贷/perp，基础设施）。
- 人工对照：@TRYDdotFUN（R2716 已判老 Solana 发射台跨链扩展 → watch）、@usenesta / @NoncoDucks（无官号确认的新 mint 窗口）→ 均不收。

## ≤2h 窗口

- 本轮窗口约 02:30–04:30 CST。
- 无新的官号确认 ≤2h 窗口（DS 批量 le2h []）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，本轮未读到官号确认 → 不通知。
- Hood Pixel Army mint 12-10 22:00 CST；Fido's Friends Club 12-11 22:30/22:59 CST → 均在 ≤2h 外。

## silentAccounts

- ran: true（挖矿，scripts/silent_accounts.py plan --round 2729 → userQuery "GPU mine"）
- GetXAPI user/search 返回 20 个用户；已规范化 handle/bio/posts 字段后过滤
- seen 20 / sentToReview 1（@Mine_GPU）/ admitted 0 / skipped 19（too_many_posts 10，not_new 7，no_product_signal 1，already_in_library 1）

## followGraph

- ran: true（本轮 02:32 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 _r2729_x/fg_backup/）
- 与底稿（R2728 02:10/02:11 CST）比对：smart 新增 2（均库外：@TheIshanGoswami 个人/AI 公司创始人、@HazeRun）；big 新增 76（去重 66）
- newSmartFollows: 2；newBigFollowers: 76（去重 66）；admitted: 0
- 多为个人号/空号/新注册垃圾粉；项目样 @qradar_sol（基础设施）、@kasorapp（devnet 借贷）、@iremdig（$IREM 已带 CA）、@YapperCash → DS 均不收。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（02:35 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 02:39 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2729，added=[]）
- meta.round 2729；meta.previousRound 2728；上一轮 newThisRound 清空（卡片 fido_friends newThisRound true→false）；meta.newThisRound=[]；meta.round2729Added=[]；meta.ufCursorR2729 写入（next 400 @HoodiesRH）；meta.silentNext=台子/Meme；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["打新"]

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口、推送见下）

## 下一轮轮换

- ufNext: 400 @HoodiesRH
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["打新"]
- silentNext: 台子/Meme（"launchpad"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0 字符，推理 6000 tokens 用尽）→ 思考关闭+json_object：admit 0，watch 6，le2h []，followGraphAdmit []，silentAdmit []。无候选需复核，未跑复核。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 仍被少数作者刷屏（uf0a 1/13、uf0b 2/13、uf1a 2/12、uf1b 2/12）→ user/tweets 逐号补读 50 号：34 成功，16 个 404（@LongBaoLNB @ElyStocks_fun @DavidJohnsvcen @firstpadfun @Obelisdotfun @tickupfun @darkllartech @Headroom_X @bnAgent_ @eleosfun @AgentID_AI @PrinterAi_BNB @telefees_pump @AgenticHive @pitpadfun @PaluAi；只记录，未删名单）。② 必盯 from: 覆盖差的 11 段（must0a/0b/1a/2a/3a/3b/4b/5a/6a/6b/7b，覆盖 1–4/13）→ user/tweets 补读 142 号：131 成功，11 个 404（@_Set_It_ @PlunderPort @ZeroGuysNFT @PandalZero @00000dotfun @LayerRun @DigiGolds @dogstarter @DesignFabShop @tapefinancerwa @GIWALAUNCHPAD）。③ GetXAPI advanced_search 2 次 429，退避 5s 后成功。④ known.py：本轮从 data.json 抽取的 cards 集合比上轮 known 少 24，按上轮做法取并集。
- pushSha: 72b40d1（数据 commit；RESULT 内 pushSha 于随后小提交补写）
