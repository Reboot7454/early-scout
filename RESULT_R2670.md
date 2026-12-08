# RESULT R2670

- 时间：2026-12-09 05:42 CST（触发 2026-12-09 05:25 CST）
- provider: getxapi（共享 X 未调用；开跑 scripts/x_budget.py 读到共享 remaining 19，near-exhausted，按用户 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- pushSha: 2d03353
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：25/25 个栏位读成功（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 DogeEVM user/search 1（首轮 429×5，重试一次成功，2 用户）+ 静号 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions 3 + 其余 mentions 1（首轮本地文件名含 “/” 写盘失败，修正后重试成功））+ 4 次 user/tweets（@qelysfun、@Quantum_koala01、@TheEyesBTC、@quarkpad）。余额 38.978 → 38.944，差 ≈ $0.034，balance_total 38.944
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2
- ufCursor: 500 @Asciidogs → 550 @hook404rh（50 号，500-549）；新卡 @qelysfun 追加在 UF 表尾（index 3035）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions DogeEVM / LayerZero / BTC，其余 mentions 台子/Meme；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]
- kwDeferred: 无（重试后全部成功）

## 新收录

- **qelys**（Qelys，@qelysfun，Elysium 生态，focus=false，status=live）
  - 官号 12-09 05:19 CST：“$QELYS goes live on Montra (Elysium) at 4:30 PM EST”（= 12-09 05:30 CST）https://x.com/qelysfun/status/2130411910545682533
  - 官号 12-09 05:33 CST：“$QELYS CA: 0x9eBB0513AA1E53039a72E9905a2dF8f647a8E757  $QELYS is live on Montra (Elysium). The first launchpad where every coin is signed with a post-quantum key … 60% of all platform fees buy back and burn $QELYS.” https://x.com/qelysfun/status/2130415575382036850
  - 官网 https://qelys.xyz 回链 x.com/qelysfun；资料栏网站 = qelys.xyz（互证）。账号 2026-12-05 创建，3 粉 / 4 帖。
  - 库内此前无 qelys；已加入 meta.userFollowWatch.accounts + candidateIds。
  - DS：首筛 admit=[@qelysfun, @quantumlogxyz]；复核 finalAdmit=[@qelysfun]（@quantumlogxyz = 库内旧卡 quantumlogs，R2443，重复剔除）。

## ≤2h 窗口

- The Eyes（@TheEyesBTC）：官号 12-09 05:30 CST “30 MINUTES.” → 官方 12-09 06:00 CST，无改期。R2665 已通知 → 不重复。
- Quantum Koala（@Quantum_koala01）：官号最新仍 12-09 05:03 CST WL LIVE 帖；Public 12-09 07:00 CST，无改期。R2664 已通知 → 不重复。
- KitzyClubz：GTD 12-09 22:00 CST，不在 ≤2h。

观察但未收录：
- @quarkpad（QuarkPad）：官号 12-09 01:28 CST “Introducing QuarkPad … post-quantum signed launch record”，无链名/合约/时间
- AnewOneFun：仅第三方 @izzetcakmak35 称 GIWA Sepolia 上线，未见官方推特
- @usekrisis（Krisis）：TapeOut 黑客松 X Layer rug 检测工具
- @modelosfinance：仅 “coming soon on Elysium”
- @Pairdfamily / @mutual_sol / @TecnoCoin：维持前轮判断

## silentAccounts

- ran: true（user/search 重试后成功；mentions 成功）
- seen/sentToReview/admitted/skipped: 37/0/0/37

## notify

true — 真新收录 Qelys。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2670，含 qelys）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
