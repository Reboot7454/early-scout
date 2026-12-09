# RESULT R2733

- 时间：2026-12-10 03:58 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=9e16438 = R2732 RESULT），meta.round=2732，无 _r2733_x、无 R2733 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）；静号 1（Elysium user-search "Elysium mint"））。另：UF user/tweets 逐号补读 50 号（35 成功 + 14 个 404 + 1 个 403 @Script_Agent）、必盯 18 段 user/tweets 补读 231 号（212 成功 + 19 个 404）、关注图谱 70、候选复核 review 2、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 33.245 → 收盘 32.849；spendUsdEst≈0.396（含关注图谱 70 次与补读、复核）。
- ufCursor: 550 @hook404rh → 599 @Elysium_Rocks（50 号，550-599），next=600 @mochi_agent；片内与薄栏必盯重叠：@anoncoinit（在 UF 分片读，已从必盯去掉）
- laneReads: UF 4（+ user/tweets 逐号补读 50 号）；必盯 18（+ 18 段 user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 Elysium user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 6：@elysiumant（库内 elysiumant，Elysium 1111 ElyAnt NFT，无钟点）、@ElySouls（静号，Elysium 3333 NFT coming soon，无窗口 → watch）、@perpetualonfun（关注图谱，Solana memecoin 永续，无窗口 → watch）、@Purrvidia（关注图谱，RH AI/GPU 叙事新号 → watch）、@EggHoodFun（关注图谱，RH meme → watch）、@OrdVibeHQ（维持 watch，第三方称 12-15 23:00 CST WL mint）。
- 复核 @TAPELIQUID（TapeOut DEX on X Layer，库内 watch，已上线）→ 不收；@Subrosaprotocol（Elysium 私有 agent，官号「We are live」→ 已上线/基础设施）→ 不收。

## ≤2h 窗口

- 本轮窗口约 03:55–05:55 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，本轮未读到官号确认 → 不通知。
- Hood Pixel Army mint 12-10 22:00 CST 在 ≤2h 外。

## silentAccounts

- ran: true（Elysium，scripts/silent_accounts.py plan --round 2733 → userQuery "Elysium mint"）
- GetXAPI user/search 返回 20 个用户；规范化 handle/bio/posts 字段后过滤
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 13、not_new 5、already_in_library 1、protected 1）

## followGraph

- ran: true（03:45 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2733_x/fg_backup/ = R2732 03:24 CST 状态）
- smart 新增 1（@Jackhaldorsson，营销/GTM 个人号 → 不收）；big 新增 64（去重后合计 59），多为当日新注册空号/个人号；项目样 @Purrvidia / @EggHoodFun / @perpetualonfun → watch，不收；@GOATA_COIN（pump 已发币）、@ToolsBlockchain（安全研究，基础设施）→ 不收
- newSmartFollows: 1；newBigFollowers: 64（去重 59）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（03:52 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 03:57 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2733，added=[]）
- meta.round 2733；meta.previousRound 2732；上一轮 newThisRound 已为空（无卡片标记需清）；meta.newThisRound=[]；meta.round2733Added=[]；meta.ufCursorR2733 写入（next 600 @mochi_agent）；meta.silentNext=Tape/电路；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii）写入，写入前备份 _r2733_x/data_pre_apply_r2733.json；git diff 仅 1 行

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 600 @mochi_agent
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: Tape/电路

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 6，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 被少数作者刷屏，uf0a 返回 0 条（0/13）→ user/tweets 逐号补读 50 号：35 成功，14 个 404，1 个 403（@Script_Agent，重试 5 次 + 手动 1 次均 403；只记录，未删名单）。② 必盯 from: 18 段覆盖普遍差（1–6/13）→ 全部 18 段 user/tweets 补读 231 号：212 成功，19 个 404（只记录，未删名单）。③ GetXAPI advanced_search kwthin_Tape/电路 1 次超时，退避后成功；无 lane deferred。④ known.py：本轮 cards 集合比上轮 known 少 24，按上轮做法取并集。⑤ uf_tweets.py 对 403 未按 404 处理，做了 5 次退避（约 110s），拖慢 UF 补读。
- pushSha: ac5afeb（数据 commit；RESULT 内 pushSha 于随后小提交补写）
