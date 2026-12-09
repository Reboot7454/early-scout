# RESULT R2720

- 时间：2026-12-09 23:48 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=47db136 = R2719 RESULT），meta.round=2719，无 _r2720_x，无雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按 2026-12-08 22:22 授权立刻用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（预拆 uf0a/uf0b/uf1a/uf1b，一次成功）、必盯 18（must0a..must8b；must3b 首次 429 退避 5s 后成功；片内 7 个薄栏必盯重叠号 @TapeFomo/@CircuitPolicy/@NovaStarknetBot/@QCatsnft/@StarkGoblin/@DeWEBLaunchpad/@asperpad 只在 UF 读一次，must 225 = 232-7）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）、静号 1（GO盘 user-search "GO launch"））。另：关注图谱 70 次（23:41 CST）；getxapi me 2 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 35.977 → 收盘 35.869；spendUsdEst≈0.108（含关注图谱 70 次、主扫 37、静号 1、me 2）。
- ufCursor: 2996 @ingothook → 3046 @TheSchrodingers（50 号，2996-3045，末号 @Biggreenrh）
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 GO盘 user-search 1
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选 admit=[]；followGraphAdmit=[]；silentAdmit=[]。
- 不收/watch：@encycloquantum（Elysium “Introducing Quantum ERA”，CA Soon，4 粉，无窗口/部署确认 → watch）；@golaunchdotdev（静号 GO盘，Solana 拍照发币，6 推 → watch）；@Overdriveagents（已在库，仅第三方喊 launch）；@darkpool_trade（Elysium 隐私交易，paper trading → watch）；@ZevectraTech（已 LIVE 并发 $ZEVEC CA → 不收）；关注图谱聪明号新关注 @FanLauraSats（AI 歌手粉丝页）、@mamamag（男性杂志）→ 不收；大号新粉丝 86 个（去重 77）多为个人号/空号，@zogecoin_solana / @imhappyPF bio 带 CA → 不收。

## ≤2h 窗口

- 本轮窗口 23:48–2026-12-10 01:48 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：Glass Launchpad $GLASS 12-10 01:00 CST。**
  - 官号 @glasslaunch 原帖 12-09 23:24 CST：「$GLASS launches today. 12:00 PM ET · 17:00 UTC  Fair launch on Glass. No presale, no team allocation.」 https://x.com/glasslaunch/status/2130685057777934592
  - 官号原帖 12-09 23:29 CST：「The only $GLASS CA will be posted here at 17:00 UTC and on glasslaunch.xyz/coin.」 https://x.com/glasslaunch/status/2130686400505029078
  - 本轮 UF 分片 2996-3045 含 @glasslaunch；R2713–R2719 本地信号均未出现该官号帖，此前只按第三方日历（@AZAXYNE）记为不通知。
  - data.json：glass-launchpad schedule.status → official-confirmed，补 officialConfirmed / officialPost / note / whatsNew。
- 已通知不重复：Hoodwale 23:00（R2712）；NEV4 22:00（R2713）；KitzyClubz/DRACHENFLUG 22:00（R2709）；Chainbitz ≈21:49（R2709）；HOODKIN 21:30（R2708）。
- 窗口内但仅第三方日历，无官号原帖确认 → 不通知：CAPTIVEZ 23:45；Public Facing GTD 12-10 00:00；Smoker Kid GTD/OG 23:00；DIGITAL REFLECTION 23:00。
- 窗口外：Wasteland Skulls WL 02:00 CST；The Manings 03:00 CST；Weens on Robinhood ≈03:45 CST；VeyLora 主网/代币 12-14 10:00/12:00 UTC（官号 22:18 CST）。

## silentAccounts

- ran: true（GO盘，scripts/silent_accounts.py plan --round 2720 → userQuery "GO launch"）
- GetXAPI user/search 返回 20 个用户；silentCap=1，未另读静号 mentions
- filter：seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 19 / not_new 1）

## followGraph

- ran: true（23:41 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；运行前备份 _r2720_x/fg_snapshot_prev.json、_r2720_x/fg_last_result_prev.json；结果另存 _r2720_x/fg_snapshot_2341.json / fg_last_result_2341.json）
- 与底稿（R2719 23:20）比对：smart 新增 2（Degen_Hardy 1：@FanLauraSats；knowerofmarkets 1：@mamamag）；big 新增 86，去重 77（binance 27 / solana 24 / ethereum 15 / robinhoodapp 6 / robinhoodcrypto 6 / layerzero_core 4 / ponsdotfamily 2 / opensea 2）
- newSmartFollows: 2；newBigFollowers: 86（去重 77）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（23:47 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-09 23:48 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2720，added=[]）
- meta.round 2720；meta.previousRound 2719；meta.newThisRound=[]；meta.round2720Added=[]；meta.ufCursorR2720 写入；meta.silentNext=LayerZero；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: true（新的官号确认 ≤2h 窗口：Glass Launchpad $GLASS 12-10 01:00 CST；无新收录；推送成功）
- alert:
  【早期打新雷达 R2720】
  ≤2h 官号确认窗口：Glass Launchpad（@glasslaunch）$GLASS 12-10 01:00 CST fair launch（官号原帖 23:24 CST：12:00 PM ET · 17:00 UTC；CA 于开盘时公布）
  本轮无新收录。
  面板：https://reboot7454.github.io/early-scout/

## 下一轮轮换

- ufNext: 3046 @TheSchrodingers
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: LayerZero（"LayerZero OFT"）

- dsNote: DeepSeek deepseek-flash 批量筛选：思考开启 finish=length 全 reasoning 无 content → 思考关闭+json_object 得 JSON；admit []；watch 5；followGraphAdmit []；silentAdmit []；le2h 1（Glass $GLASS 01:00 CST，官号确认）。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 复制 _r2719_x 脚本后 grep 复查：脚本与 plan.json 0 处 _r2719_x / 2719 残留；静号标签改为 silent_user_go。② must3b 首次 429，退避 5s 后成功。③ 关注图谱与主扫并行后台运行，23:41 CST 完成。④ Glass $GLASS：任务说明把它列为“仅第三方”，本轮 UF 分片首次读到官号原帖，按官号确认处理。
- pushSha: 27fa83e（数据 commit；RESULT 内 pushSha 于随后小提交补写）
