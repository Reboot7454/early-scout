# RESULT R2743

- 时间：2026-12-10 07:33 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=58e1e13 = R2742 RESULT），meta.round=2742，无 R2743 提交、无雷达扫描进程、无 follow_graph_scan 进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 18 / minSpend 14 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 296（共享 0 + GetXAPI 主扫 295：UF user/tweets 逐号 50、必盯 user/tweets 逐号 230、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）；静号 1（LayerZero user-search "LayerZero OFT"））。另：本轮关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 18 / minSpend 14；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 29.395（R2742 收盘）→ 收盘 29.029；spendUsdEst≈0.366（含本轮关注图谱 70 次）。
- ufCursor: 1050 @Jellysiumpad → 1099 @StashPad_（50 号），next=1100 @usealchemist；片内与薄栏必盯重叠：@Joayofundev / @crest_btc（在 UF 分片读，已从必盯去掉，必盯 230 号）
- laneReads: UF user/tweets 50（33 成功 / 16 个 404 / 1 个 403）；必盯 user/tweets 230（211 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 LayerZero user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 13，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：关注图谱 smart @JoshCrumb（Abaxx CEO 个人号）→ 不收；big @chippiesNFTs / @qproofonline / @CatOnJupiterSOL 无 mint 窗口 → watch/不收；静号 LayerZero OFT 11 用户全 skipped；第三方早期项目列表点名号无官号钟点 → 维持 watch。

## ≤2h 窗口

- 本轮窗口 07:24–09:24 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（LayerZero，scripts/silent_accounts.py plan --round 2743 → userQuery "LayerZero OFT"）
- GetXAPI user/search 返回 11 个用户
- seen 11 / sentToReview 0 / admitted 0 / skipped 11（too_many_posts 6 / not_new 5）

## followGraph

- ran: true（07:25 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2742 07:09 CST 底稿）
- smart 新增 1（@JoshCrumb → 不收）；big 新增 42（去重 36）→ 不收（@chippiesNFTs 等 watch）；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（07:26 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 07:33 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2743，added=[]）
- meta.round 2743；meta.previousRound 2742；meta.newThisRound=[]；meta.round2743Added=[]；meta.ufCursorR2743 写入（next 1100 @usealchemist）；meta.silentNext=Elysium；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2743_x/data_pre_apply_r2743.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1100 @usealchemist
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: Elysium（"Elysium mint"）
- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2744 偶数 → DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2743 GO盘）→ R2744 Elysium。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2743 LayerZero）→ R2744 Elysium（scripts/silent_accounts.py plan --round 2744 亦为 Elysium "Elysium mint"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 13，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2742 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker，07:29 CST 230/230 完成）、KW/mentions、静号、关注图谱并行但写不同文件。 2️⃣ UF 50 号：33 成功 / 16 个 404 / 1 个 403（@PalaMarketxyz）；必盯 230 号：211 成功 / 19 个 404（只记录未删名单）。 3️⃣ 关注图谱：开跑前确认无其它 follow_graph_scan 进程；本轮 07:25 CST 运行 python3 scripts/follow_graph_scan.py，07:26 CST 完成（ok，errors 0，calls 70），对比底稿为 R2742 07:09 CST（备份 _r2743_x/fg_baseline/），本轮结果副本 _r2743_x/fg_0725/。 4️⃣ 静号 GetXAPI user/search 用户对象只有 userName，按 R2742 方式先补 username/screen_name/public_metrics 再 filter，seen 11。 5️⃣ KW/mentions 15 次中 kwthin_BTC 首次 429 → 退避 5s 后成功；无 lane deferred。 6️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功。
- pushSha: （见下方提交后补记）
