# RESULT R2753

- 时间：2026-12-10 10:45 CST
- 重叠检查：开跑 10:30 CST git fetch 已最新（HEAD=origin/main=a100989 = R2752 RESULT 补记），meta.round=2752，无雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 296（共享 0 + GetXAPI 主扫 295：UF user/tweets 逐号 50、必盯 user/tweets 逐号 230、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）；静号 1（GO盘 user-search "GO launch"））。另：关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 25.563（R2752 收盘）→ 收盘 25.196；spendUsdEst≈0.367（含关注图谱 70 次）。
- ufCursor: 1550 @Elypx402 → 1599 @spindottrading（50 号），next=1600 @Hypepe_official；片内与薄栏必盯重叠：getsarf, ZeroGuysNFT（必盯 230 号）
- laneReads: UF user/tweets 50（36 成功 / 14 个 404）；必盯 user/tweets 230（211 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 GO盘 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=stop（reasoning 4718 tokens，content 1018 字符）得到可解析 JSON：admit 0，watch 10，le2h []，followGraphAdmit []，silentAdmit []。
- 复核：
- 关注图谱 smart 新增 0：本轮无聪明号新增关注
- 关注图谱 big 新增 33（去重 31）：多为新注册空号/个人号/无关号；@WatchingSatoshi（Solana meme，bio 带 $WATCHING，R2752 已不收）、@PumpWorldPW（无 bio）→ 不收
- 静号 user-search "GO launch" 20 用户：sentToReview 0；skipped 20（too_many_posts 19 / not_new 1）：GO Launcher 应用/航天新闻/营销 agency 等无关老号；@golaunchdotdev（Solana 拍照发币发射台，R2731 已 watch）

## watch

- @LibertySwapFi：GO盘 KW 命中，回复中称“This weekend, we will launch an important product. In a few hours, a network will go live.”——未说明新 mint/代币窗口，疑似既有 DeFi → watch
- @PumpWorldPW：关注图谱 big 新增，13 帖、无 bio → 暂观察
- @JoinKrater：Elysium/Montra 篮子代币发射，dev 预告无钟点 → 维持 watch
- @useCraftpad / @Lean4pad：发射台介绍，无 mint/预售窗口 → 维持 watch
- 维持 watch：@0xlukewae / @OrdVibeHQ（第三方称 12-15 23:00 CST WL mint）/ @Ordcraft_World / @QwaddlePad / @nooddies_hood；第三方 NFT 列表点名 @TwinTownRH / @superslimes / @bullishbearsUP / @Mintsukioo / @brokepilled / @Viking_Outlaws → 维持 watch

## ≤2h 窗口

- 本轮窗口 10:30–12:30 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS、Wasteland Skulls。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。第三方日历 only 不算 ≤2h。

## silentAccounts

- ran: true（GO盘，scripts/silent_accounts.py plan --round 2753 → userQuery "GO launch"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 19 / not_new 1）

## followGraph

- ran: true（10:31 CST 本 executor 运行 scripts/follow_graph_scan.py（未加 --help），10:32 CST 完成，ok，errors 0，calls 70；对比底稿 _r2753_x/fg_baseline/ 10:11 CST，R2752）
- smart 新增 0（库外 0）；big 新增 33（去重 31）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（10:31 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 10:43 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2753，added=[]）
- meta.round 2753；meta.previousRound 2752；meta.newThisRound=[]；meta.round2753Added=[]；meta.ufCursorR2753 写入（next 1600 @Hypepe_official）；meta.silentNext=LayerZero；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2753_x/data_pre_apply_r2753.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口、推送成功）；alert 留空

## 下一轮轮换（R2754 偶数）

- ufNext: 1600 @Hypepe_official
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: LayerZero

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2754 偶数 → DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2753 GO盘）→ R2754 Elysium。静号 11 栏循环（R2753 GO盘）→ R2754 LayerZero（scripts/silent_accounts.py plan --round 2754 → LayerZero "LayerZero OFT"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=stop（reasoning 4718 tokens，content 1018 字符）得到可解析 JSON：admit 0，watch 10，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：
 1️⃣ 重叠检查：开跑 10:30 CST git fetch 已最新（HEAD=origin/main=a100989 = R2752 RESULT 补记），meta.round=2752，无雷达扫描进程，follow_graph/.lock 空闲；推送前再 fetch 确认远端无同轮 → 无重叠。
 2️⃣ 关注图谱：本 executor 10:31 CST 运行 python3 scripts/follow_graph_scan.py（未加 --help），10:32 CST 完成（ok，errors 0，calls 70）；结果 follow_graph/last_result.json，副本 _r2753_x/follow_graph_last_result_1031.json；与底稿 _r2753_x/fg_baseline/（10:11 CST，R2752）比对。
 3️⃣ 按 R2734–R2752 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions（顺序：薄栏独立 KW → 静号 → 核心栏 KW → mentions）、关注图谱后台并行，写不同文件。
 4️⃣ UF 50 号：36 成功 / 14 个 404；必盯 230 号：211 成功 / 19 个 404（只记录未删名单）。UF 分片 1550-1599 内与薄栏必盯重叠 2（getsarf, ZeroGuysNFT），在 UF 读，必盯不重复读。个别 user/tweets 超时（ERR None）按退避重试成功。
 5️⃣ KW/mentions 15 次全部一次成功（无 429/503）；无 lane deferred。
 6️⃣ 静号 GetXAPI user/search "GO launch" 返回 20 个用户，未翻页；规范化（补 username/screen_name/public_metrics）后 filter：sentToReview 0，skipped 20。
 7️⃣ DS 思考开启本轮 finish=stop 直接得到可解析 JSON，无需思考关闭重试（dsFallback=false）。
 8️⃣ x_budget resetAtCST 显示 2026-12-11 08:00 CST（共享 remaining 192 未重置）→ 共享 tight，用付费 GetXAPI 按 ample 力度扫全栏。
- pushSha: 725cca3
