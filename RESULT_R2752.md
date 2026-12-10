# RESULT R2752

- 时间：2026-12-10 10:18 CST
- 重叠检查：开跑前 git pull --ff-only 已最新（HEAD=origin/main=a8dd780 = R2751 RESULT 补记），meta.round=2751，无 R2752 提交、无其它雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 294（共享 0 + GetXAPI 主扫 293：UF user/tweets 逐号 50、必盯 user/tweets 逐号 228、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（台子/Meme）；静号 1（台子/Meme user-search "launchpad"））。另：关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 25.927（R2751 收盘）→ 收盘 25.563；spendUsdEst≈0.364（含关注图谱 70 次）。
- ufCursor: 1500 @liquidlootgg → 1549 @WickFarmapp（50 号），next=1550 @Elypx402；片内与薄栏必盯重叠：oryvnlaunch, TapSeal, giwapad_xyz, soomdotfun（必盯 228 号）
- laneReads: UF user/tweets 50（38 成功 / 12 个 404）；必盯 user/tweets 228（208 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 台子/Meme 1；静号 台子/Meme user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（reasoning 6000 tokens 用尽，content 0 字符，无 JSON）→ 立刻改「思考关闭 + json_object」重试一次，finish=stop（content 2581 字符）得到可解析 JSON：admit 0，watch 27，le2h []，followGraphAdmit []，silentAdmit []。
- 复核：
- 关注图谱 smart 新增 3：@LamportRobotics（库内）；@R4nsack（Building @Lamportrobotics 的个人创始人号）；@vardek_xyz（量化研究/做市个人号）→ 不收
- 关注图谱 big 新增 55（去重 46）：多为新注册空号/个人/KOL 号；@hankobankxyz（RH AI agent 银行账户，基础设施）、@DripTreasurySOL / @SocialCurved（金库/代币迁移工具，基础设施）、@WatchingSatoshi / @STIANCOIN（Solana meme，疑似已发币）→ 不收
- 静号 user-search "launchpad" 20 用户：sentToReview 0；skipped 20（too_many_posts 20）：老发射台/无关号

## watch

- @northdotfun：打新栏 KW 命中一条仅含文章链接的帖（12-10 09:45 CST），库外；无官号 mint 窗口 → watch
- @OGPixelcoin：$PIXEL 生态发射台 Pixel Eco 已 live → 已上线，不收
- @Reionchain：Launchpad V3 介绍，前轮已 watch → 维持 watch
- @JoinKrater：Elysium/Montra 篮子代币发射，dev 预告无钟点 → 维持 watch
- 维持 watch：@0xlukewae / @OrdVibeHQ / @Ordcraft_World / @bell247_trade / @QwaddlePad / @nooddies_hood；第三方 NFT 列表点名 @TwinTownRH / @superslimes / @bullishbearsUP / @Mintsukioo / @brokepilled / @Viking_Outlaws / @CITIZENS_RH / @Piglets_hq / @AnthroAnts → 维持 watch

## ≤2h 窗口

- 本轮窗口 10:10–12:10 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS、Wasteland Skulls。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。第三方日历 only 不算 ≤2h。

## silentAccounts

- ran: true（台子/Meme，scripts/silent_accounts.py plan --round 2752 → userQuery "launchpad"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 20）

## followGraph

- ran: true（10:10 CST 本 executor 运行 scripts/follow_graph_scan.py --help，脚本不用 argparse，实际完成扫描，ok，errors 0，calls 70；未再启动第二个；对比底稿 _r2752_x/fg_baseline/ 09:47 CST）
- smart 新增 3（库外 2）；big 新增 55（去重 46）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（10:12 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 10:17 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2752，added=[]）
- meta.round 2752；meta.previousRound 2751；meta.newThisRound=[]；meta.round2752Added=[]；meta.ufCursorR2752 写入（next 1550 @Elypx402）；meta.silentNext=GO盘；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2752_x/data_pre_apply_r2752.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口、推送成功）；alert 留空

## 下一轮轮换（R2753 奇数）

- ufNext: 1550 @Elypx402
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: GO盘

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2753 奇数 → Starknet/Tape/电路/GIWA。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2752 台子/Meme）→ R2753 GO盘。静号 11 栏循环（R2752 台子/Meme）→ R2753 GO盘（scripts/silent_accounts.py plan --round 2753 → GO盘 "GO launch"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（reasoning 6000 tokens 用尽，content 0 字符，无 JSON）→ 立刻改「思考关闭 + json_object」重试一次，finish=stop（content 2581 字符）得到可解析 JSON：admit 0，watch 27，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：
 1️⃣ 重叠检查：开跑前 git pull --ff-only 已最新（HEAD=origin/main=a8dd780 = R2751 RESULT 补记），meta.round=2751，无 _r2752_x、无其它雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
 2️⃣ 关注图谱：本 executor 运行 python3 scripts/follow_graph_scan.py --help 想看用法，但该脚本不用 argparse，--help 实际启动了扫描（pid 124915，10:10 CST）；未再启动第二个。结果 follow_graph/last_result.json at 2026-12-10 10:10 CST（ok，errors 0，calls 70），与底稿 _r2752_x/fg_baseline/（09:47 CST，R2751）比对。
 3️⃣ 按 R2734–R2751 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker）、KW/mentions（顺序：薄栏独立 KW → 静号 → 核心栏 KW → mentions）后台并行，写不同文件。
 4️⃣ UF 50 号：38 成功 / 12 个 404；必盯 228 号：208 成功 / 20 个 404（只记录未删名单）。UF 分片 1500-1549 内与薄栏必盯重叠 4（oryvnlaunch, TapSeal, giwapad_xyz, soomdotfun），在 UF 读，必盯不重复读。
 5️⃣ KW/mentions 15 次全部一次成功（无 429/503）；无 lane deferred。
 6️⃣ 静号 GetXAPI user/search "launchpad" 返回 20 个用户，未翻页；规范化（补 username/screen_name/public_metrics）后 filter：sentToReview 0，skipped 20。
 7️⃣ DS 思考开启本轮 finish=length 无 JSON → 思考关闭 + json_object 重试一次得到可解析 JSON（dsFallback=false）。
 8️⃣ x_budget resetAtCST 显示 2026-12-11 08:00 CST（共享 remaining 192 未重置）→ 共享 tight，用付费 GetXAPI 按 ample 力度扫全栏。
- pushSha: dce2581
