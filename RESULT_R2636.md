# RESULT R2636

- 时间：2026-12-08 18:07 CST（Asia/Shanghai）
- provider: shared-x
- xBlocked: false（共享 X 本轮 19 次调用全部成功，没有被审批/Auto-review 拦截）
- GetXAPI: 未使用（共享 remaining 未读到 0）
- xReads: 19（UF 2 + 必盯/薄栏 Watch 第 1 段 1 + 薄栏 Watch 第 2 段 1 + 厚表分片 1 + 薄栏独立 KW 6 + 静号 mentions 1 + kwCore 3 + 薄栏 mentions 3 + 其余 mentions 1）
- remainingBefore: 约 420（首个 UF 调用后旁注 419/1000；R2635 结束 450，两轮之间其他使用约 30）
- remaining: 401（最后一次 mentionsRest 台子/Meme 后旁注 401/1000）
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2（实际用 1；共享连接器无 search_users）
- eveningReserve: 80（未改）
- ufCursor: 1911 @LaunchOnPangea → 1961 @PandalZero（48 号，uf1+uf2；1914 aone_agent、1958 Duckslife9 历史 NF 跳过）
- fatCursors: agentPad 27→34 @agentsea_fun；bnAgent 337→343 @zappunft；elysium 246→252 @MINTCONDlTION；freeMint 458→470 @Mori_robinhood（458–462、464 与本轮 UF 分片重复，463 Duckslife9 NF）
- dsFallback: true（开跑再试 scripts/deepseek_chat.py 仍 401 Authentication Fails，密钥无效；本地短兜底筛选）
- docsSynced: true
- pushSha: c1c2132
- discordPeekDeferred: true（无浏览器；沿用此前）
- kwDeferred: false（六条薄栏独立 KW 都跑了；kwCore=3 = 打新 + Elysium + GO盘）

## 新收录

- **Quantum Clowns**（@QuantumClowns，栏位 打新 / BTC Quantum Ordinals）：官号 2026-12-08 02:57 CST 建号，约 79 粉、1 帖；官帖 17:46 CST “THE CLOWN SHOW IS OPENING ITS DOORS! SUPPLY: 5,000 / PRICE: FREE MINT / BLOCKCHAIN: QUANTUM ORDINALS / LIKE + RT AND DROP YOUR TAPROOT ADDRESS BELOW FOR WL”（https://x.com/QuantumClowns/status/2130237631619305833）。极早期 + 官帖明确免费铸与 WL，可操作；无官网、未给开铸钟点，不是 ≤2h。普通新卡，focus=false，links.x 已写。

观察但未收录（本地兜底判断）：
- @Sigillofun（$SIGL live on Elysium，CA 0x6176…5a13）：已发币工具，无 mint 窗，继续观察。
- @exyronhq：回复 Enter_Elysium / 发文章，交易情报终端，无 mint/发射窗，不收。
- @DepthGrid、@playetch、@leptonpad / @qpadstarknet：本轮查询未返回其官帖，无新证据，继续观察。
- @RolockProtocol（RoLock，Elysium Uniswap v4 Launchpad & Locker，app.rolock.fun 200）：主网已上线的发射台/锁仓工具，非早期 mint，不收。
- @Launchonzero（“The next big launchpad for LayerZero”，bio 带 pump CA）：仅自称，证据不足，不收。
- @elysgroveworld（Elysgrove 互动栖息地，0 粉，“下一条公告才是正式上线”）：未上线，不收。
- @GAMA_GIWA：已在库（gama-giwa），测试网活动。

## 旧卡

- Yorukai：已开。官号 @Yorukai_art 18:00:08 CST 帖 “YORUKAI MINT IS OFFICIALLY LIVE!”，附 OpenSea（https://x.com/Yorukai_art/status/2130241007212020188）。R2634 已首次通知 ≤2h，同窗不重推。
- hushkin：已开（17:00 CST OpenSea mint page LIVE，付费）。
- quantum-koala：WL 12-09 05:00 CST，Public 12-09 07:00 CST。
- District 49：游戏/2.0 内容；preview-status 仍 mintEnabled=false。已通知，不重推。
- QuantomGrid：config minted=476（R2635 468），live 含 public。已通知，不重推。
- The Eyes：第三方报 12-08 22:00 UTC = 12-09 06:00 CST，非官帖，不在 ≤2h。
- Ape Den：第三方日历 Team 15:00 / GTD 15:30 / FCFS 17:00 UTC = 23:00 CST 起，不在 ≤2h。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## laneReads

- userFollowWatch: true（uf1+uf2，分片 1911–1960）
- mustLe2h: true（thin1：≤2h 旧卡 Yorukai/hushkin/quantum-koala/District49 + 各薄栏头部）
- thinWatch: 第 1 段 + 第 2 段（thin1 + thin2，共 50 号；thin2 被 @Ord_Dropz 二级成交占满 24/25）
- 厚表：fat1 一条独立 from:（四表轮转取样 25 号，未与薄栏合并）；四表均前进
- kwThin LayerZero 23 / Tape/电路 25 / GIWA 25 / DogeEVM 2 / BTC 25 / Starknet 1：六栏都跑了
- kwCore 打新 24 / Elysium 25 / GO盘 24（噪音多）：含打新
- mentionsThin：Tape/电路 8 / DogeEVM 7 / LayerZero 25
- mentionsRest：台子/Meme 0 帖

## silentAccounts

- ran: true（仅 mentions）
- seen/sentToReview/admitted/skipped: 26 / 0 / 0 / 26
- 轮换：按 silent_accounts.py plan --round 2636 跑 GIWA（index 7）；meta.silentRotation 旧记「下一轮 BTC」与 plan 不一致，照 plan。下一轮按 plan（2637）DogeEVM（index 8）。

## notify

true — 真新收录 Quantum Clowns。


## 补记：监控 bug 修复

- 新收录 quantum-clowns（@QuantumClowns）此前不在任何 Watch。已补入 meta.userFollowWatch.accounts + candidateIds 与 meta.quantumSeriesWatch.accounts + candidateIds，后续软刷会盯到。
