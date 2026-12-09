# RESULT R2728

- 时间：2026-12-10 02:18 CST
- 重叠检查：开跑前 git pull --rebase 已最新（HEAD=origin/main=c99c0f4 = R2727 RESULT），meta.round=2727，无 _r2728_x、无 R2728 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:23 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（GO盘）；静号 1（打新 user-search "fair mint"））。另：UF user/tweets 逐号补读 50 号（38 成功 + 12 个 404）、must4b user/tweets 补读 13 号（12 成功 + 1 个 404 @tapefinancerwa）、must3b user/tweets 补读 13 号（11 成功 + 2 个 404 @dogstarter @DesignFabShop）、候选复核 user/tweets 5（@fido_friends / @argo_vault / @useauriq / @kovasocialxyz / @Singu_net）、关注图谱 70、getxapi me 2。另有一次冗余的 uf0b user/tweets 补读（与 UF 补读重复，读到 4 号后停止）。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 34.721 → 收盘 34.528；spendUsdEst≈0.193（含关注图谱 70 次）。
- ufCursor: 300 @hahastage → 349 @luckycatchgame（50 号，300-349），next=350 @Fox3RH
- laneReads: UF 4（+ user/tweets 补读）；必盯 18（+ must4b / must3b user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions GO盘 1；静号 打新 user-search 1
- kwDeferred: []

## 新收录

- 1 张：**Fido's Friends Club**（id fido_friends，栏位 打新，推特 @fido_friends，focus:false，round=2728）— Base 上 9,999 枚 Purebred Hounds NFT；WL 已满并上传 OpenSea；官号 12-10 02:14 CST 帖公布 Friday, December 11 (GMT+1)：3:59 PM GTD Allowlist 免费（= 12-11 22:59 CST）/ 4:59 PM FCFS 0.004 ETH / 5:59 PM VIP 0.008 ETH / 6:59 PM 蓝筹持有者 FCFS 0.011 ETH / 7:59 PM Public 0.015 ETH；另一帖 02:10 CST 写 December 11 at 3:30 PM GMT+1（= 22:30 CST）→ 两帖时间不一致，卡内均注明。OpenSea 合集与官网 fidosfriendsclub.com HTTP 200。
- DeepSeek 批量首筛 admit 0；watch 7（@fido_friends 被误写「无明确 mint 钟点」→ 复核改判 admit）。候选复核 admit @fido_friends；reject @argo_vault（$ARGO 已在 Montra 上线 + 金库基础设施）、@useauriq（AI agent 策略金库基础设施，官号称 12-10 排定 launch，无钟点）、@kovasocialxyz（链上社交应用）、@Singu_net（已发币，CA 已上网站）、@AmmoraHQ / @GAMA_GIWA（GIWA testnet 基础设施/发射台）；watch @meetmotes（库内）。

## ≤2h 窗口

- 本轮窗口约 02:18–04:18 CST。
- 无新的官号确认 ≤2h 窗口（DS 批量 le2h []；DS 复核 le2hNew []）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，无官号确认 → 不通知。
- Hood Pixel Army mint 12-10 22:00 CST；@eta_cash 19:00 CST；Fido's Friends Club 12-11 22:30/22:59 CST → 均在 ≤2h 外。

## silentAccounts

- ran: true（打新，scripts/silent_accounts.py plan --round 2728 → userQuery "fair mint"）
- GetXAPI user/search 返回 20 个用户；已规范化 handle/bio/posts 字段后过滤
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 8，not_new 12）

## followGraph

- ran: true（本轮 02:10 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 _r2728_x/fg_backup/）
- 与底稿（R2727 01:56 CST）比对：smart 新增 6（库外 4）；big 新增 51（去重 47，全部库外）
- newSmartFollows: 6；newBigFollowers: 51（去重 47）；admitted: 0
- 项目样：@argo_vault（$ARGO 已上线）、@Singu_net（已发币）、@useauriq（基础设施）、@kovasocialxyz（社交应用）→ DS 复核均 reject；@LuminariesHL / @genesysELY 已在库；其余多为个人号/空号/新注册号。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（02:11 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 02:18 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2728，added=['fido_friends']）
- meta.round 2728；meta.previousRound 2727；meta.newThisRound=["fido_friends"]；meta.round2728Added=["fido_friends"]；上一轮 newThisRound 本就为空；meta.ufCursorR2728 写入（next 350 @Fox3RH）；meta.silentNext=挖矿；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["Elysium"]

## notify

- notify: true（新收录 1 张 Fido's Friends Club）

## 下一轮轮换

- ufNext: 350 @Fox3RH
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["Elysium"]
- silentNext: 挖矿（"GPU mine"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0 字符，推理 6000 tokens 用尽）→ 思考关闭+json_object：admit 0，watch 7，le2h []。候选复核：思考开启 finish=length 截断（已见 admit @fido_friends）→ 思考关闭+json_object：admit @fido_friends，reject 6，le2hNew []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 仍被少数作者刷屏（uf0a 覆盖 3/13、uf0b 2/13、uf1a 1/12、uf1b 4/12）→ user/tweets 逐号补读 50 号：38 成功，12 个 404（@hahastage @rinseddotfun @hollytallycheck @divade_xyz @HaloPad_Pro @LiquidityStonk @Agent__arena @playholeshot @FlotyllOnRH @Agentkey_ @use_moche @luckycatchgame；只记录，未删名单）。② must4b from: 仅 3 条、must3b from: 仅覆盖 2/13 → user/tweets 补读：must4b 12 成功 + 1 个 404（@tapefinancerwa）；must3b 11 成功 + 2 个 404（@dogstarter @DesignFabShop）。③ 误启动一次冗余 uf0b user/tweets 补读（UF 补读已覆盖），读到 4 号后停止。④ GetXAPI advanced_search 多次 429，退避重试后全部成功。⑤ known.py：本轮从 data.json 抽取的 cards 集合比上轮 known 少 24，按上轮做法取并集。⑥ @fido_friends 官号两帖 mint 时间不一致。

- pushSha: 3fecca4（数据 commit；RESULT 内 pushSha 于随后小提交补写）
