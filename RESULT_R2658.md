# RESULT R2658

- 时间：2026-12-09 01:41 CST（Asia/Shanghai）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: afd56a4
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）
- GetXAPI：25 次栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 user/search 1 + 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）；静号 user/search “GIWA launch” 主批次 429×5 延后，单独重试成功（1 用户）。spendUsdEst ≈ $0.025，balance_total 39.272（开跑 39.297）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2657）；silentCap 2
- ufCursor: 2931 @MiamiNightsXYZ → 2981 @TheMazeOS（50 号）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions 打新；下一轮 mentionsNext=["Starknet","Tape/电路","GIWA"]，mentionsNextRest=["挖矿"]

## 新收录

- **Integral** — @integral_fi — Elysium 生态栏 — https://x.com/integral_fi
  - 来源：GetXAPI kwCore Elysium，命中官号 12-09 01:26 CST “Integral tech has landed on @Enter_Elysium. Create a multipool for your index or token…”；bio “The multipool factory for @Enter_Elysium”。
  - 独立复核：官网 tradeintegr.al HTTP 200，标题 “Integral — The multipool launchpad”，2 处回链 x.com/integral_fi；前端部署清单 production / Elysium / testnet false / chainId 99901 / startBlock 20030927（= 2026-12-08 19:49 CST）；Elysium 主网 RPC eth_getCode：factory 0x2f827C18aa3DaFF21CCdfc626CB944eAf0418997（ERC1967 代理）、hook 0xECf4C03a38c1EfA6423f926FCD67e6a13020a0cC、locker、registry、tokenDeployer 均有代码。
  - DS 首筛与复核均判 admit；focus:false；已追加到 UF 末尾。meta.newThisRound = ["integral"]（上一轮 heimdall 已清）。

观察但未收录：
- @daccfinance（DeFi Accelerator）：新出现；官网写 “$DACC CA: to be announced”、“accelerator contract goes live next”；账号 12-09 开号、30 粉；DS 首筛与复核 watch。
- @elysiumcityio（Elysium City）：官帖称 $ECITY 已在 Montra 上线，官网 /ecity 仍 “Launching soon”，1 粉；watch。
- @trypilotlight：官网仍 402；维持。
- @UlmaraeEly：官网仍 token-soon；维持。
- @StarknetQuanta、@ParachuteHL、@acropolusagent、@Erinaaeth、@quantumguys、@dac_chain、@HoHoCoin_：无新证据，维持。
- @pupil_nft、@clanker_world、@giwapunk、@QuBnbShibas、@Proof_Of_Grind：reject（见 ROUND2658_RESULT.json）。

## 旧卡

- Hushkin：官方 FCFS 12-09 01:00 CST 已开始（至 02:00 CST）；01:10 CST 供应削减至 1,323；R2653 已通知，不重推。
- The Ape Den：FCFS 01:00 CST；R2642 已通知，不重推。
- Mutant Octopus：01:07 CST “Public live”，已开铸。
- The Eyes：00:00 CST “6 HOURS.” → 官方约 12-09 06:00 CST；01:15 CST “whitelist is closed”；不在 ≤2h。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## silentAccounts

- ran: true（GetXAPI GIWA 轮换：user/search “GIWA launch” 主批次 429 延后、重试成功 1 用户 + mentions 20 帖）
- seen/sentToReview/admitted/skipped: 19/0/0/19

## notify

true — 真新收录 Integral（@integral_fi，Elysium 生态）。无新的、此前未通知的 ≤2h 官方窗口。

- docsSynced: true
- discordPeekDeferred: true（无浏览器）

## alert

```
【早期打新雷达 R2658】
本轮新收录 1 个：Integral，官推 @integral_fi（https://x.com/integral_fi），Elysium 生态栏。官号 12-09 01:26 CST 发帖 “Integral tech has landed on @Enter_Elysium”；官网 tradeintegr.al 200 且回链官推，前端部署清单为 Elysium 主网（chainId 99901，startBlock 20030927 = 12-08 19:49 CST），链上 factory/hook/locker/registry/tokenDeployer 均有代码。定位为 Elysium 上的无需许可多池指数工厂：一个 index 代币可同时对 1–5 个资产建 Uniswap v4 池，1% 手续费。风险：官网 Explore 暂无指数（No indexes found），官推 83 粉。
无新的、此前未通知的 ≤2h 官方窗口（Hushkin / The Ape Den FCFS 01:00 CST 已通知过；Mutant Octopus 已开 public；The Eyes 官方约 06:00 CST）。
https://reboot7454.github.io/early-scout/
```
