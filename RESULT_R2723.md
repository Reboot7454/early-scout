# RESULT R2723

- 时间：2026-12-10 00:47 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=6e6838e = R2722 RESULT），meta.round=2722，无 _r2723_x、无 R2723 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b；片内 2 个薄栏必盯重叠号 @FoundryTape/@hanokreserve 只在 UF 读一次，must 230 = 232-2）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）；静号 1（Tape/电路 user-search "TapeOut"））。另：UF user/tweets 逐号补读 50 号（35 成功 + 15 个 404）、must4b user/tweets 补读 13 号（12 成功 + 1 个 404 @tapefinancerwa）、关注图谱 70 次、getxapi me 2 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 35.585 → 收盘 35.414；spendUsdEst≈0.171（含关注图谱 70 次）。
- ufCursor: 50 @PlayMooLand → 99 @vaultplay_（50 号，50-99），next=100 @Banditdotbot
- laneReads: UF 4（+ user/tweets 补读）；必盯 18（+ must4b user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 Tape/电路 user-search 1
- kwDeferred: []

## 新收录

- 无（DeepSeek admit []；followGraphAdmit []；silentAdmit []）。
- 不收/watch：关注图谱 @VoidSwapApp（Elysium 隐私 swap，12-02 新建，无窗口 → watch）、@Foeldao（12-08 新建 Web3 研究集体 → 不收）、@buisb_ai（BNB CAS20 发射台，仅 1 推，无窗口 → watch）、@2048lifeRH（Robinhood Chain 2048 tiles NFT，WL 512 免费但无官号确认时间 → watch）、@Agentvlad_（Robinhood Chain AI 分析工具，基础设施 → 不收）；@tapedotxyz（代币化股票行情数据，基础设施 → 不收）；@OxcallRH（自称即将在 Elysium 发射，23 粉，无细节 → watch）；@townhallfcxyz（Elysium 客户端/节点，基础设施 → 不收）；@sodastack（库内 Soda，round 2495）。

## ≤2h 窗口

- 本轮窗口约 00:44–02:46 CST。
- 无新的官号确认 ≤2h 窗口（DeepSeek le2h []）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST（R2722）。
- 窗口外：Wasteland Skulls Public 03:00 CST、The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST（约 2h15m–3h 后，未进入 ≤2h；本轮未见新官号确认）。

## silentAccounts

- ran: true（Tape/电路，scripts/silent_accounts.py plan --round 2723 → userQuery "TapeOut"）
- GetXAPI user/search 返回 20 个用户；开跑前已做 userName→username、tweets→public_metrics.tweet_count 字段映射
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 14 / already_in_library 5 / not_new 1）

## followGraph

- ran: true（本轮 00:40 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 _r2723_x/fg_backup/）
- 与底稿（R2722 00:19 CST）比对：smart 新增 5；big 新增 95（去重 79；binance 38 / solana 29 / ethereum 21 / robinhoodapp 3 / opensea 2 / ponsdotfamily 1 / robinhoodcrypto 1）
- newSmartFollows: 5（@nft_mint_speed 追踪工具、@sfdata 数据实验室、@VoidSwapApp、@Foeldao、@buisb_ai）；newBigFollowers: 95（去重 79）；admitted: 0（DS followGraphAdmit []；项目样号 @VoidSwapApp / @buisb_ai / @2048lifeRH → watch）

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（00:45 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 00:46 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2723，added=[]）
- meta.round 2723；meta.previousRound 2722；meta.newThisRound=[]；meta.round2723Added=[]；上一轮 newThisRound 本就为空；meta.ufCursorR2723 写入（next 100 @Banditdotbot）；meta.silentNext=GIWA；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]

## notify

- notify: false（无新收录；无新的官号确认 ≤2h 窗口；推送见 pushSha）

## 下一轮轮换

- ufNext: 100 @Banditdotbot
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: GIWA（"GIWA launch"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0 字符，推理 6000 tokens 用尽）→ 思考关闭+json_object 得完整 JSON：admit []，watch 9，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 查询仍被单一作者刷屏（uf0a 20/20 @machinedotfun、uf1a 20/20 @hoojafun、uf0b/uf1b 各 3 个作者）→ user/tweets 逐号补读 UF 50 号：35 成功，15 个 404（@PlayMooLand @ElysiumOutlaws @FoundryTape @deadpacksol @blindfloor @blobsdotmeme @trytoprint @crowdborndotfun @PlayFarmFi @reynarlabs @world_ygg @rektazhy59942 @0xvernull @tandemonl @zkblast9；只记录，未删名单）。上一轮 12 个 404 号亦不在本片，未处理。② must4b（Tape 必盯 13 号）仅 7 条且全部 @AntNestWars、has_more=true → user/tweets 逐号补读 13 号：12 成功，1 个 404（@tapefinancerwa）；补读内容无新信号。③ 复制 _r2722_x 脚本后 build_plan*.py 仍指向 plan_r2721_orig.json（已改为 plan_r2722_orig.json），build_plan.py 的 UF 起点硬编码 ufCursorR2721.next（已改为 ufCursorR2722.next）；known.py 读 _r2722_x/known.json 为有意沿用上一轮已知集。
- pushSha: 93100ff（数据 commit；RESULT 内 pushSha 于随后小提交补写）
