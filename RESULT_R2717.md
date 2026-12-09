# RESULT R2717

- 时间：2026-12-09 22:58 CST（10 分钟节奏）
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=9a741f8 = R2716 RESULT），meta.round=2716，无 _r2717_x，无雷达扫描进程；推送前再 fetch，远端仍 9a741f8 → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按用户 2026-12-08 22:22 授权立刻用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。evening_reserve 未改。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（预拆 uf0a/uf0b/uf1a/uf1b，一次成功）、必盯 18（must0a..must8b，must4b 返回 0 帖；片内 7 个薄栏必盯重叠号 @Dex_Protocol/@signetguard/@zinsprotocol/@ZIPSA_GIWA/@alephtape/@UnswappableHQ/@popularfi_xyz 只在 UF 读一次）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）、静号 1（打新 user-search "fair mint"））。advanced_search 失败尝试 429×1（kwthin_BTC，退避 5s 后重试成功）。另：关注图谱 70 次（22:54 CST）；复核 @zerogasnft/@XimFlow_ai user/tweets 2 次（均 0 帖）。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 36.303 → 收盘 36.193；spendUsdEst≈0.110（含关注图谱 70 次、主扫 37、429×1、静号 1、复核 2、me 2）。
- ufCursor: 2846 @backfillcfd → 2896 @Starkchypad（50 号，2846-2895，末号 @usefundkit）
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 打新 user-search 1
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选 admit=[]；followGraphAdmit=[]；silentAdmit=[]。
- 不收/watch：@qpadstarknet（Starknet 发射台，只是回复帖，无官号窗口；R2701 已判不收，$QPAD 12-07 已 LIVE）；@orlunaxyz（Solana 打新筛选 agent 宣传帖）；@CloudflareMode / @nylum_xyz / @eterna_markets / @heron_markets / @questsdotfun / @WiwaToken / @MagicNetPets（仅第三方列表/日历点名）；关注图谱大号新粉丝 74 个（去重 70，个人号/当日新注册空号为主；@zerogasnft 今日新建 0 帖无官网、@XimFlow_ai 2014 老号 复核 0 帖 → 不收）；静号 打新 "fair mint" 20 个（too_many_posts 8、not_new 12，送审 0）。

## ≤2h 窗口

- 本轮窗口 22:58–2026-12-10 00:58 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：无。**
- 已通知不重复：Hoodwale 23:00（R2712）；NEV4 22:00（R2713）；KitzyClubz/DRACHENFLUG 22:00（R2709）；Chainbitz ≈21:49（R2709）；HOODKIN 21:30（R2708）。
- 窗口内但仅第三方日历（@AZAXYNE 12-09 17:41 CST 日历帖），无官号原帖确认 → 不通知：CAPTIVEZ 23:45；Public Facing GTD 12-10 00:00；Smoker Kid GTD/OG 23:00；DIGITAL REFLECTION 23:00。
- 窗口外：Glass Launchpad $GLASS 12-10 01:00 CST；Wasteland Skulls WL 02:00 CST。

## silentAccounts

- ran: true（打新，scripts/silent_accounts.py plan --round 2717 → userQuery "fair mint"）
- GetXAPI user/search 返回 20 个用户；silentCap=1，未另读静号 mentions
- filter：seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 8、not_new 12）

## followGraph

- ran: true（22:54 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；运行前工作区底稿（R2716 22:38）备份 _r2717_x/fg_snapshot_prev.json、_r2717_x/fg_last_result_prev.json）
- 与底稿比对：smart 18 来源无变化；big 8 来源净增 74，无删除
- newSmartFollows: 0；newBigFollowers: 74（去重 70）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（22:56 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-09 22:58 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2717，added=[]）
- meta.round 2717；meta.previousRound 2716；meta.newThisRound=[]；meta.round2717Added=[]；meta.ufCursorR2717 写入；meta.silentNext=挖矿；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]

## notify

- notify: false（无新收录、无新的官号确认 ≤2h 窗口、推送成功 → 安静）
- alert: 空

## 下一轮轮换

- ufNext: 2896 @Starkchypad
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: 挖矿（"GPU mine"）

- dsNote: DeepSeek deepseek-flash 批量筛选：思考开启 finish=length 全 reasoning 无 content → 思考关闭+json_object 得 JSON；admit []；followGraphAdmit []；silentAdmit []；le2h []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 复制 _r2716_x 脚本后 grep 复查 _r2717_x：0 处 `_r2716_x` 残留；复制的 silent_users.py 标签仍为 silent_user_BTC，已改为 silent_user_daxin。② 静号 filter 首次 posts_unknown×20（payload 无 public_metrics），本地补 public_metrics 后重跑，未额外消耗 X 读。③ follow_graph/ 工作区未提交底稿（R2716 22:38）未丢弃，本轮扫描在其上增量更新并一起提交。
- pushSha: 70d17e5（数据 commit；RESULT 内 pushSha 于随后小提交补写）
