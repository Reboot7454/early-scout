# RESULT R2734

- 时间：2026-12-10 04:22 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=e3d304c = R2733 RESULT），meta.round=2733，无 R2734 提交、无雷达扫描进程、follow_graph/.lock 无人占用 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）；静号 1（Tape/电路 user-search "TapeOut"））。另：因两个 fetch 进程并发写 getxapi_raw.json 互相覆盖，补跑 UF 4 + 必盯 13 + 六薄栏 KW 6（23 次）；UF user/tweets 逐号补读 50 号（30 成功 + 19 个 404 + 1 个 403 @resafudao，403 直接记录跳过未退避）、必盯 18 段 user/tweets 补读 232 号（213 成功 + 19 个 404）、关注图谱 70、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 32.849 → 收盘 32.435；spendUsdEst≈0.414（含并发覆盖后的补跑 23 次、关注图谱 70 次与逐号补读）。
- ufCursor: 600 @mochi_agent → 649 @MintRoboAi（50 号，600-649），next=650 @DropMinters；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF 4（+ user/tweets 逐号补读 50 号）；必盯 18（+ 18 段 user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 Tape/电路 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 9：@foregonefinance（关注图谱聪明号新增，Solana 预测市场打包 USDC 票据，无窗口）、@ProofOfBallsSol（关注图谱，Solana 代币图表工具）、@RizzmasReborn（关注图谱，Solana meme $MRGA 疑似已发币）、@RetardedRick_（关注图谱，Solana meme $RICK 疑似已发币）、@CanopyKids（关注图谱，Solana NFT 标 MINTING 无钟点）、@uniqopad（Solana Pump.fun 发射台，疑似已上线）、@1024hash（仅路人描述付费 mint+抽奖）、@TRYDdotFUN（Elysium 发射台已上线工具）、@integral_fi（Elysium 多池发射台 $INT，仅第三方介绍）。

## ≤2h 窗口

- 本轮窗口约 04:20–06:20 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，本轮未读到官号确认 → 不通知。
- Hood Pixel Army mint 12-10 22:00 CST 在 ≤2h 外。

## silentAccounts

- ran: true（Tape/电路，scripts/silent_accounts.py plan --round 2734 → userQuery "TapeOut"）
- GetXAPI user/search 返回 20 个用户；规范化 handle/bio/posts 字段后过滤
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 14、already_in_library 5、not_new 1）

## followGraph

- ran: true（04:08 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2734_x/fg_backup/ = R2733 03:45 CST 状态）
- smart 新增 2（@ForwardEditor 视频剪辑个人号 → 不收；@foregonefinance Solana 预测市场票据 → watch）；big 新增 74（去重后合计 70），多为当日新注册空号/个人号/Solana meme 已发币号；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（04:22 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 04:22 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2734，added=[]）
- meta.round 2734；meta.previousRound 2733；上一轮 newThisRound 已为空（无卡片标记需清）；meta.newThisRound=[]；meta.round2734Added=[]；meta.ufCursorR2734 写入（next 650 @DropMinters）；meta.silentNext=GIWA；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["打新"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2734_x/data_pre_apply_r2734.json；git diff 仅 1 行

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 650 @DropMinters
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["打新"]
- silentNext: GIWA

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 9，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① _r2734_x/fetch.py 两个进程（uf/must 与 kw/men）并发运行，getxapi_raw.json 读-改-写互相覆盖，UF 4、必盯 must0a–must6a（13 段）、六薄栏 KW 6 的结果丢失 → 串行补跑 23 次；已给 _r2734_x/fetch.py 的 save 加文件锁（仅本轮辅助脚本）。② UF from: 覆盖 2–4/13、必盯 from: 1–6/13 → 全部 user/tweets 逐号补读（UF 50 号：30 成功 / 19 个 404 / 1 个 403 @resafudao；必盯 232 号：213 成功 / 19 个 404；只记录，未删名单）。③ GetXAPI advanced_search 5 次 429（must4a/5b/6a/7a×2），按 5s/15s 退避后成功；无 lane deferred。④ UF/必盯 user/tweets 已把 403 按 404 直接跳过，无多余退避。⑤ known.py：本轮从 data.json 抽取的 cards 集合比上轮 known 少 24，按上轮做法取并集。
- pushSha: PUSHSHA_PLACEHOLDER
