# RESULT R2714

- 时间：2026-12-09 22:20 CST
- 重叠检查：开跑前 git pull 已最新，meta.round=2713，无 _r2714_x，无雷达扫描进程；收工前再 fetch，远端仍停在 91b8076 → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按用户 2026-12-08 22:22 授权立刻用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（预拆 uf0a/uf0b/uf1a/uf1b，uf0b/uf1a 各 1 次超时后重试成功）、必盯 18（must0a..must8b，must4b 返回 2 帖；片内 5 个薄栏必盯重叠号 @Swornfund/@usezhen/@layerzeroth/@tapebox/@jebi_giwa 只在 UF 读一次）、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）、静号 1（DogeEVM user-search；静号 mentions 与薄栏 mentions DogeEVM 同 query，复用 men_DogeEVM，不重复读））。advanced_search 失败尝试 429×4、超时×3，退避后重试成功。另：候选复核 user/tweets 4（@RongUpTop/@nightbellxyz/@Munchiesxyz/@bondordie）、静号 user-search 误跑 1 次（复制的 silent_users.py 仍指向 _r2713_x/plan.json，跑成了 GIWA launch；已改正重跑 DogeEVM）、关注图谱 70 次（22:10 CST 本轮实际运行）。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 36.773 → 收工 36.660；spendUsdEst≈0.113（含关注图谱 70 次、主扫、静号、复核 4、误跑 1）
- ufCursor: 2696 @elypsisxyz → 2746 @useisobath（50 号，2696-2745，末号 @jebi_giwa；片内 @Swornfund/@usezhen/@layerzeroth/@tapebox/@jebi_giwa 同时在薄栏必盯）
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 DogeEVM user-search 1（mentions 复用）
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选 admit=[]；候选复核无 admit。
- 不收/watch：关注图谱聪明号新增 @RifatOfficiall（个人/社区号 skip）、@Trade4Mom（个人号 skip）；大号新粉丝中 @RongUpTop（Rongup，$RONGUP 12-09 22:02 CST 官帖「live on BNB Smart Chain」带 CA → 已发币 skip）、@nightbellxyz（NightBell，$NBELL 12-09 22:00 CST 官帖「live on @ponsdotfamily」带 CA → 已发币 skip）、@bondordie（Solana trenches 游戏 skip）、@tidewalletcc（AI agent 钱包基础设施 skip）、@Burnpadsol_（库内 burnpad 重复 skip）、@Munchiesxyz（建号 12-08，0 帖，bio「Born in the kitchen. Built in pixels.」→ watch）；@AmmoraHQ / @MontraXYZ / @EtchydotFun / @giwapunk / @TecnoCoin → watch；第三方「Early NFT」列表（@weingfo 21:14 CST）点名的 @Quantum_hood / @OrdiComputers / @DuneFennec / @TheShonenSaga / @Nobodies_RH / @bullishbearsUP / @Hashheadss / @Piglets_hq / @Zequoiahq / @Mintsukioo / @brokepilled / @gremlinzz_co / @StarkQuanta 均无官号自述 → watch。

## ≤2h 窗口

- 本轮窗口 22:15–2026-12-10 00:15 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：无。**
- 已通知不重复：HOODKIN 21:30（R2708）；Chainbitz ≈21:49（R2709）；KitzyClubz GTD 22:00（R2709）；DRACHENFLUG 22:00（R2709）；RATS 22:00（R2702）；NEV4 22:00（R2713，已过去）；Hoodwale 23:00（R2712；官号 @HoodwaleNFT 21:17 CST「2 hours left … 3 PM UTC」）。
- 窗口内但仅第三方日历（@AZAXYNE / @idirish25 / @KaeserProsper），无官号原帖确认 → 不通知：CAPTIVEZ ~23:45 CST；Public Facing GTD 12-10 00:00 CST；Smoker Kid GTD/OG 15:00 UTC=23:00 CST（R2710 已记两份日历 14:00/15:00 UTC 冲突且仅第三方）；DIGITAL REFLECTION @dontbuy_ ~15:00 UTC=23:00 CST。
- 窗口外：Wasteland Skulls WL 02:00 CST、The Manings 03:00 CST、$GLASS 12-10 01:00 CST、库内 @agentlabchain $LAB pool 12-10 00:00 UTC=08:00 CST。

## silentAccounts

- ran: true（DogeEVM，scripts/silent_accounts.py plan --round 2714 → userQuery "DogeEVM"，mentionQuery has:mentions (DogeEVM OR DogeOS) (mint OR launch) -is:retweet）
- GetXAPI user/search 返回 2 个用户（@DogeEvmos 2022 老币、@DogeevMurad 2016 个人空号）；mentions 20 帖复用 men_DogeEVM
- 归一化：userName→username、users→data、author.userName→author_username 后 filter：seen 39 / sentToReview 0 / admitted 0 / skipped 39（already_in_library 13、profile_unresolved 10、deferred_overflow 14、too_many_posts 1、not_new 1）

## followGraph

- ran: true（本轮 22:10 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；上一份快照/结果备份 _r2714_x/fg_snapshot_prev.json、_r2714_x/fg_last_result_prev.json）
- newSmartFollows: 2（@RifatOfficiall 聪明号 TheVoldron；@Trade4Mom 聪明号 Degen_Hardy）；newBigFollowers: 94（去重 85）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 22:18 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2714，added=[]）
- meta.round 2714；meta.previousRound 2713；meta.newThisRound=[]；meta.round2714Added=[]；meta.ufCursorR2714 写入；meta.silentNext=BTC；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: false（无新收录、无新的官号确认 ≤2h 窗口、推送成功 → 安静）

## 下一轮轮换

- ufNext: 2746 @useisobath
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: BTC（"Ordinals mint"）

- dsNote: 批量筛选与候选复核均为 DeepSeek deepseek-flash：思考开启 finish=length 全 reasoning 无 content → 思考关闭+json_object 得 JSON；admit []；复核 le2hNotify 空。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读，沿用 R2711–R2713 记录方式）
- 异常：复制 R2713 的 silent_users.py 后我又用 R2713 原文件 sed 覆盖了一次，导致它仍指向 _r2713_x，误跑 1 次 GIWA user-search，并把 _r2713_x/silent_users_payload.json（未跟踪文件）覆盖；已把结果移到 _r2714_x/silent_users_payload_GIWAmistake.json，改正脚本后重跑 DogeEVM。
- pushSha: 94e6fd0（数据 commit；RESULT 内 pushSha 于随后小提交补写）
