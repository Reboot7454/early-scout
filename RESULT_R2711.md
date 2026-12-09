# RESULT R2711

- 时间：2026-12-09 21:14 CST
- provider: getxapi（共享 X 开跑 x_budget：stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按规则立刻切付费 GetXAPI 按 ample 力度扫全栏。本轮未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 34（共享 0 + GetXAPI 34 成功读：UF 3、必盯 14、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3、其余 mentions 1、静号 2）；另 uf0 25 号 user/tweets 逐号补读（7 个 404）、复核 10。UF/必盯批次 429×22、502×8、超时×5，退避后拆分成功。关注图谱本轮 20:51 CST 实际运行 70 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 37.129（R2710 收工）→ 收工 36.989；spendUsdEst≈0.140（含关注图谱 70 次）
- ufCursor: 2546 @torpor_sol → 2596 @paidtag_xyz（50 号，2546-2595，末号 @antstripe；片内无薄栏必盯重叠；必盯 = 薄栏 Watch 并集 232 号）
- laneReads: UF 3（50 号，uf0 拆 uf0a/uf0b）；必盯 14；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 Elysium user-search 1 + mentions 1
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["DogeEVM","LayerZero","BTC"]，mentionsNextRest=["Elysium"]
- 静号轮换：本轮 Elysium（"Elysium mint"，silent_accounts.py plan --round 2711 核对一致）；下一轮 silentNext=Tape/电路（"TapeOut"）
- UF 下一轮：2596 @paidtag_xyz
- kwDeferred: []

## 新收录

- **nev4 — NEV4（@nev4_xyz，Elysium 生态，focus=false）**：核心栏 Elysium 关键词读到官号 12-09 19:50 CST 帖「$NEV4 is prepare to launch on Montra, Elysium … In development … CA at launch, from this account only」；12-08 官帖「Launching on @Enter_Elysium December 9, 2026」。官网 nev4.xyz 200 与官推互证，页面 Token CA TBA。AI agent 任务花费上限托管（job budget escrow）。24 粉 / 3 帖，12-03 建号。
- 不收/watch：@FortunePTCL（关注图谱，12-09 20:22 CST 建号，0 粉/1 帖，无官网/合约/时间 → watch）；@elynode（GPU 积分，1 粉 → watch）；@XSeoulred（0 帖 → skip）；@astrow_xyz / @OrvynOS（已发币）；@ElySouls（R2700 已判不收）；@zpqtoken / @neuralesefun / @MagicNetPets（已知观察，无新证据）。

## ≤2h 窗口

- 本轮窗口 21:14–23:14 CST。新的（未通知过的）≤2h 窗口：无。
- Hoodwale（库内）第三方 mint 日历 15:00 UTC=23:00 CST 落入窗口，但仅第三方日历、本轮无官号原帖确认 → 按 R2708 先例不通知，继续观察。
- 已通知不重复：HOODKIN 21:30（R2708）；Chainbitz ≈21:49（R2709）；KitzyClubz GTD 22:00（R2709）；DRACHENFLUG 22:00（R2709）；RATS 开盘 22:00（R2702）。
- 窗口外：CAPTIVEZ 23:45、Public Facing GTD 00:00、Glass Launchpad $GLASS 12-10 01:00 CST。

## silentAccounts

- ran: true（Elysium，GetXAPI user/search "Elysium mint" 返回 20 个用户 + mentions 20 帖）
- seen/sentToReview/admitted/skipped: 20/1/0/20

## followGraph

- ran: true（本轮 20:51 CST 实际运行 follow_graph_scan.py，ok，errors 0，calls 70）
- newSmartFollows: 4（@Upnext_fomo 聪明号 Degen_Hardy；@alain 聪明号 paigubobi；@CoinbaseZH / @hvace_ 聪明号 0xFelix）；newBigFollowers: 93（去重 84）；admitted: 0
- DeepSeek 复核：@FortunePTCL watch，其余 skip。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 20:57 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2711，added=['nev4']）
- meta.round 2711；meta.newThisRound=["nev4"]；meta.round2711Added=["nev4"]；meta.ufCursorR2711 写入；meta.silentNext=Tape/电路；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]

## notify

- notify: true（真新收录 NEV4）
- alert:
```
【早期打新雷达 R2711】
新收录 1：NEV4（@nev4_xyz / nev4.xyz，Elysium 生态，focus=false）— 官号自述 12-09 在 Elysium 的 Montra 发射 $NEV4（AI agent 任务花费上限托管）；官网与官推互证，CA TBA。
≤2h 窗口：无新的（Hoodwale 23:00 CST 仅第三方日历、无官号确认，不通知；HOODKIN 21:30、Chainbitz ≈21:49、KitzyClubz/DRACHENFLUG/RATS 22:00 已通知过）。
面板：https://reboot7454.github.io/early-scout/
```

- pushSha: a3e0392（数据 commit；RESULT 内 pushSha 于随后小提交补写）
