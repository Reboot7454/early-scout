# RESULT R2731

- 时间：2026-12-10 03:17 CST
- 重叠检查：开跑前 git pull --rebase 已最新（HEAD=origin/main=6e19d5f = R2730 RESULT），meta.round=2730，无 _r2731_x、无 R2731 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（挖矿）；静号 1（GO盘 user-search "GO launch"））。另：UF user/tweets 逐号补读 50 号（33 成功 + 17 个 404）、必盯 from: 覆盖差的 11 段 user/tweets 补读 142 号（131 成功 + 11 个 404）、关注图谱 70、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 33.940 → 收盘 33.640；spendUsdEst≈0.300（含关注图谱 70 次与补读 192 号）。
- ufCursor: 450 @Vaelorns → 499 @TapTapArena（50 号，450-499），next=500 @Asciidogs；片内与薄栏必盯重叠 @Writ_Fi
- laneReads: UF 4（+ user/tweets 逐号补读 50 号）；必盯 18（+ 11 段 user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 挖矿 1；静号 GO盘 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 6：@golaunchdotdev（静号，Solana 拍照发币发射台，6 帖/32 粉，无 mint 窗口）、@Aegis_Privacy（关注图谱，Robinhood Chain 后量子隐私协议，bio「CA: Coming Soon」）、@strava_agent（关注图谱，交易 agent 租赁，bio 带 $STRAVA 疑似已发币）、@69420kfun（关注图谱，Solana 发射台，新号）、@Utopialaunch（关注图谱，交易终端，基础设施）、@GIWAUP（库内 giwaup R168，Tilekeepers 称 GIWA 主网 Day 1 mint，无钟点）。
- 未知作者帖多为 TapeOut/$BEM 社区刷屏、Ordinals 二级/老合集、GIWA/Ammora 测试网互动、Elysium 喊单 bot → 不收。

## ≤2h 窗口

- 本轮窗口约 03:15–05:15 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，本轮未读到官号确认 → 不通知。
- 库内 @qubytfun 01:56 CST「qubyt.fun/perps opens in the next few hours」：perp 前端（Starknet testnet），非 mint/开盘窗口且无钟点 → 不计。
- Hood Pixel Army mint 12-10 22:00 CST 在 ≤2h 外。

## silentAccounts

- ran: true（GO盘，scripts/silent_accounts.py plan --round 2731 → userQuery "GO launch"）
- GetXAPI user/search 返回 20 个用户；规范化 handle/bio/posts 字段后过滤
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 19、not_new 1）

## followGraph

- ran: true（03:05 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2731_x/fg_backup/ = R2730 02:44 CST 状态）
- 与底稿（R2730 02:44 CST）比对：smart 新增 14（均库外，多为个人研究者/个人号；项目样 @strava_agent 带 $STRAVA）；big 新增 68（去重 59），多为当日新注册空号/个人号；项目样 @Aegis_Privacy / @69420kfun / @Utopialaunch / @Prezerv_app / @CHOICE_ID_WORK
- newSmartFollows: 14；newBigFollowers: 68（去重 59）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（03:07 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 03:16 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2731，added=[]）
- meta.round 2731；meta.previousRound 2730；上一轮 newThisRound 已为空（无卡片标记需清）；meta.newThisRound=[]；meta.round2731Added=[]；meta.ufCursorR2731 写入（next 500 @Asciidogs）；meta.silentNext=LayerZero；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["台子/Meme"]

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 500 @Asciidogs
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["台子/Meme"]
- silentNext: LayerZero

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object：admit 0，watch 6，le2h []，followGraphAdmit []，silentAdmit []。无 admit 候选，未做候选复核。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 仍被少数作者刷屏（uf0a 3/13、uf0b 2/13、uf1a 2/12、uf1b 1/12）→ user/tweets 逐号补读 50 号：33 成功，17 个 404（@ChyAI_Official @AIDOGagentai @SigilsGuru @IdentideXYZ @mimiai_web3 @snakeidbnb @halfhook @Fruits_by_Amy @cardstockfun @potionrh @beatmissapp @kairoslaunch @sharpsheet_rh @safufundbnb @auralistrade @bellwethers_ai @usekyte；只记录，未删名单）。② 必盯 from: 覆盖差的 11 段（must0a/0b/1a/2a/3a/3b/4b/5a/6a/6b/7b，覆盖 2–4）→ user/tweets 补读 142 号：131 成功，11 个 404（与 R2730 相同 11 个）。③ GetXAPI advanced_search 3 次 429，退避 5s 后成功。④ known.py：本轮从 data.json 抽取的 cards 集合比上轮 known 少 24，按上轮做法取并集。
- pushSha: 1773cda（数据 commit；RESULT 内 pushSha 于随后小提交补写）
