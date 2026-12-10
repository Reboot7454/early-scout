# RESULT R2757

- 时间：2026-12-10 12:03 CST
- 重叠检查：开跑 11:53 CST git pull：Already up to date，HEAD=origin/main=ab3d0f1（R2756 RESULT 补记），meta.round=2756；无 _r2757 目录、无 UF/必盯/KW/关注图谱雷达进程。follow_graph/ snapshot.json 与 last_result.json 与 R2756 收盘快照 _r2756_x/follow_graph_snapshot_1140.json 内容一致（mtime 11:41:39 CST）→ 期间无其他扫描。写入前 12:01 CST 再 git pull：Already up to date，meta.round=2756。判定无同轮重叠，开跑 R2757。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 298：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（台子/Meme）；静号 1（GIWA user-search "GIWA launch"）。另：关注图谱 70（本轮 11:55 扫描）。）
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 24.026 → 收盘 23.658；spendUsdEst≈0.368（含本轮关注图谱 70 次）。
- ufCursor: 1750 @Puppet_pro → 1799 @tryCashed（50 号），next=1800 @SnipeTech_；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（35 成功 / 15 个 404）；必盯 user/tweets 232（212 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 台子/Meme 1；静号 GIWA user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：先思考开启，finish=length（max_tokens 6000 全被 reasoning 用完，无 JSON）→ 立刻改「思考关闭 + json_object」重试一次，finish=stop，得到可解析 JSON：admit 0，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- 复核：
- 关注图谱 smart 新增 1（去重）：@boardyai（AI 社交引荐工具，基础设施）→ 不收；DS followGraphAdmit []
- 关注图谱 big 新增 21（去重；last_result 计数 26 含跨大号重复）：多为新注册空号/个人号/KOL；@bulmolabs（EVM 批量转账 multisend 工具，基础设施）、@vankorcoin（$VANKOR 币叙事）、@memefund_（funded trading，Coming 2027）、@sleighdotfun（Solana，无 bio 细节/无帖）→ 不收；DS followGraphAdmit []
- 静号 user-search "GIWA launch" 1 用户：@VordaLaunch（库内）；sentToReview 0；skipped 1（already_in_library 1）

## watch

- @numencash：GIWA 发射台（Ammora SDK 驱动），官号有帖但无 mint/预售钟点 → 维持 watch
- @zayrotrade：GIWA Sepolia 永续 DEX，testnet 已 live、无新 mint 窗口 → watch
- @CelesteDroper：Bulla launchpad GIWA Sepolia 更新，无窗口 → 维持 watch
- @JoinKrater / @useCraftpad / @Lean4pad / @Ordcraft_World / @OrdVibeHQ / @0xlukewae / @QwaddlePad / @Reionchain / @LibertySwapFi / @onepumpcc / @brokepilled / @LimeUpOfficial / @runesbiz：前轮 watch 维持，本轮无官号确认 mint/预售窗口

## ≤2h 窗口

- 本轮窗口 11:53–13:53 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点；库内 @qubytfun perps testnet「next few hours」非 mint/预售）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS、Wasteland Skulls。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。第三方日历 only 不算 ≤2h。

## silentAccounts

- ran: true（GIWA，scripts/silent_accounts.py plan --round 2757 → userQuery "GIWA launch"）
- GetXAPI user/search 返回 1 个用户（has_more=true，按规则不翻页）
- seen 1 / sentToReview 0 / admitted 0 / skipped 1（already_in_library 1：@VordaLaunch）

## followGraph

- ran: true（11:55 CST 本 executor 运行 python3 scripts/follow_graph_scan.py，未加 --help，ok，errors 0，calls 70；对比底稿 _r2757_x/fg_baseline/ = 11:41 CST R2756 收盘快照）
- last_result 计数 smart 1 / big 26；与底稿快照集合差去重：smart 新增 1，big 新增 21 → 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（11:56 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 12:01 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2757，added=[]）
- meta.round 2757；meta.previousRound 2756；meta.newThisRound=[]；meta.round2757Added=[]；meta.ufCursorR2757 写入（next 1800 @SnipeTech_）；meta.silentNext=DogeEVM；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["GO盘"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2757_x/data_pre_apply_r2757.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口、推送成功）；alert 留空

## 下一轮轮换（R2758 偶数）

- ufNext: 1800 @SnipeTech_
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["GO盘"]
- silentNext: DogeEVM

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2758 偶数 → DogeEVM/LayerZero/BTC。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2757 台子/Meme）→ R2758 GO盘。静号 11 栏循环（R2757 GIWA）→ R2758 DogeEVM（scripts/silent_accounts.py plan --round 2758 → DogeEVM "DogeEVM"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length 无 JSON → 思考关闭 + json_object 重试成功；admit 0，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读；关注图谱已覆盖）
- 异常：
 1️⃣ UF 分片 1750-1799 内与薄栏必盯无重叠；必盯 232 号。
 2️⃣ UF 50 号：35 成功 / 15 个 404；必盯 232 号：212 成功 / 20 个 404（只记录未删名单）。
 3️⃣ KW/mentions 15 次全部一次成功（无 429/503）；无 lane deferred。
 4️⃣ 静号 GetXAPI user/search "GIWA launch" 仅返回 1 个用户（@VordaLaunch，库内），未翻页。
 5️⃣ DS 思考开启本轮 finish=length 无 JSON → 思考关闭 + json_object 重试成功；dsFallback=false。
 6️⃣ 关注图谱 last_result 计数 smart 1 / big 26，与 11:41 底稿集合差去重后 smart 1 / big 21（差额为同一号被多个大号关注的重复条目）。
 7️⃣ x_budget 共享 remaining 192 → tight，用付费 GetXAPI 按 ample 力度扫全栏；未调用共享 X 连接器，未申请审批。
- pushSha: 7e5d5c1（数据+docs）；RESULT 提交 8b14347
