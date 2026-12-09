# RESULT R2716

- 时间：2026-12-09 22:45 CST（触发 22:35 CST，10 分钟节奏）
- 重叠检查：开跑前 git pull 已最新（远端 3f30182 = R2715 RESULT），meta.round=2715，无 _r2716_x，无雷达扫描进程；推送前再 fetch，远端仍停在 3f30182 → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按用户 2026-12-08 22:22 授权立刻用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。evening_reserve 未改。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（预拆 uf0a/uf0b/uf1a/uf1b，一次成功）、必盯 18（must0a..must8b，must4b 返回 0 帖；片内 6 个薄栏必盯重叠号 @namudotfm/@z000fun/@OsigeExchange/@GamaDotWin/@DesignFabShop/@crckit_xyz 只在 UF 读一次）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）、静号 1（Starknet user-search "Starknet mint"））。advanced_search 无 429/503。另：关注图谱 70 次（22:38 CST）；复核 @TRYDdotFUN user/tweets 1 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 36.412 → 收工 36.303；spendUsdEst≈0.109（含关注图谱 70 次、主扫 37、静号 1、复核 1）。
- ufCursor: 2796 @Zomopad → 2846 @backfillcfd（50 号，2796-2845，末号 @Qminepad）
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 Starknet user-search 1
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选 admit=[]；followGraphAdmit=[]；silentAdmit=[]。
- 不收/watch：@TRYDdotFUN（Elysium 关键词 12-09 22:37 CST 官号原帖「You can now launch coins on @Enter_Elysium from TRYD!」；官网 tryd.fun 200 且回链 x.com/TRYDdotFUN。但 TRYD 是 11 月底起在 Solana 运营的老发射台（迁移/Monolith），只是新开 Elysium 链上发币 → 老项目跨链扩展，DS 列 watch，不收；R2663–R2665 亦为 watch）；@hylqfi（已发 CA → 过早期）；@T0dotfun（铭文 mint 仅第三方转述）；@MagicNetPets / @Quantum_koala01 / @dontbuy_ / @mello_club / @Tecnocoindev / @QPad / @EtchydotFun（前轮 watch 或仅第三方点名）；关注图谱大号新粉丝 45 个去重（个人号/新注册空号为主；@Faceoffmarkets Solana 预测市场 2 粉 2 帖、@MemeToolsX 2024 老 meme 发射工具 → 不收）；静号 Starknet user-search 13 个（社区号/个人号/空号；送审 @Starknet_Inu 为 meme 狗币号，1 帖 31 粉 → skip）。

## ≤2h 窗口

- 本轮窗口 22:45–2026-12-10 00:45 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：无。**
- 已通知不重复：Hoodwale 23:00（R2712）；NEV4 22:00（R2713）；KitzyClubz/DRACHENFLUG 22:00（R2709）；Chainbitz ≈21:49（R2709）；HOODKIN 21:30（R2708）。
- 窗口内但仅第三方日历，无官号原帖确认 → 不通知：CAPTIVEZ 23:45；Public Facing GTD 12-10 00:00；Smoker Kid GTD/OG 23:00；DIGITAL REFLECTION 23:00。
- 窗口外：Glass Launchpad $GLASS 12-10 01:00 CST（距 00:45 还差 15 分钟，未落入 ≤2h，且无官号新确认）；库内 @veyloramarket 官帖 12-09 22:18 CST：12-14 Elysium 主网 + Montra 代币发射；库内 @Hoowlingnft 官帖：Hootlings mint 12-14 12:30 UTC（20:30 CST）。

## silentAccounts

- ran: true（Starknet，scripts/silent_accounts.py plan --round 2716 → userQuery "Starknet mint"）
- GetXAPI user/search 返回 13 个用户；silentCap=1，未另读静号 mentions
- 归一化 userName→username 后 filter：seen 13 / sentToReview 1 / admitted 0 / skipped 12（too_many_posts 4、not_new 7、protected 1）

## followGraph

- ran: true（22:38 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；上一份快照/结果（R2715 22:26）备份 _r2716_x/fg_snapshot_prev.json、_r2716_x/fg_last_result_prev.json）
- newSmartFollows: 0；newBigFollowers: 46（去重 45）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 22:45 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2716，added=[]）
- meta.round 2716；meta.previousRound 2715；meta.newThisRound=[]；meta.round2716Added=[]；meta.ufCursorR2716 写入；meta.silentNext=打新；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: false（无新收录、无新的官号确认 ≤2h 窗口、推送成功 → 安静）

## 下一轮轮换

- ufNext: 2846 @backfillcfd
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: 打新（"fair mint"）

- dsNote: DeepSeek deepseek-flash 批量筛选：思考开启 finish=length 全 reasoning 无 content → 思考关闭+json_object 得 JSON；admit []；followGraphAdmit []；silentAdmit []；le2h []；@TRYDdotFUN 列 watch。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 复制 _r2715_x 脚本后发现 9 个脚本共 22 处 `_r2715_x` 路径引用，已全部 sed 为 `_r2716_x`，复查 0 处残留。② 22:38 CST 运行 `follow_graph_scan.py --help` 时脚本不识别 --help 直接执行了扫描（70 次），即本轮关注图谱扫描；上一份快照已在 22:37 备份，diff 基准正确。
- pushSha: 3a043df（数据 commit；RESULT 内 pushSha 于随后小提交补写）
