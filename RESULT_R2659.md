# RESULT R2659

- 时间：2026-12-09 01:58 CST
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: 93084f8
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）
- GetXAPI：25 次栏位读全部一次成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 user/search 1 + 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1），无 429/503。spendUsdEst ≈ $0.025，balance_total 39.247（开跑 39.272）
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径，同 R2658）；silentCap 2
- ufCursor: 2981 @TheMazeOS → 0 @RAF_BTC（50 号，wrap 回起点；新收录 @QDayCheck 追加到 UF 末尾）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions 挖矿；下一轮 mentionsNext=["LayerZero","DogeEVM","BTC"]，mentionsNextRest=["台子/Meme"]

## 新收录

- **Q-Day** — @QDayCheck — 台子/Meme 栏 — https://x.com/QDayCheck
  - 来源：GetXAPI kwCore GO盘，命中官号 12-09 01:47 CST “the Q-Day launchpad — launch on http://pump.fun and lock the rug out before it starts: → your first buy goes straight into a vault (90-day time lock or a quantum-safe key)…”；bio “Quantum-safe vault and launchpad live now. Built on @solana”。
  - 独立复核：官网 qdaycheck.app HTTP 200，标题 “Q-Day · Is your wallet ready?”，链接 x.com/QDayCheck；pump.fun 代币元数据 twitter=x.com/QDayCheck、website=qdaycheck.app；Solana 公共 RPC：mint 2677SgbLZyDm9U7Z46FkGK9ccMDHDx6WTZPhbRSVpump 为 Token-2022，metadata name=Q-Day、symbol=QDAY。
  - DS 首筛列 watch，独立复核后 DS 思考开启复核判 finalAdmit；focus:false；已追加到 UF 末尾。meta.newThisRound = ["qdaycheck"]（上一轮 integral 已清）。

观察但未收录：
- @trypilotlight（Pilotlight）：DS 首筛列 admit，但官网仍 402 DEPLOYMENT_DISABLED，无法核回链；R2654–R2658 已观察，无新证据；DS 复核 watch，维持。
- @daccfinance：官网仍 “$DACC CA: to be announced”；维持。
- @elysiumcityio：官网 /ecity 仍 “Launching soon”；维持。
- @UlmaraeEly：官网仍 token-soon；维持。
- ElysiumDaily 互关列表点名的 @ArcaIndex / @Obelisk_Vault / @Driftless_trade / @motiondotxyz / @abliondotai / @Monara_Bank / @elytreeagent / @perponascend：无发行/合约/时间信息；watch。
- @Lenium_Capital：Friday 11 PM ET = 12-12 周六 12:00 CST，不在 ≤2h。
- @giwapunk、@leptonpad、@qpadstarknet、@clanker_world：维持。

## 旧卡

- Hushkin：官方 FCFS 12-09 01:00 CST 已开始（至 02:00 CST）；R2653 已通知，不重推。
- The Ape Den：FCFS 01:00 CST；R2642 已通知，不重推。
- Mutant Octopus：01:07 CST “Public live”，已开铸。
- The Eyes：00:00 CST “6 HOURS.” → 官方约 12-09 06:00 CST；不在 ≤2h。
- Canton 200 / Glaze 429 / TokenWorks 200：lastChecked 已刷新。

## silentAccounts

- ran: true（GetXAPI DogeEVM 轮换：user/search “DogeEVM” 一次成功 2 用户（均无关）+ mentions 20 帖）
- seen/sentToReview/admitted/skipped: 37/0/0/37

## notify

true — 真新收录 Q-Day（@QDayCheck，台子/Meme）。无新的、此前未通知的 ≤2h 官方窗口。

- docsSynced: true
- discordPeekDeferred: true（无浏览器）

## alert

```
【早期打新雷达 R2659】
本轮新收录 1 个：Q-Day（$QDAY），官推 @QDayCheck（https://x.com/QDayCheck），台子/Meme 栏。官号 12-09 01:47 CST 发帖 “the Q-Day launchpad”，主打在 pump.fun 发射时把创建者首笔买入锁进金库（90 天时间锁或量子安全密钥）；官网 qdaycheck.app 200 且回链官推，Solana 链上 Token-2022 mint 2677SgbLZyDm9U7Z46FkGK9ccMDHDx6WTZPhbRSVpump（symbol=QDAY）。风险：官推 15 粉，机制未审计。
无新的、此前未通知的 ≤2h 官方窗口（Hushkin / The Ape Den FCFS 01:00 CST 已通知过；Mutant Octopus 已开 public；The Eyes 官方约 06:00 CST）。
https://reboot7454.github.io/early-scout/
```
