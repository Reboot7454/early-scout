# RESULT R2756

- 时间：2026-12-10 11:48 CST
- 重叠检查：开跑 11:39 CST git pull：Already up to date，HEAD=origin/main=604b441（R2755 RESULT 补记），meta.round=2755；无 _r2756 目录、无 UF/必盯/KW/关注图谱雷达进程。follow_graph/ snapshot.json 与 last_result.json mtime 11:20:41 CST，与 R2755 收盘快照 _r2755_x/follow_graph_snapshot_1119.json 内容一致 → 期间无其他扫描。判定无同轮重叠，开跑 R2756。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1，resetAtCST 2026-12-11 08:00 CST 未重置；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 296（共享 0 + GetXAPI 主扫 296：UF user/tweets 逐号 50、必盯 user/tweets 逐号 230、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（挖矿）；静号 1（Tape/电路 user-search "TapeOut"）。另：关注图谱 70（本轮 11:40 扫描）。）
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 24.392 → 收盘 24.026；spendUsdEst≈0.366（含本轮关注图谱 70 次）。
- ufCursor: 1700 @squeez7z → 1749 @foodcoinpf（50 号），next=1750 @Puppet_pro；片内与薄栏必盯重叠：numencash、AurumworId（只在 UF 读一次；必盯 230 号）
- laneReads: UF user/tweets 50（35 成功 / 14 个 404 / 1 个 403）；必盯 user/tweets 230（210 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 挖矿 1；静号 Tape/电路 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：先思考开启，finish=length（max_tokens 6000 全被 reasoning 用完，无 JSON）→ 立刻改「思考关闭 + json_object」重试一次，finish=stop，得到可解析 JSON：admit 0，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- 复核：
- 关注图谱 smart 新增 14（去重）：库内 @OtherkingdomNFT / @KitsuSocietyRH / @pupil_nft / @QuantsMine / @Viking_Outlaws；前轮 watch @Mintsukioo / @bullishbearsUP / @brokepilled；@kova_lens / @qorrtrade / @creditfrontier 基础设施；@krinza / @eshamanideep 个人号；@runesbiz（RUNES，2 帖，无窗口）→ watch；DS followGraphAdmit []
- 关注图谱 big 新增 45（去重）：多为新注册空号/个人号/KOL/成人垃圾号；@LimeUpOfficial（多资产交易平台 launching soon，0 帖）→ watch；@Kobupf $Kobu meme → 不收；DS followGraphAdmit []
- 静号 user-search "TapeOut" 20 用户：sentToReview 0；skipped 20（already_in_library 5 / too_many_posts 14 / not_new 1）

## watch

- @brokepilled：关注图谱 smart 新增，RH 免费 mint（Supply set by the Fear & Greed Index），无官号钟点 → 维持 watch
- @LimeUpOfficial：关注图谱 big 新增，多资产交易平台 launching soon，0 帖 → watch
- @runesbiz：关注图谱 smart 新增，2 帖，无 mint/窗口证据 → watch
- @CelesteDroper：Bulla launchpad GIWA Sepolia 更新，无窗口 → 维持 watch
- @JoinKrater / @useCraftpad / @Lean4pad / @Ordcraft_World / @OrdVibeHQ / @0xlukewae / @QwaddlePad / @Reionchain / @LibertySwapFi / @onepumpcc：前轮 watch 维持，本轮无官号确认 mint/预售窗口

## ≤2h 窗口

- 本轮窗口 11:39–13:39 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS、Wasteland Skulls。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。第三方日历 only 不算 ≤2h。

## silentAccounts

- ran: true（Tape/电路，scripts/silent_accounts.py plan --round 2756 → userQuery "TapeOut"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（already_in_library 5 / too_many_posts 14 / not_new 1）

## followGraph

- ran: true（11:40 CST 本 executor 运行 python3 scripts/follow_graph_scan.py，未加 --help，ok，errors 0，calls 70；对比底稿 _r2756_x/fg_baseline/ = 11:20 CST R2755 收盘快照）
- last_result 计数 smart 16 / big 55；与底稿快照集合差去重：smart 新增 14，big 新增 45 → 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（11:41 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 11:46 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2756，added=[]）
- meta.round 2756；meta.previousRound 2755；meta.newThisRound=[]；meta.round2756Added=[]；meta.ufCursorR2756 写入（next 1750 @Puppet_pro）；meta.silentNext=GIWA；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["台子/Meme"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2756_x/data_pre_apply_r2756.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口、推送成功）；alert 留空

## 下一轮轮换（R2757 奇数）

- ufNext: 1750 @Puppet_pro
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["台子/Meme"]
- silentNext: GIWA

- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2757 奇数 → Starknet/Tape/电路/GIWA。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2756 挖矿）→ R2757 台子/Meme。静号 11 栏循环（R2756 Tape/电路）→ R2757 GIWA（scripts/silent_accounts.py plan --round 2757 → GIWA "GIWA launch"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length 无 JSON → 思考关闭 + json_object 重试成功；admit 0，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读；关注图谱已覆盖）
- 异常：
 1️⃣ UF 分片 1700-1749 内与薄栏必盯重叠 2 号（numencash、AurumworId）：同 handle 每轮只读 1 次，只在 UF 读；必盯 230 号。
 2️⃣ UF 50 号：35 成功 / 14 个 404 / 1 个 403；必盯 230 号：210 成功 / 20 个 404（只记录未删名单）。
 3️⃣ KW/mentions 15 次全部一次成功（无 429/503）；无 lane deferred。
 4️⃣ DS 思考开启本轮 finish=length 无 JSON → 思考关闭 + json_object 重试成功；dsFallback=false。
 5️⃣ 关注图谱 last_result 计数 smart 16 / big 55，与 11:20 底稿集合差去重后 smart 14 / big 45（差额为重复条目或底稿中已在另一来源出现的号）。
 6️⃣ x_budget 共享 remaining 192 → tight，用付费 GetXAPI 按 ample 力度扫全栏；未调用共享 X 连接器，未申请审批。
- pushSha: c296cbd
