# RESULT R2718

- 时间：2026-12-09 23:13 CST（10 分钟节奏）
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=386707e = R2717 RESULT），meta.round=2717，无 _r2718_x，无雷达扫描进程；推送前再 fetch，远端仍 386707e → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按用户 2026-12-08 22:22 授权立刻用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。evening_reserve 未改。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（预拆 uf0a/uf0b/uf1a/uf1b，一次成功）、必盯 18（must0a..must8b，must4b 返回 0 帖；片内 4 个薄栏必盯重叠号 @Starkchypad/@everytradepays/@usegiwagent/@qubytfun 只在 UF 读一次，must 228 = 232-4）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）、静号 1（挖矿 user-search "GPU mine"））。advanced_search 无 429/503。另：关注图谱 70 次（23:07 CST）；getxapi me 2 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 36.193 → 收盘 36.085；spendUsdEst≈0.108（含关注图谱 70 次、主扫 37、静号 1、me 2）。
- ufCursor: 2896 @Starkchypad → 2946 @Printormint（50 号，2896-2945，末号 @TheEyesBTC）
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 挖矿 user-search 1
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选 admit=[]；followGraphAdmit=[]；silentAdmit=[]。
- 不收/watch：@verdictfi_fun（关注图谱，Elysium 后量子预测 CLOB，bio 带 $VRD 疑似已发币，0 帖信息 → watch）；@Vauntery_（关注图谱，「$VAUNT coming this week on @blankdotbuild」，无 mint/开盘窗口 → 不收）；@pecunfinance（回复帖「migrating to elysium」，前轮观察，时间线未公布 → 维持观察）；@usekeldrin（$KELD 已 launched → 不收）；@KrwqCash/@Krwqcashkr（KRWQ 与库内 @GAMA_GIWA 测试网合作，非新项目）；@Mine_GPU / @MineGPU / @gpuminefun / @GPUminesol（静号 挖矿，bio 带 CA/pump 已发币 → 不收）；@LauraSatsMusic（聪明号新关注，Bitcoin AI 歌手/agent，非项目）；关注图谱大号新粉丝 66 个（去重 57，个人号/当日新注册空号为主）。

## ≤2h 窗口

- 本轮窗口 23:13–2026-12-10 01:13 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：无。**
- 已通知不重复：Hoodwale 23:00（R2712）；NEV4 22:00（R2713）；KitzyClubz/DRACHENFLUG 22:00（R2709）；Chainbitz ≈21:49（R2709）；HOODKIN 21:30（R2708）。
- 窗口内但仅第三方日历（@AZAXYNE 12-09 17:41 CST 等日历帖），无官号原帖确认 → 不通知：CAPTIVEZ 23:45；Public Facing GTD 12-10 00:00；Smoker Kid GTD/OG 23:00；DIGITAL REFLECTION 23:00；Glass Launchpad $GLASS 12-10 01:00 CST（本轮落入 ≤2h，但仍无官号确认）。
- 窗口外：Wasteland Skulls WL 02:00 CST；The Manings 03:00 CST；库内 @veyloramarket 12-14 Elysium 主网 + Montra 代币发射。

## silentAccounts

- ran: true（挖矿，scripts/silent_accounts.py plan --round 2718 → userQuery "GPU mine"）
- GetXAPI user/search 返回 20 个用户；silentCap=1，未另读静号 mentions
- filter：seen 20 / sentToReview 1 / admitted 0 / skipped 19（too_many_posts 10、not_new 7、no_product_signal 1、already_in_library 1）；送审 @Mine_GPU（bio 带 pump CA，已发币）→ 不收

## followGraph

- ran: true（23:07 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；运行前工作区底稿（R2717 22:54）备份 _r2718_x/fg_snapshot_prev.json、_r2718_x/fg_last_result_prev.json）
- 与底稿比对：smart 18 来源新增 1；big 8 来源净增 66，无删除
- newSmartFollows: 1（@LauraSatsMusic）；newBigFollowers: 66（去重 57）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（23:11 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-09 23:13 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2718，added=[]）
- meta.round 2718；meta.previousRound 2717；meta.newThisRound=[]；meta.round2718Added=[]；meta.ufCursorR2718 写入；meta.silentNext=台子/Meme；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: false（无新收录、无新的官号确认 ≤2h 窗口、推送成功 → 安静）
- alert: 空

## 下一轮轮换

- ufNext: 2946 @Printormint
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: 台子/Meme（"launchpad"）

- dsNote: DeepSeek deepseek-flash 批量筛选：思考开启 finish=length 全 reasoning 无 content → 思考关闭+json_object 得 JSON；admit []；watch 6；followGraphAdmit []；silentAdmit []；le2h []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 复制 _r2717_x 脚本后 grep 复查：0 处 _r2717_x / 2717 残留；静号标签已改为 silent_user_mining。② 必盯 = 薄栏 Watch 并集 232 − UF 片内重叠 4 = 228，按 25 一组拆分后余 3 个，已并入 must8b（304 字符 < 512），避免多 2 次空读。③ 无其他异常。
- pushSha: 94e895a（数据 commit；RESULT 内 pushSha 于随后小提交补写）
