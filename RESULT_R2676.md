# RESULT R2676

- 时间：2026-12-09 07:24 CST（触发 07:14 CST）
- provider: getxapi（共享 X 未调用；07:14 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted，早于 08:00 CST 重置，按用户 2026-12-08 22:22 CST 规则全部栏位走付费 GetXAPI，按 ample 力度扫）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：33 次成功读 = 25 次首轮栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 GO盘 user/search 1 + 静号 mentions GO盘 1 + 核心栏 5 含打新 + 脚本沿用上一轮的 mentions 4：Starknet/Tape电路/GIWA/GO盘）+ 4 次补读计划轮换 mentions（薄栏 LayerZero/DogeEVM/BTC + 其余 Elysium）+ 4 次 user/tweets（@TheEyesBTC、@Quantum_koala01、@KitzyClubz、@glasslaunch）。静号 user/search “GO launch” 首次 429、退避后第 2 次成功。余额 38.806 → 38.773，差 ≈ $0.033，balance_total 38.773
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 800 @Variant_nft → 850 @Oddwings_（50 号，800-849，4 条 from: 查询，uf_2 返回 0 帖）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium（已补读）；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]
- kwDeferred: 无（静号 user/search 首次 429 后重试成功）

## 新收录

- 无。DeepSeek 首筛（思考开启）admit=[]；DS 复核 finalAdmit=[]。
- 观察但未收录：
  - @Dosa_coin（仅第三方 @PieterL18 称 mint 已完成，无官推原帖、无未来窗口）
  - @UseCoinbarrel（第三方 @Hankusun 称 Robinhood V6 Hook 24h 内上线，属已有产品升级）
  - @pecunfinance（迁移 Elysium，无钟点，维持）
  - @Pairdfamily、@ZeroKnownHQ、@corpus_protocol（第三方/无窗口）

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新帖仍 07:00 CST 费用说明，无新帖；06:00 CST 帖 Public 5PM PST / 8PM EST → 09:00 CST，WL 06:00 CST 已 LIVE；无改期/提前。R2675 已通知进入 ≤2h → 不重复。
- Quantum Koala（@Quantum_koala01）Public 12-09 07:00 CST：已开闸（07:01 CST “Public mint is LIVE”），无改期。R2664 已通知 → 不重复。
- KitzyClubz GTD 12-09 22:00 CST（官号 GTD 2:00 PM UTC）：不在 ≤2h，无改期。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- 库内候选 schedule 07:00–09:40 CST 之间无其他 mint/open 窗口 → 无新进入 ≤2h。

## silentAccounts

- ran: true（GO盘 轮换：user/search “GO launch” 429 x1 后成功 20 用户；mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 23/0/0/23（already_in_library 1，profile_unresolved 10，deferred_overflow 12）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 07:24 CST

## notify

false — 无新收录；≤2h 仅 The Eyes Public 09:00 CST（R2675 已通知，无改期）。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2676）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: 见 ROUND2676_RESULT.json（推送后回填）
