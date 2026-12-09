# RESULT R2712

- 时间：2026-12-09 21:42 CST
- provider: getxapi（共享 X 开跑 x_budget：stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按规则立刻切付费 GetXAPI 按 ample 力度扫全栏。本轮未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 37（共享 0 + GetXAPI 37 成功读：UF 2、必盯 18、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3、其余 mentions 1、静号 2）；另复核 1（user/tweets @HoodwaleNFT）。advanced_search 失败尝试 429×8、502×8、超时×9，退避后预拆半批成功；must4b 返回 0 帖（R2711 同批亦 0）。关注图谱前置 21:17 CST 已运行 70 次，本轮未重跑。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 36.919 → 收工 36.881；spendUsdEst≈0.038
- ufCursor: 2596 @paidtag_xyz → 2646 @BIG2027coin（50 号，2596-2645，末号 @OvertaSolver；片内 @OKBLatch 同时在薄栏必盯，只在 UF 读一次）
- laneReads: UF 2；必盯 18（must0-8 拆 a/b）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 Tape/电路 user-search 1 + mentions 1
- mentions 轮换：本轮薄栏 mentions DogeEVM / LayerZero / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet","Tape/电路","GIWA"]，mentionsNextRest=["GO盘"]
- 静号轮换：本轮 Tape/电路（"TapeOut"，silent_accounts.py plan --round 2712 核对一致）；下一轮 silentNext=GIWA（"GIWA launch"）
- UF 下一轮：2646 @BIG2027coin
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选与候选复核均无 admit。
- 不收/watch：关注图谱聪明号 @astro_nolan / @icannotlie22（个人号 skip）；@REDPEELX / @FISTKINGTOKEN / @santa_claw_sol（已公布 CA）；@ladderxyz / @poolframefun / @DeaflonAgents / @ActualOnexyz（watch）；静号 @Khasiontape（TapeOut 社交平台，watch）；@HOSTPAY / @StepUPLauncher（watch）；@mello_club / @ord_intern（仅第三方提及，skip）；@Fateondotfun（已毕业）。

## ≤2h 窗口

- 本轮窗口 21:42–23:42 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：Hoodwale（@HoodwaleNFT，库内 hoodwale，Robinhood Chain 4,444，GTD 免费 / WL·Public 付费）23:00 CST = 15:00 UTC。** 官号原帖：14:31 CST「Hoodwale mint starts today. 3 PM UTC on OpenSea」（https://x.com/HoodwaleNFT/status/2130550978042880141）；21:17 CST「2 hours left. Every GTD and WL wallet is now live on OpenSea … 3 PM UTC」（https://x.com/HoodwaleNFT/status/2130653100189094110）。R2711 记录无官号确认故未通知；按 R2708 先例（官号原帖确认才通知）本轮通知。库内已有卡 hoodwale，不重复建卡；已在 schedule 记录官号确认的 mint 时间。
- 已通知不重复：HOODKIN 21:30（R2708）；Chainbitz ≈21:49（R2709）；KitzyClubz GTD 22:00（R2709）；DRACHENFLUG 22:00（R2709）；RATS 开盘 22:00（R2702）。
- 窗口外：CAPTIVEZ 23:45、Public Facing GTD 00:00、Glass Launchpad $GLASS 12-10 01:00 CST。

## silentAccounts

- ran: true（Tape/电路，GetXAPI user/search "TapeOut" 20 用户 + mentions 20 帖）
- seen/sentToReview/admitted/skipped: 32/0/0/32（filter 闸门；原始 GetXAPI 字段 userName 需归一化为 username 才能被闸门识别）

## followGraph

- ran: true（前置 21:17 CST 实际运行 follow_graph_scan.py，备份 _r2712_x/fg_last_result_2117.json，本轮未重跑）
- newSmartFollows: 2（@astro_nolan 聪明号 knowerofmarkets；@icannotlie22 聪明号 0xFelix）；newBigFollowers: 76（去重 69）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 21:37 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2712，added=[]）
- meta.round 2712；meta.newThisRound=[]；meta.round2712Added=[]；nev4 的 newThisRound/本轮新 已清；meta.ufCursorR2712 写入；meta.silentNext=GIWA；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: true（新的官号确认 ≤2h 窗口 Hoodwale 23:00 CST；无新收录）
- alert:
```
【早期打新雷达 R2712】
新收录：无。
≤2h 窗口（新，官号确认）：Hoodwale（@HoodwaleNFT，库内 hoodwale，Robinhood Chain 4,444，GTD 免费 / WL·Public 付费）23:00 CST（15:00 UTC）OpenSea 开 mint — 官号原帖 14:31 CST 与 21:17 CST「2 hours left … 3 PM UTC」确认，此前未通知。
已通知不重复：HOODKIN 21:30、Chainbitz ≈21:49、KitzyClubz/DRACHENFLUG/RATS 22:00。
面板：https://reboot7454.github.io/early-scout/
```

- pushSha: d09c0bc（数据 commit；RESULT 内 pushSha 于随后小提交补写）
