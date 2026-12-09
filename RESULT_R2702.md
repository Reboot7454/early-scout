# RESULT R2702

- 时间：2026-12-09 17:58 CST
- provider: getxapi（共享 X 开跑 x_budget：stored remaining 192 → mode tight / softCap 10 / minSpend 10；按规则立刻切付费 GetXAPI 按 ample 力度扫全栏。本轮未调用共享 X 连接器，xBlocked=false，不是审批拦截。）
- xBlocked: false
- xReads: 30（共享 0 + GetXAPI 30 成功信号读：UF 3、必盯 10、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3、其余 mentions 1、静号 2）＋关注图谱 60（GetXAPI following/followers）＋复核 user/info 3、user/tweets 3。advanced_search 遇 3 次 HTTP 429、1 次超时，退避后全部成功，无需拆分长 from: 查询。
- remainingBefore: 192（共享，stored）；remaining: 192（共享，本轮未用共享）；mode: tight（共享）→ GetXAPI ample
- softCap 10（共享 tight）/ minSpend 10；ample 力度目标 ≥18；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 38.049 → 收工 37.953，spendUsdEst≈0.096（含关注图谱约 60 次与 429/超时重试）
- ufCursor: 2096 @Seolintfun → 2146 @playluckyguard（50 号，2096-2145，末号 @coinductorai）
- laneReads: UF 3（50 号全覆盖）；必盯 10（薄栏 Watch 全读 227 号；与 UF 分片重复的 @Zer0_Machines @kangozro @SleeperDragons @tapemineworld @Chimi_Giwa 只在 UF 读一次）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 GIWA user-search 1 + mentions 1
- mentions 轮换：本轮薄栏 mentions DogeEVM / LayerZero / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet","Tape/电路","GIWA"]，mentionsNextRest=["GO盘"]
- 静号轮换：本轮 GIWA；下一轮 silentNext=DogeEVM
- kwDeferred: []

## 新收录

- **RATS（@RATSBNB）— 打新栏**：BNB Chain 税币（3% 买卖税：1% 营销 / 1% 开发 / 1% Fusion 回购空投给 BNB Chain 钱包），CheesePad 白名单预售。核心栏 GO盘 KW 读到官号 12-09 17:45 CST 帖「15 minutes to the $RATS presale」：预售 10:00 UTC = 18:00 CST 开启（白名单仅 18:00–18:05 CST 5 分钟），Launch 14:00 UTC = 22:00 CST；官号 12-06 帖：200 个白名单名额，白名单入场费 0.35 BNB + 预售买入 0.35 BNB。661 粉 / 9 帖，2026-12-06 06:47 CST 建号；官网 rats.finance 链接 x.com/RATSBNB（互证）。前轮 R2684–R2686 仅第三方喊单提及，列观察未收；本轮官号自述已核，DeepSeek 判 admit。focus=false，links.x=https://x.com/RATSBNB。
- 不收：@satsetchy（关注图谱聪明号新关注；已在 etchy 上 bonded 发币的 meme，早期窗口已过）；@quartzvault（抗量子 PoW L1，1 粉 / 3 帖，信息过少）；@Polgrapefun（Polygon meme 发射台，无 mint 窗口）；@hyperblocks_dev / @checkermaxis / @FomogramRadar（工具/基础设施）；@solgoplay / @golaxis（游戏）；@SYR0xyz（已在库 syro）。

## ≤2h 窗口

- **RATS（@RATSBNB）CheesePad 白名单预售 2026-12-09 18:00 CST 开启**（白名单 18:00–18:05 CST；预售至 20:00 CST），在本轮窗口 17:57–19:57 CST 内；开盘 Launch 22:00 CST 在窗口外。
- 已知不重复：KitzyClubz GTD 2026-12-09 22:00 CST；DRACHENFLUG mint 2026-12-09 22:00 CST；Glass Launchpad $GLASS 2026-12-10 01:00 CST。

## silentAccounts

- ran: true（GIWA，GetXAPI user/search "GIWA launch" 返回 1 个用户 @VordaLaunch（已在库）+ mentions 20 帖）
- seen/sentToReview/admitted/skipped: 1/0/0/1（mentions 多为 Ammora×GenLayer 钱包验证刷屏、Zayro 测试网永续、社区个人号）

## followGraph

- ran: true（17:47 CST，约 60 次 GetXAPI）
- newSmartFollows: 6（去重 6：@joshavata 个人、@satsetchy 已发币 meme、@EtchydotFun 已在库、@dbarobin 个人、@kaylumai / @leandirectory Solana 工具目录）；newBigFollowers: 89（去重 81，binance/robinhoodapp/ethereum/solana/ponsdotfamily/robinhoodcrypto）；admitted: 0
- 新增均为个人号/空壳/工具/游戏/已发币 meme，DeepSeek 判无收录。

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 17:56 CST

## 面板

- 期间远端无新提交（origin/main = a776939）。
- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2702，added=['ratsbnb']）
- discordPeekDeferred: false（Discord Peek 只作对照，本轮未读，不阻塞）
- meta.round 2702；meta.updatedAt 2026-12-09 17:56 CST；meta.newThisRound=["ratsbnb"]（已清 R2701 giwapunk 的卡面本轮新标记）

## notify

- notify: true（真新收录 RATS + ≤2h 预售窗口）
- alert:
```
【早期打新雷达 R2702】
新收录 1：RATS（@RATSBNB，打新栏）— BNB Chain 税币，CheesePad 白名单预售，官号自述 + 官网 rats.finance 互证。
≤2h 窗口：RATS 白名单预售 2026-12-09 18:00 CST 开启（白名单仅 18:00–18:05 CST），开盘 22:00 CST。
面板：https://reboot7454.github.io/early-scout/
```

- pushSha: 6091183（RESULT 内 pushSha 于随后小提交补写）
