# RESULT R2701

- 时间：2026-12-09 17:40 CST
- provider: getxapi（共享 X 开跑 x_budget：stored remaining 192 → mode tight / softCap 10 / minSpend 10；按规则立刻切付费 GetXAPI 按 ample 力度扫全栏。本轮未调用共享 X 连接器，xBlocked=false，不是审批拦截。）
- xBlocked: false
- xReads: 32（共享 0 + GetXAPI 32 成功信号读：UF 3、必盯 12、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3、其余 mentions 1、静号 2）＋关注图谱 60（GetXAPI following/followers）＋复核 user/info 6、user/tweets 3。GetXAPI advanced_search 对 3 条长 from: 查询（uf1、must6、must7）连续 HTTP 429，拆成两半后全部成功；另有多次 429 重试，未计成功读。
- remainingBefore: 192（共享，stored）；remaining: 192（共享，本轮未用共享）；mode: tight（共享）→ GetXAPI ample
- softCap 10（共享 tight）/ minSpend 10；ample 力度目标 ≥18；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 38.282 → 收工 38.159，spendUsdEst≈0.123（含关注图谱约 60 次）
- ufCursor: 2046 @clariontrade → 2096 @Seolintfun（50 号，2046-2095，末号 @FryPigeonn）
- laneReads: UF 3（50 号全覆盖）；必盯 12（薄栏 Watch 全读 229 号，含 Discord 补漏新加的 @Zer0LaunchPad）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet；Starknet 返回帖偏旧）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 Tape/电路 user-search 1 + mentions 1
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["DogeEVM","LayerZero","BTC"]，mentionsNextRest=["Elysium"]
- 静号轮换：本轮 Tape/电路；下一轮 silentNext=GIWA
- kwDeferred: []

## 新收录

- **GIWAPUNK（@giwapunk）— GIWA 栏**：GIWA 链 5,000 个 24×24 1-bit 像素朋克，4,450 免费铸只付 gas；官号自述 11-25 在 GIWA 测试网跑通全套 mint（115 项检查 0 失败），官网 giwapunk.xyz 与官推互证、写明尚未开铸，等 GIWA 主网开放开铸。与库内 punk-on-giwa「Giwa Punk」@PunkOnGiwa 是不同账号。前轮 R2667/R2669/R2675 仅第三方提及时未收；本轮读到官号自述后 DeepSeek 判 admit。focus=false，links.x=https://x.com/giwapunk。
- 不收：@qpadstarknet（$QPAD 12-07 已 LIVE，发射台已上线）；@leptonpad（仅第三方称 12/12 上线）；@Baro_Quest / @ForeDex_Global / @ZKProofport（GIWA 数据/监测/ZK 基础设施，非打新）；@SafeZone（无官号）。

## ≤2h 窗口

- 无（本轮窗口 17:15–19:15 CST）。
- 已知：@drachenfly DRACHENFLUG mint 2026-12-09 22:00 CST；FCFS 申请 18:00 CST 截止（申请截止，不是 mint/开盘，不按 ≤2h 通知）；KitzyClubz GTD 2026-12-09 22:00 CST；Glass Launchpad $GLASS 2026-12-10 01:00 CST。均在窗口外。

## silentAccounts

- ran: true（Tape/电路，GetXAPI user/search "TapeOut" 20 用户 + mentions 1）
- seen/sentToReview/admitted/skipped: 20/0/0/20（5 个已在库：TapeOutWorld、TapeOutCF、tapeoutmarket_x、ZeroTapeOut、TapeOutScan；其余为社区个人号、Tiny Tapeout 芯片项目、仿号）

## followGraph

- ran: true（17:16 CST，约 60 次 GetXAPI）
- newSmartFollows: 0；newBigFollowers: 30（去重 26，binance/solana/ethereum/robinhoodapp/ponsdotfamily）；admitted: 0
- 0xIT4I 底稿仍 159（上轮 partialBaselineFill 50 个本轮未再出现为新增）；聪明号各源无新增。新粉丝均为个人号/空壳/非打新（Tailfee、Algor Terminal 为基础设施）。

## 软债

- canton.network 200；glazecorp.io 429（Vercel Security Checkpoint）；playground.token.works 200 → lastChecked 2026-12-09 17:36 CST

## 面板

- 期间远端新增 e395f64「Discord alpha-3 backfill +12 cards，round stays R2700」，已保留这 12 张卡。
- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2701，含 giwapunk）
- discordPeekDeferred: false（本轮未重读 Discord；meta.discordAlphaPeek loginOk，17:31 补漏已推）

## notify

- notify: true
- alert:
```
【早期打新雷达 R2701】
新收录 1：GIWAPUNK（@giwapunk，GIWA 栏）— GIWA 链 5,000 个 1-bit 像素朋克，4,450 免费铸，测试网全流程已跑通，等 GIWA 主网开放开铸。
≤2h 窗口：无。
面板：https://reboot7454.github.io/early-scout/
```

- pushSha: 2519896（RESULT 内 pushSha 于随后小提交补写）
