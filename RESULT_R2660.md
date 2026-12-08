# RESULT R2660

- 时间：2026-12-09 02:28 CST
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: 98ccee9
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）
- GetXAPI：25 个栏位计划中 24 次成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）；静号 user/search “Ordinals mint” 主轮 + 3 次单独重试均 HTTP 429 → deferred。spendUsdEst ≈ $0.024，balance_total 39.223（开跑 39.247）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2659）；silentCap 2
- ufCursor: 0 @RAF_BTC → 50 @PlayMooLand（50 号；新收录 @cosmine_xyz、@DeadOrdinals 追加到 UF 末尾，UF_LEN 3034）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions 台子/Meme；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]

## 新收录

- **Cosmine（$COSM）** — @cosmine_xyz — Elysium 生态栏 — https://x.com/cosmine_xyz
  - 来源：GetXAPI kwCore Elysium，命中官号 12-09 02:02 CST “$COSM is live on Elysium CA: 0x6194f38e3bc208f8ce3327e0bc0ec66ef6eda821 Launched on @MontraXYZ … COSM is the reward token of Cosmine, the on-chain asteroid mining game”。
  - 独立复核：官网 cosmine.xyz HTTP 200，标题 “Cosmine | On-Chain Asteroid Mining on Elysium”，链接 x.com/cosmine_xyz；Montra 代币页 200，元数据 twitter=x.com/cosmine_xyz、website=cosmine.xyz；Elysium 主网（99901）RPC：CA 为 EIP-1167 最小代理，symbol=COSM、name=COSMINE、totalSupply 10 亿。官网静态页 Token details 仍写 “Contract Not launched yet”（未更新）。
  - DS 首筛与 DS 复核均判 admit；focus:false；已追加到 UF 末尾。
- **Dead Ordinals – CABITULATION** — @DeadOrdinals — 打新 / BTC 栏 — https://x.com/DeadOrdinals
  - 来源：GetXAPI kwThin BTC，命中官号 12-08 23:30 CST “CABITULATION DEMO+WL December 27 / MINT January 3” 与 12-09 02:00 CST “Free demo Dec 27. Mint Jan 3.”。
  - 独立复核：dead.global HTTP 200（“The Dead Ordinals Archive on Bitcoin”，7 个系列 4,026 件）链接 x.com/DeadOrdinals；cabitulation.xyz HTTP 200 “MINT JANUARY 3RD” 链接 x.com/deadordinals。
  - 前轮：R2652/R2656 观察未收（“预告 Ordinals mint，无独立官号与明确时间”）；本轮官方明确日期 + 官网回链为新证据。DS 首筛与 DS 复核均判 admit；focus:false；已追加到 UF 末尾。
  - meta.newThisRound = ["cosmine","deadorinals"]（上一轮 qdaycheck 已清）。

观察但未收录：
- @trypilotlight：官网 pilotlight.fun 仍 HTTP 402 DEPLOYMENT_DISABLED，无法核官网回链；无新证据；维持
- @daccfinance：官网 dacc.pw 仍 “$DACC CA: to be announced”；DS 首筛/复核 watch，维持
- @elysiumcityio：官网 /ecity 本轮 curl 429（Vercel Security Checkpoint），未能复核；无新证据，维持
- @UlmaraeEly：官网 ulmarae.xyz 200 仍 token-soon；维持
- @LexiumElysium：库内旧卡；00:43 CST “The $LXM Token is coming!”，fair launch 全部供应进 Montra 池，但无具体日期；DS 复核 watch
- @abliondotai：仅第三方（me8_x1782）与 ElysiumDaily 互关点名，无官号发行信息；维持
- @giwapunk / @leptonpad / @qpadstarknet / @clanker_world：无新证据；维持
- @looplabsmeme / @TecnoCoin / @ratsonchain / @harmwork_ / @Ordcraft_World / @GenLayer / @AiDevsdotfun / @ZeroKnownHQ / @Canopix_xyz / @0nefarmer / @RetiumChain：DS 首筛 watch：第三方提及、无日期/价格或非自身发行；维持

## 旧卡

- Hushkin：官号 02:00 CST “Public mint is live”；FCFS 01:00 CST R2653 已通知，不重推。
- The Ape Den：官号 02:06 CST “SOLD OUT!”；R2642 已通知，不重推。
- Mutant Octopus：01:07 CST “Public live”，已开铸。
- The Eyes：00:00 CST “6 HOURS.” → 官方约 12-09 06:00 CST；不在 ≤2h。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## silentAccounts

- ran: true（GetXAPI BTC 轮换：mentions 1 次成功 20 帖；user/search “Ordinals mint” 主轮 + 3 次重试均 429，deferred）
- seen/sentToReview/admitted/skipped: 42/0/0/42（仅 mentions）

## notify

true — 真新收录 2 个（Cosmine、Dead Ordinals – CABITULATION）。无新的、此前未通知的 ≤2h 官方窗口。

- docsSynced: true
- discordPeekDeferred: true（无浏览器）

## alert

```
【早期打新雷达 R2660】
本轮新收录 2 个：
1) Cosmine（$COSM），官推 @cosmine_xyz（https://x.com/cosmine_xyz），Elysium 生态栏。Elysium 上的链上小行星挖矿游戏；官号 12-09 02:02 CST 发帖 “$COSM is live on Elysium”，公布合约 0x6194f38e3bc208f8ce3327e0bc0ec66ef6eda821（经 Montra 发射）。官网 cosmine.xyz 200 且回链官推；Elysium 主网链上该 CA 为 EIP-1167 代理，symbol=COSM、总量 10 亿。风险：官推 16 粉，官网静态页仍写 “Contract Not launched yet”。
2) Dead Ordinals – CABITULATION，官推 @DeadOrdinals（https://x.com/DeadOrdinals），打新/BTC 栏。官号 12-08 23:30 CST 与 12-09 02:00 CST 公布：12-27 免费 Demo + WL，2027-01-03 正式 mint，ordinal 即游戏可玩角色。dead.global 与 cabitulation.xyz 200 且回链官推。R2652/R2656 曾观察未收（当时无明确时间），本轮有新证据。
无新的、此前未通知的 ≤2h 官方窗口（Hushkin 02:00 CST 已开 public、The Ape Den 02:06 CST SOLD OUT，均已通知过；The Eyes 官方约 06:00 CST）。
https://reboot7454.github.io/early-scout/
```
