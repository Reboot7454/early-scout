# RESULT R2732

- 时间：2026-12-10 03:40 CST
- 重叠检查：开跑前 git 已最新（HEAD=origin/main=cf026e4 = R2731 RESULT），meta.round=2731，无 _r2732_x、无 R2732 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（台子/Meme）；静号 1（LayerZero user-search "LayerZero OFT"））。另：UF user/tweets 逐号补读 50 号（42 成功 + 8 个 404）、必盯 18 段 user/tweets 补读 232 号（213 成功 + 19 个 404）、关注图谱 70、候选复核 3、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 33.640 → 收盘 33.245；spendUsdEst≈0.395（含关注图谱 70 次与补读 282 号、复核 3）。
- ufCursor: 500 @Asciidogs → 549 @trycortano（50 号，500-549），next=550 @hook404rh；片内与薄栏必盯重叠：无
- laneReads: UF 4（+ user/tweets 逐号补读 50 号）；必盯 18（+ 18 段 user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 台子/Meme 1；静号 LayerZero user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 9：@nuloraio（库内 nulora）、@GobzPunk（库内 gobzpunk）、@vibevibefun（库内 vibevibe-fun）、@hookitfun（库内 hookit）、@giwapunk（库内 giwapunk）、@sodastack（库内 sodastack）、@lindylaunchpad（复核：Lindyswap AMM 已上线 → 不收）、@Lean4pad（前轮已 watch，复核无钟点 → 维持 watch）、@bagszin（LeanPad 介绍的个人号 → 不收）。
- 未知作者帖多为 TapeOut/$BEM 社区刷屏、BTC Frogs 等老合集刷屏、喊单 bot、第三方 alpha call → 不收。

## ≤2h 窗口

- 本轮窗口约 03:20–05:20 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，本轮未读到官号确认 → 不通知。
- 库内 @qubytfun「qubyt.fun/perps opens in the next few hours」：perp 前端，无钟点 → 不计。
- Hood Pixel Army mint 12-10 22:00 CST 在 ≤2h 外。

## silentAccounts

- ran: true（LayerZero，scripts/silent_accounts.py plan --round 2732 → userQuery "LayerZero OFT"）
- GetXAPI user/search 返回 11 个用户；规范化 handle/bio/posts 字段后过滤
- seen 11 / sentToReview 0 / admitted 0 / skipped 11（too_many_posts 6、not_new 5）

## followGraph

- ran: true（03:24 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2732_x/fg_backup/ = R2731 03:05 CST 状态）
- 与底稿（R2731 03:05 CST）比对：smart 新增 0；big 新增 54（去重 47），多为当日新注册空号/个人号/成人号；项目样 @SOLFX_x_Noxfund / @reefrwallet / @tachyonagentxyz / @zeevcoin / @GOATA_COIN → 不收
- newSmartFollows: 0；newBigFollowers: 54（去重 47）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（03:27 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 03:38 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2732，added=[]）
- meta.round 2732；meta.previousRound 2731；上一轮 newThisRound 已为空（无卡片标记需清）；meta.newThisRound=[]；meta.round2732Added=[]；meta.ufCursorR2732 写入（next 550 @hook404rh）；meta.silentNext=Elysium；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 550 @hook404rh
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: Elysium

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object：admit 0，watch 9，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 仍被少数作者刷屏（uf0a 3/13、uf0b 1/13、uf1a 3/12、uf1b 2/12）→ user/tweets 逐号补读 50 号：42 成功，8 个 404（只记录，未删名单）。② 必盯 from: 18 段覆盖普遍差（0–7/13）→ 全部 18 段 user/tweets 补读 232 号：213 成功，19 个 404（只记录，未删名单）。③ GetXAPI advanced_search 6 次失败（5 次 429 + 1 次超时），退避后成功；无 lane deferred。④ known.py：本轮 cards 集合比上轮 known 少 24，取并集。⑤ data.json 首次写入误用 indent=2 整体重排，已从备份恢复并按原紧凑格式重写（最终 diff 仅 1 行）。
- pushSha: 59f3565（数据 commit；RESULT 内 pushSha 于随后小提交补写）
