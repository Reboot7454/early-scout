# RESULT R2671

- 时间：2026-12-09 06:05 CST（触发 2026-12-09 05:51 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: f76460e
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：25/25 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 BTC user/search 1（首轮 429，重试一次成功，20 用户）+ 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 4 次 user/tweets（@TheEyesBTC、@Quantum_koala01、@JangdokFi、@Quantummapx）。余额 38.944 → 38.915，差 ≈ $0.029，balance_total 38.915
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2
- ufCursor: 550 @hook404rh → 600 @mochi_agent（50 号，550-599）；新卡 @Quantummapx 追加在 UF 表尾（index 3036）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- kwDeferred: 无（重试后全部成功）

## 新收录

- **quantummap**（QuantumMap，@Quantummapx，打新 / BTC Ordinals，focus=false，status=live）
  - 官号 12-07 21:49 CST：“QuantumMap is LIVE First come, first served 👇 https://quantummaps.trade 777cells. One map. Every cell can be minted exactly once. • 1 cell per wallet at a time, held 2h just for you • Inscribe the unique PNG on Bitcoin, verify, it's yours” https://x.com/Quantummapx/status/2129936398983872676
  - 官号 12-09 05:47 CST：“The first QuantumMap have collapsed on Bitcoin ⚛ … Claim your maps before someone else does 👇 http://quantummaps.trade #BTC #Ordinals #QuantumSecurity” https://x.com/Quantummapx/status/2130418999678599317
  - 官网 https://quantummaps.trade（HTTP 200）回链 x.com/Quantummapx；资料栏网站 = quantummaps.trade（互证）。账号 2025-07 创建，2088 粉 / 24 帖。
  - 库内此前无 quantummap；已加入 meta.userFollowWatch.accounts + candidateIds。
  - DS：首筛 admit=[@Quantummapx, @quantumlogxyz]；复核 finalAdmit=[@Quantummapx]（@quantumlogxyz = 库内旧卡 quantumlogs，R2443，重复剔除）。
  - 栏位：DS 复核写 “BTC”；按库内 BTC Ordinals 卡惯例（theeyesbtc / quantum-koala，category=打新 + zoneHint=BTC）落 category=打新、zoneHint=BTC。

## ≤2h 窗口

- The Eyes（@TheEyesBTC）：官号最新 12-09 05:45 CST “15 minutes.” → 官方 12-09 06:00 CST，无改期。R2665 已通知 → 不重复。
- Quantum Koala（@Quantum_koala01）：官号最新仍 12-09 05:03 CST WL LIVE 帖；Public 12-09 07:00 CST，无改期。R2664 已通知 → 不重复。
- KitzyClubz：GTD 12-09 22:00 CST，不在 ≤2h。

观察但未收录：
- @JangdokFi（Jangdok，GIWA 储备货币）：官号 12-02 07:31 CST “Opening with GIWA mainnet”；12-09 04:42 CST 发 X Article；官网 jangdok.app 前端合约地址全 null，GIWA 主网未上线
- @quarkpad（QuarkPad）：维持 R2670 观察，无链名/合约/时间
- AnewOneFun：仅第三方 @izzetcakmak35 称 GIWA Sepolia 上线，未见官方推特
- @Ordcraft_World：仅第三方 @EDKbtc_，mint 价格/日期 TBA
- @modelosfinance / @Pairdfamily：维持前轮判断

## silentAccounts

- ran: true（BTC 轮换：user/search “Ordinals mint” 首轮 429 后重试成功，20 用户；mentions 成功）
- seen/sentToReview/admitted/skipped: 43/0/0/43

## notify

true — 真新收录 QuantumMap。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2671，含 quantummap）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
