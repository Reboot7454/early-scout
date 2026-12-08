# RESULT R2675

- 时间：2026-12-09 07:08 CST（触发 2026-12-09 06:59 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 2026-12-08 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：23 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 mentions 台子/Meme 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1）+ 2 次 user/tweets（@Quantum_koala01、@TheEyesBTC）= 25 次成功读（xReads 26 含 1 条静号 user/search 延后任务）。静号 user/search 台子/Meme “launchpad” 连续 5 次 HTTP 429（退避 5s/15s/30s/60s）→ lane deferred。余额 38.832 → 38.806，差 ≈ $0.026，balance_total 38.806
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 750 @XiangHao91647 → 800 @Variant_nft（50 号，750-799，4 条 from: 查询）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- kwDeferred: 静号 user/search 台子/Meme “launchpad”（429 x5）

## 新收录

- glass-launchpad / @glasslaunch / 台子/Meme（Solana）：Glass Launchpad，Solana memecoin 发射台（Meteora Dynamic Bonding Curve），官网 glasslaunch.xyz 与官推双向互链；官网写 “$GLASS Launches Dec 9 · 12:00 PM ET — CA: not published” = 12-10 01:00 CST 与公共发射同日 fair launch。DS 首筛与复核均 admit。focus=false；已追加 userFollowWatch.accounts / candidateIds。

观察但未收录：
- @pecunfinance（06:56 CST “Pecun is migrating to @Enter_Elysium”，无钟点/部署细节）
- @leptonpad、@giwapunk、@Kairos_Elysium、@MossAI_Official、@starkpad、@Sidoorxyz：仅第三方提及，无官方窗口

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线（user/tweets）新增 12-09 07:00 CST “A quick note on minting fees … The Eyes remains a free mint, with inscription and platform fees applying.”（只讲费用）；06:00 CST 帖 Public mint 5PM PST / 8PM EST → Public 12-09 09:00 CST，无改期/提前。07:08 CST 时距约 1 小时 51 分 → 进入 ≤2h，此前未通知 → 本轮 notify。
- Quantum Koala（@Quantum_koala01）Public 12-09 07:00 CST：官号 12-09 07:01 CST “Public mint is LIVE. No whitelist needed…” → 已开闸，无改期。R2664 已通知 → 不重复。
- KitzyClubz GTD 12-09 22:00 CST：不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：不在 ≤2h。

## silentAccounts

- ran: true（台子/Meme 轮换：user/search “launchpad” 429 x5 deferred；mentions 成功，20 帖）
- seen/sentToReview/admitted/skipped: 30/0/0/30（already_in_library 4，profile_unresolved 10，deferred_overflow 16）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 07:08 CST

## notify

true — 真新收录 Glass Launchpad + The Eyes Public 12-09 09:00 CST 首次进入 ≤2h。

alertMessage:
```
【早期打新雷达 R2675】
新收录：Glass Launchpad（@glasslaunch，台子/Meme，Solana meme 发射台）；官网 glasslaunch.xyz 与官推双向互链，$GLASS 12-09 12:00 ET = 12-10 01:00 CST 与公共发射同日 fair launch，CA 未公布。
≤2h：The Eyes（@TheEyesBTC）Public 免费 mint 12-09 09:00 CST（距约 1 小时 51 分，此前未通知）；Quantum Koala Public 已于 07:00 CST 开闸（R2664 已通知，不重复）。
面板 https://reboot7454.github.io/early-scout/
```

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2675，added glass-launchpad）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: （见 ROUND2675_RESULT.json）
