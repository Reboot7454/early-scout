# RESULT R2730

- 时间：2026-12-10 02:58 CST
- 重叠检查：开跑前 git pull --rebase 已最新（HEAD=origin/main=6ad9e92 = R2729 RESULT），meta.round=2729，无 _r2730_x、无 R2730 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（打新）；静号 1（台子/Meme user-search "launchpad"））。另：UF user/tweets 逐号补读 50 号（27 成功 + 23 个 404）、必盯 from: 覆盖差的 10 段 user/tweets 补读 130 号（119 成功 + 11 个 404）、关注图谱 70、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 34.228 → 收盘 33.940；spendUsdEst≈0.288（含关注图谱 70 次与补读 180 号）。
- ufCursor: 400 @HoodiesRH → 449 @Elyramarkets（50 号，400-449），next=450 @Vaelorns
- laneReads: UF 4（+ user/tweets 逐号补读 50 号）；必盯 18（+ 10 段 user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 打新 1；静号 台子/Meme user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量首筛 admit 0；watch 9：@yorakustudios / @GobzPunk / @FrostyWaddle_RH / @plumbers_wtf / @justheadzhq / @HijabiLadyCL（多为库内，仅第三方/路人提及）、@Proof_Of_Grind（仅路人称 free mint live）、@1024hash（Solana 付费 mint+抽奖）、@RebelAnts。
- 候选复核：@RebelAnts 首次复核判 admit（官号自述 12-20 Robinhood Chain 免费 mint，3,333）→ 补充证据（colony.rebelants.io「Five collections, one colony」，@RebelAnts 2022-08 建号，已有 Battle for the Colony 等合集二级成交与 $REBEL staking）→ 二次复核 reject（2022 老项目的新合集）。@TheHOODKIN（官号「our Mint is coming tomorrow」无钟点）watch；@Proof_Of_Grind watch；@elyspherelabs（库内 elysphereapp R1333）reject。

## ≤2h 窗口

- 本轮窗口约 02:55–04:55 CST。
- 无新的官号确认 ≤2h 窗口（DS 批量与复核均 le2h []）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，本轮未读到官号确认 → 不通知。
- Hood Pixel Army mint 12-10 22:00 CST；Fido's Friends Club 12-11 22:30/22:59 CST；Rebel Ants Sherwood Colony 12-20 → 均在 ≤2h 外。

## silentAccounts

- ran: true（台子/Meme，scripts/silent_accounts.py plan --round 2730 → userQuery "launchpad"）
- GetXAPI user/search 返回 20 个用户；规范化 handle/bio/posts 字段后过滤
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 20）

## followGraph

- ran: true（02:44 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 _r2730_x/fg_backup/ = R2729 02:32 CST 状态）
- 与底稿（R2729 02:32 CST）比对：smart 新增 2（均库外：@0xSketon AI 研究者个人号、@Monkeyhater_123 个人号）；big 新增 45（去重 40）
- newSmartFollows: 2；newBigFollowers: 45（去重 40）；admitted: 0
- 多为个人号/空号/当日新注册号；项目样 @Unwait_Fam（Timecards，0 帖新号）、@qoopfun（Solana fair-launch 终端，基础设施）→ 不收。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（02:48 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 02:57 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2730，added=[]）
- meta.round 2730；meta.previousRound 2729；上一轮 newThisRound 已为空（无卡片标记需清）；meta.newThisRound=[]；meta.round2730Added=[]；meta.ufCursorR2730 写入（next 450 @Vaelorns）；meta.silentNext=GO盘；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["挖矿"]

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口、推送见下）

## 下一轮轮换

- ufNext: 450 @Vaelorns
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["挖矿"]
- silentNext: GO盘（"GO launch"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object：admit 0，watch 9，le2h []，followGraphAdmit []，silentAdmit []。候选复核（RebelAnts/HOODKIN/Proof_Of_Grind/elyspherelabs）：思考开启 finish=length → 思考关闭+json_object：RebelAnts admit，HOODKIN watch，Proof_Of_Grind watch，elyspherelabs reject；RebelAnts 二次复核（思考开启 finish=stop）：reject（2022 老项目新合集）。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 02:44 CST 本执行端误以为 `follow_graph_scan.py --help` 只显示帮助，实际该脚本无帮助参数、直接执行了一次扫描（02:44 CST，calls 70）；跑前已备份 follow_graph/ 至 _r2730_x/fg_backup/，该次结果即作为本轮关注图谱结果（_r2730_x/fg_result_0244.json），未重复再跑。② UF 分片 from: 仍被少数作者刷屏（uf0a 1/13、uf0b 5/13、uf1a 1/12、uf1b 3/12）→ user/tweets 逐号补读 50 号：27 成功，23 个 404（@Agentai_ai @torpornet @bsc_bito @SolzMoney @tikitotemsbnb @seppidev @CachetDotFun @Nonce_CTO @claudesprotocol @wedowtf @manekinecoinft @stonkaxyz @SQKSTR @BabelAgent @TurboKartBNB @wuseagent @pinraildev @agentrybaw @grepfi @torpor_si @SwarmHiveBNB @twinmetahq @astrispace；只记录，未删名单）。③ 必盯 from: 覆盖差的 10 段（must0a/0b/1a/2a/3a/3b/4b/5a/6a/6b，覆盖 1–4/13）→ user/tweets 补读 130 号：119 成功，11 个 404（与 R2729 相同 11 个）。④ GetXAPI advanced_search 3 次 429，退避 5s 后成功。⑤ known.py：本轮从 data.json 抽取的 cards 集合比上轮 known 少 24，按上轮做法取并集。
- pushSha: 21f1479（数据 commit；RESULT 内 pushSha 于随后小提交补写）
