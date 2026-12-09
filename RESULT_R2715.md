# RESULT R2715

- 时间：2026-12-09 22:31 CST（触发 22:23 CST，10 分钟节奏）
- 重叠检查：开跑前 git pull 已最新，meta.round=2714，无 _r2715_x，无雷达扫描进程；收工前再 fetch，远端仍停在 963ad84 → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按用户 2026-12-08 22:22 授权立刻用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。evening_reserve 未改。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（预拆 uf0a/uf0b/uf1a/uf1b，一次成功）、必盯 18（must0a..must8b，must4b 返回 0 帖；片内 5 个薄栏必盯重叠号 @Avenzafinance/@zeroportlaunch/@SatlingsRGB/@leviosa_sdk/@dogscreener_org 只在 UF 读一次）、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）、静号 1（BTC user-search "Ordinals mint"））。advanced_search 失败尝试 429×1（kwthin_GIWA，退避 5s 后重试成功）。另：关注图谱 70 次（22:26 CST 本轮实际运行）。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 36.52 → 收工 36.412；spendUsdEst≈0.108（含关注图谱 70 次、主扫、静号）。R2714 收工 36.66 → 本轮开跑前已有约 0.14 的轮间消耗。
- ufCursor: 2746 @useisobath → 2796 @Zomopad（50 号，2746-2795，末号 @nessusmontra）
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 BTC user-search 1
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选 admit=[]；followGraphAdmit=[]；silentAdmit=[]。
- 不收/watch：@SYR0xyz（DS 列 watch；库内已有 syro R1900，且官帖带 CA → 重复/已发币）；@MagicNetPets / @EtchydotFun（前轮 watch，无官号新自述）；@TheEyesBTC（库内 R2487，仅第三方 AMA 点名）；@MedievalOrder（Ordinals 777，mint 12-12 11AM EST，仅第三方 WL 抽奖帖）；关注图谱大号新粉丝 7 个（个人号/新注册空号；@EnCryptpq 为 Solana 后量子钱包，基础设施）；静号 BTC user-search 20 个（2022–2023 老 Ordinals 铭文号/仿盘）。

## ≤2h 窗口

- 本轮窗口 22:29–2026-12-10 00:29 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：无。**
- 已通知不重复：Hoodwale 23:00（R2712）；NEV4 22:00（R2713）；KitzyClubz/DRACHENFLUG 22:00（R2709）；Chainbitz ≈21:49（R2709）；HOODKIN 21:30（R2708）。
- 窗口内但仅第三方日历，无官号原帖确认 → 不通知：CAPTIVEZ 23:45；Public Facing GTD 12-10 00:00；Smoker Kid GTD/OG 23:00；DIGITAL REFLECTION 23:00。
- 窗口外：库内 @veyloramarket 官帖 12-09 22:18 CST：12-14 10:00 UTC（18:00 CST）Elysium 主网目标、12:00 UTC（20:00 CST）Montra 代币发射；库内 @TheChartkins 回复「Tomorrow, 10 Dec」OpenSea（未给时刻）。

## silentAccounts

- ran: true（BTC，scripts/silent_accounts.py plan --round 2715 → userQuery "Ordinals mint"）
- GetXAPI user/search 返回 20 个用户；silentCap=1，未另读静号 mentions
- 归一化 userName→username 后 filter：seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 18、not_new 2）

## followGraph

- ran: true（本轮 22:26 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；上一份快照/结果备份 _r2715_x/fg_snapshot_prev.json、_r2715_x/fg_last_result_prev.json）
- newSmartFollows: 0；newBigFollowers: 9（去重 7）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 22:30 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2715，added=[]）
- meta.round 2715；meta.previousRound 2714；meta.newThisRound=[]；meta.round2715Added=[]；meta.ufCursorR2715 写入；meta.silentNext=Starknet；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]

## notify

- notify: false（无新收录、无新的官号确认 ≤2h 窗口、推送成功 → 安静）

## 下一轮轮换

- ufNext: 2796 @Zomopad
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: Starknet（"Starknet mint"）

- dsNote: DeepSeek deepseek-flash 批量筛选：思考开启 finish=length 全 reasoning 无 content → 思考关闭+json_object 得 JSON；admit []；le2h []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：复制脚本后 grep 检查 _r2715_x 下所有脚本/plan 只引用 _r2715_x，无旧目录引用，本轮无误跑。GetXAPI 余额 R2714 收工 36.66 → 本轮开跑 36.52（轮间其它消耗约 0.14）。
- pushSha: d6634fd（数据 commit；RESULT 内 pushSha 于随后小提交补写）
