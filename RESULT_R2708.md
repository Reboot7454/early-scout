# RESULT R2708

- 时间：2026-12-09 19:45 CST
- provider: getxapi（共享 X 开跑 x_budget：stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按规则立刻切付费 GetXAPI 按 ample 力度扫全栏。本轮未调用共享 X 连接器，xBlocked=false。）
- xBlocked: false
- xReads: 36（共享 0 + GetXAPI 36：UF 3、必盯 10、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3、其余 mentions 1、静号 2、复核 user/tweets 6）。关注图谱本轮未重跑（用 19:37 误触发结果）。无 429。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 37.383 → 收工 37.347，spendUsdEst≈0.036
- ufCursor: 2396 @femeoraApp → 2446 @FOMO4NFT（50 号，2396-2445，末号 @famulusai；片内 @secretwiz_rgb / @OneshotExchange / @CheomaYield_xyz 同时在薄栏必盯，只在 UF 读一次；必盯 = 薄栏 Watch 并集 232 − 3 = 229 号）
- laneReads: UF 3（50 号）；必盯 10（must5 成功返回 0 帖）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 台子/Meme user-search 1 + mentions 1
- mentions 轮换：本轮薄栏 mentions DogeEVM / LayerZero / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet","Tape/电路","GIWA"]，mentionsNextRest=["GO盘"]
- 静号轮换：本轮 台子/Meme（"launchpad"，silent_accounts.py plan --round 2708 核对一致）；下一轮 silentNext=GO盘（"GO launch"）。meta.silentNext 旧值 "BTC" 已对齐为 GO盘
- UF 下一轮：2446 @FOMO4NFT
- kwDeferred: []

## 新收录

- 无。
- 不收：关注图谱 @qwantanetwork Qwanta（聪明号 Alphaseeker21 新关注；帖带 Solana CA，已提交 Jupiter 验证 → 已发币，L2 基建）；@qedemnetwork Qedem（量子安全 EVM 链，公测 2027-01-01，基建）；@Slatehoodxyz（AI agent 钱包/签名工具）；@tryEventpad / @SnoopPadSol（仅 1 帖 / 0 帖，太薄 → watch）；静号 launchpad 搜索 20 用户均为老牌发射台；@T0dotfun（库内）、@MagicNetPets / @Quantum_koala01（前轮已判不收）。

## ≤2h 窗口

- **HOODKIN（@TheHOODKIN，Robinhood Chain NFT，2,500 份，OpenSea）免费 mint 2026-12-09 21:30 CST（13:30 UTC）**，在本轮窗口 19:38–21:38 CST 内。
  - 时间可靠性：官号原帖 16:58 CST「Final Checker is LIVE 🚨 … Free Mint Today at 1:30 PM UTC」；第三方日历 @KaeserProsper 写「Time: 13:30 UTC」。
  - 之前是否通知过：未通知。R2697/R2698 只记为「已知稍后窗口 / 观察未收」（当时未见官号自身帖），R2707 记「刚出窗口」；R2697–R2707 均未因 HOODKIN 置 notify=true。
  - → 新的 ≤2h 窗口，notify=true。建卡仍不收（Robinhood NFT free mint，前轮未收）。
- 库内 @Chainbitz 18:49 CST「we mint our season Zero pass in 3hours time」≈21:49 CST，在窗口外。
- 已知不重复：KitzyClubz GTD 22:00 CST；DRACHENFLUG mint 22:00 CST；RATS 开盘 22:00 CST；Glass Launchpad $GLASS 2026-12-10 01:00 CST。

## silentAccounts

- ran: true（台子/Meme，GetXAPI user/search "launchpad" 返回 20 个用户 + mentions 13 帖）
- seen/sentToReview/admitted/skipped: 20/0/0/20（老牌发射台/无关号；mentions 为旧话题）

## followGraph

- ran: true（采用 19:37–19:38 CST 误触发的 follow_graph/last_result.json；本轮未重跑，未覆盖）
- newSmartFollows: 1（@qwantanetwork，聪明号 Alphaseeker21）；newBigFollowers: 59（binance 28、solana 10、ethereum 9、robinhoodapp 5、robinhoodcrypto 3、opensea 3、layerzero_core 1）；admitted: 0
- DeepSeek 复核：全部 skip。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 19:45 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2708）
- meta.round 2708；meta.newThisRound=[]；meta.round2708Added=[]；meta.ufCursorR2708 写入；meta.silentNext=GO盘；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: true（新的 ≤2h 窗口 HOODKIN 21:30 CST）
- alert:
```
【早期打新雷达 R2708】
≤2h 窗口：HOODKIN（@TheHOODKIN，Robinhood Chain NFT，2,500 份，OpenSea）免费 mint 今天 21:30 CST（13:30 UTC）。官号原帖 16:58 CST「Final Checker is LIVE … Free Mint Today at 1:30 PM UTC」确认；之前几轮只是第三方日历列出、未通知过。
新收录：无。
面板：https://reboot7454.github.io/early-scout/
```

- pushSha: 64db0bf（RESULT 内 pushSha 于随后小提交补写）
