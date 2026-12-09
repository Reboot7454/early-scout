# RESULT R2681

- 时间：2026-12-09 09:12 CST
- provider: getxapi（共享 X 未调用；09:03 / 09:11 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted；按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫，不砍栏）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：29 次成功读 = 25 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 DogeEVM user/search 1 + 静号 DogeEVM mentions 1 + 核心栏 5 含打新 + 薄栏 mentions Starknet/Tape/GIWA 3 + 其余 mentions GO盘 1）+ 4 次 user/tweets（@TheEyesBTC、@KitzyClubz、@glasslaunch、@Quantum_koala01）。静号 user/search “DogeEVM” 429 x4 后第 5 次成功。余额 38.661 → 38.632，spendUsdEst ≈ $0.029，balance_total 38.632
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1050 @Jellysiumpad → 1100 @usealchemist（50 号，1050-1099，4 条 from: 查询，全部一次成功；分片 50 号全部已在库）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘（按 meta.mentionsNext / mentionsNextRest）；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- kwDeferred: []

## 新收录

- 无。DS 首筛（deepseek-flash，思考开启）admit=[]，DS 复核（思考开启）finalAdmit=[]。
- 观察但未收录（均无新证据，维持观察）：
  - Clearpad（GIWA Sepolia 测试网发射台，仅个人号 @barisseker26 发线程，无项目官推）
  - @modelosfinance、@Pairdfamily、@pecunfinance（“Pecun is migrating to @Enter_Elysium”）、@JangdokFi（GIWA 储备货币预热，仅文章链接）、@trench_warrior3（Safe Zone → Starknet，bot/第三方）、@rottoaiagent（创始人回复 “thanks for showing love on the launch”，无代币/mint/挖矿窗口）
  - $MADANG（库内已有 madang-fun；@0xMysthend 第三方提醒 “NOT live yet”）、@CashmereLabs HERD（仅 KOL ref 链接）、@mutual_sol（无官方开通信息）

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号 12-09 09:03 CST 新帖 “THE EYES — PUBLIC MINT IS LIVE. No whitelist required.”（https://x.com/TheEyesBTC/status/2130468241755848880）→ 按原定时间开闸，无改期。R2675 已通知 → 不重复。
- Quantum Koala（@Quantum_koala01）Public 12-09 07:00 CST：已开闸，官号无新帖。R2664 已通知 → 不重复。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST：官号最新原创仍 12-09 01:00 CST，无改期；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号最新仍 12-09 06:59 CST X Article 链接帖；不在 ≤2h。
- 库内候选 schedule 时间字段在 now～+2h 之间仅 theeyesbtc publicAtCST 09:00 CST → 无新进入 ≤2h。

## silentAccounts

- ran: true（DogeEVM 轮换 index 8：user/search “DogeEVM” 429 x4 后第 5 次成功，返回 2 个 0 粉 0 帖壳号 @DogeEvmos / @DogeevMurad；silent mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 43/0/0/43（{"already_in_library": 13, "profile_unresolved": 10, "deferred_overflow": 20}）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 09:12 CST

## notify

false — 无新收录；≤2h 内仅 The Eyes Public 12-09 09:00 CST（R2675 已通知，官号 09:03 CST 确认开闸、无改期）；推送正常。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2681）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: （见提交后回填）
