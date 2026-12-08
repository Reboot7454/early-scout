# RESULT R2657

- 时间：2026-12-09 01:23 CST（Asia/Shanghai）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: 338c74b
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）
- GetXAPI：25 次栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 user/search 1 + 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）；静号 user/search “TapeOut” 首次 429，重试成功。spendUsdEst ≈ $0.025，balance_total 39.297（开跑 39.322）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2656）；silentCap 2
- ufCursor: 2881 @Buzquitos → 2931 @MiamiNightsXYZ（50 号）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions Elysium；下一轮 mentionsNext=["LayerZero","DogeEVM","BTC"]，mentionsNextRest=["打新"]

## 新收录

- **Heimdall（$HEIM）** — @HeimdallFund — Elysium 生态栏 — https://x.com/HeimdallFund
  - 来源：GetXAPI mentionsRest Elysium，命中官号 12-08 21:34 CST “$HEIM is live on @Enter_Elysium”，Montra 发射，CA 0xe93566d6ae6c60972c8f2e41f59aa14caa93471e。
  - 独立复核：官网 heimdall.fund 与 /token HTTP 200，页面 3 处回链 x.com/HeimdallFund；Elysium 主网公共 RPC（chainId 99901）symbol=HEIM、totalSupply 1,000,000,000。
  - DS 首筛与复核均判 admit；focus:false；已追加到 UF 末尾。meta.newThisRound = ["heimdall"]。

观察但未收录：
- @trypilotlight（Pilotlight）：DS 首筛再列 admit；官网仍 402 DEPLOYMENT_DISABLED，R2654–R2656 已观察未收，无新证据；DS 复核判 watch，维持。
- @UlmaraeEly：官网 200 仍 token-soon；维持。
- @StarknetQuanta、@ParachuteHL、@acropolusagent、@Erinaaeth、@quantumguys、@dac_chain、@HoHoCoin_：本轮无新帖，维持。
- @pupil_nft：仅第三方列举；reject。
- @clanker_world：部署用户代币 Agent Stone，非自身发行；reject。

## 旧卡

- Hushkin：官方 FCFS 12-09 01:00 CST 已开始（01:00 CST “FCFS is now live… until 6 PM UTC”=02:00 CST）；01:10 CST 官帖供应削减至 1,323；R2653 已通知，不重推。
- The Ape Den：01:00 CST “FCFS is live”；R2642 已通知，不重推。
- Mutant Octopus：01:07 CST “Public live”，已开铸。
- The Eyes：00:00 CST “6 HOURS.” → 官方约 12-09 06:00 CST；01:15 CST “whitelist is closed”；不在 ≤2h。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## silentAccounts

- ran: true（GetXAPI Tape/电路 轮换：user/search “TapeOut” 20 用户 + mentions 20 帖）
- seen/sentToReview/admitted/skipped: 31/0/0/31

## notify

true — 真新收录 Heimdall（$HEIM，@HeimdallFund，Elysium 生态）。无新的、此前未通知的 ≤2h 官方窗口。

- docsSynced: true
- discordPeekDeferred: true（无浏览器）

## alert

```
【早期打新雷达 R2657】
本轮新收录 1 个：Heimdall（$HEIM），官推 @HeimdallFund（https://x.com/HeimdallFund），Elysium 生态栏。官号 12-08 21:34 CST 发帖 “$HEIM is live on @Enter_Elysium”，经 Montra 发射，CA 0xe93566d6ae6c60972c8f2e41f59aa14caa93471e；官网 heimdall.fund 200 且回链官推；链上 Elysium 主网（99901）核实 symbol=HEIM、总量 10 亿。定位为 AI agent 签名前交易校验的 guardian layer（Elysium + Robinhood Chain）。风险：市值约 $2.5k、持币 5 个，体量极小。
无新的、此前未通知的 ≤2h 官方窗口（Hushkin / The Ape Den FCFS 01:00 CST 已通知过；Mutant Octopus 已开 public；The Eyes 官方约 06:00 CST）。
https://reboot7454.github.io/early-scout/
```
