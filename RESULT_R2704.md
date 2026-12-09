# RESULT R2704

- 时间：2026-12-09 18:35 CST
- provider: getxapi（共享 X 开跑 x_budget：stored remaining 192 → mode tight / softCap 10 / minSpend 10；按规则立刻切付费 GetXAPI 按 ample 力度扫全栏。本轮未调用共享 X 连接器，xBlocked=false，不是审批拦截。）
- xBlocked: false
- xReads: 30（共享 0 + GetXAPI 30 成功信号读：UF 3、必盯 10、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3、其余 mentions 1、静号 2）＋复核 user/tweets 4（@horos_elysium / @EnterColossum / @Pairdfamily / @ZeroKnownHQ）。关注图谱本轮实际运行 70 次。advanced_search 1 次 HTTP 429（kwthin Tape/电路），退避 5s 后成功。
- remainingBefore: 192（共享，stored）；remaining: 192（共享，本轮未用共享）；mode: tight（共享）→ GetXAPI ample
- softCap 10（共享 tight）/ minSpend 10；ample 力度；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 37.86 → 收工 37.756，spendUsdEst≈0.104（含关注图谱 70 次）
- ufCursor: 2196 @solvyren → 2246 @useforager（50 号，2196-2245，末号 @engramnlab；片内 @0padtrade 同时在薄栏必盯，只在 UF 读一次）
- laneReads: UF 3（50 号）；必盯 10（薄栏 Watch 并集 232 号去掉 UF 重叠 @0padtrade = 231 号）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 BTC user-search 1 + mentions 1
- mentions 轮换：本轮薄栏 mentions DogeEVM / LayerZero / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet","Tape/电路","GIWA"]，mentionsNextRest=["GO盘"]
- 静号轮换：本轮 BTC（"Ordinals mint"）；下一轮 silentNext=Starknet
- kwDeferred: []

## 新收录

- 无。
- 不收：@horos_elysium（Elysium 借贷协议，基础设施，仅 Coming soon）；@EnterColossum（隐私 AI 工作区，代币已在 Montra 池）；@Pairdfamily（Elysium 配对交易代币，12-09 上线）；@ZeroKnownHQ（$ZKN 已在 Robinhood Chain 上线，验证工具）；关注图谱聪明号新关注 @exoticdotxyz（股票敞口）、@ownflowfi（支付）、@thyristrade / @manyworlds_ex（永续）；大号新粉丝 @kotakoworld（个人/keeper 号）及其余个人/空号/已发 meme。

## ≤2h 窗口

- 无新的 ≤2h 窗口（本轮窗口 18:35–20:35 CST）。
- 库内 @0xBoskoo 12-09 18:25 CST「Bosko Whitelist Claim Now Open」：白名单领取开放，未给 mint/开盘时间，不算 mint/open 窗口。
- 已知不重复：KitzyClubz GTD 22:00 CST；DRACHENFLUG mint 22:00 CST；RATS 开盘 22:00 CST；Glass Launchpad $GLASS 2026-12-10 01:00 CST。

## silentAccounts

- ran: true（BTC，GetXAPI user/search "Ordinals mint" 返回 20 个用户 + mentions 20 帖）
- seen/sentToReview/admitted/skipped: 20/0/0/20（全为 2022–2023 年 Ordinals 老合集：BodegaBlocksNFT、OrdinalMask、OrdinalPanda 等）

## followGraph

- ran: true（本轮 18:27 CST 实际运行 python3 scripts/follow_graph_scan.py，与 follow_graph/snapshot.json 比对；新增来源 opensea / layerzero_core / bagkonanft / kido201196 已有基线，未整表当新）
- newSmartFollows: 4（@exoticdotxyz、@ownflowfi、@thyristrade、@manyworlds_ex，均 @TheVoldron 新关注）；newBigFollowers: 56（去重 49；binance 26、ethereum 14、solana 9、robinhoodcrypto 4、robinhoodapp 2、opensea 1）；admitted: 0
- DeepSeek 复核：全部 skip。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 18:32 CST

## 面板

- 开跑时远端新增 d5250b7（follow-graph: add opensea, layerzero_core, bagkonanft, kido201196，18:26 CST 其他流程提交，非雷达轮次），已在本地 main。
- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2704）
- meta.round 2704；meta.newThisRound=[]（已清 R2703 slips_nft 的卡面本轮新标记）

## notify

- notify: false（无真新收录、无新 ≤2h 窗口、推送见下）
- alert: （空）

- pushSha: d5b77df（RESULT 内 pushSha 于随后小提交补写）
