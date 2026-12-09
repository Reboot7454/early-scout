# RESULT R2680

- 时间：2026-12-09 09:00 CST
- provider: getxapi（共享 X 未调用；08:43 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted；08:00 CST 重置后未补满，按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：27 次成功读 = 24 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 GIWA mentions 1 + 核心栏 5 含打新 + 薄栏 mentions LayerZero/DogeEVM/BTC 3 + 其余 mentions Elysium 1）+ 3 次 user/tweets（@TheEyesBTC、@glasslaunch、@KitzyClubz）。静号 user/search “GIWA launch” 主轮 429 x5、重试再 429 x5（退避 5/15/30/60s）→ deferred。余额 38.688 → 38.661，差 ≈ $0.027，balance_total 38.661
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1000 @Play_Quan → 1050 @Jellysiumpad（50 号，1000-1049，4 条 from: 查询，全部一次成功）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium（按 meta.mentionsNext / mentionsNextRest）；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]（两组交替）
- kwDeferred: ["silent user/search GIWA launch（429 x10）"]

## 新收录

- 无。DS 首筛（deepseek-flash，思考开启）admit=[]，DS 复核 finalAdmit=[]。
- 观察但未收录：
  - Clearpad（GIWA Sepolia 上基于 Ammora SDK 的毕业检查发射台）：发帖号 @barisseker26（2010 年建号个人号，37 粉，资料栏无网站）12-09 08:29 CST 线程 “Clearpad update: … its first token just graduated on GIWA Sepolia … Testnet only, no value”；官网 clearpad-giwa.vercel.app 200，GitHub bars26/clearpad 200，两者均无 x.com 回链；全库（含历史 RESULT）无 clearpad。**无项目官方推特 + 仅测试网** → 不收。
  - @modelosfinance（Modelos，“coming soon on Elysium”，官网无 $MODELOS 合约；R2670 起观察，无新证据）
  - @Pairdfamily（“go live tomorrow on Elysium”，无钟点/合约）、AnewOneFun（GIWA Sepolia 测试网，第三方代发）、$LETHE（第三方宣传，无官推）、TheTopComics（DogeOS “very soon”）
  - @ScalarHL、@JangdokFi、@giwapunk、@quantumlogxyz（=库内 quantumlogs）：维持前轮观察

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新帖仍 07:00 CST 费用说明，无新帖；无改期/提前。R2675 已通知进入 ≤2h → 不重复。
- Quantum Koala（@Quantum_koala01）Public 12-09 07:00 CST：已开闸。R2664 已通知 → 不重复。
- KitzyClubz GTD 12-09 22:00 CST：官号无新帖，无改期；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号最新仍 12-09 06:59 CST X Article 帖；不在 ≤2h。
- 库内候选 schedule 时间字段在 now～+2h 之间仅 theeyesbtc publicAtCST 09:00 CST → 无新进入 ≤2h。
- 上轮新收 dotaipack 08:00 已开（已通知），不算本轮新。

## silentAccounts

- ran: true（GIWA 轮换 index 7：silent mentions 成功 20 帖；user/search “GIWA launch” 429 x10 → deferred）
- seen/sentToReview/admitted/skipped: 11/0/0/11（{"already_in_library": 5, "profile_unresolved": 6}）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 09:00 CST

## notify

false — 无新收录；≤2h 内仅 The Eyes Public 12-09 09:00 CST（R2675 已通知，无改期）；推送正常。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2680）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: PUSHSHA
