# RESULT R2683

- 时间：2026-12-09 09:40 CST
- provider: getxapi（共享 X 未调用；09:27 CST scripts/x_budget.py 读到共享 remaining 19，near-exhausted，softCap 8；按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫，不砍栏）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：31 次成功读 = 26 次栏位（UF 4 + UF uf_3 复读 1 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 Starknet user/search 1 + 静号 Starknet mentions 1 + 核心栏 5 含打新 + 薄栏 mentions Starknet/Tape/电路/GIWA 3 + 其余 mentions GO盘 1）+ 5 次 user/tweets（@TheEyesBTC、@KitzyClubz、@glasslaunch、@Quantum_koala01、@dotaipack）。UF uf_3 首次返回 0 帖（HTTP 成功），复读 1 次得 20 帖。静号 user/search “Starknet mint” 首轮 429 x5 延后，补跑第 5 次成功（13 个用户）。余额 38.603 → 38.572，spendUsdEst ≈ $0.031，balance_total 38.572
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1150 @FletchAgent → 1200 @envisetech（50 号，1150-1199，4 条 from: 查询；分片 50 号全部已在库）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- 静号轮换：本轮 Starknet（index 10）；下一轮 silentNext=打新（x_budget.silent_rotation(2684)）
- kwDeferred: []

## 新收录

- 无（DS 首筛 admit=[]，DS 复核 finalAdmit=[]，均思考开启，JSON 可解析，dsFallback=false）
- 观察但未收录：@UlmaraeEly（官网无回链，4 粉，本轮未再出现）、@JoinKrater（12-09 09:15 CST 更新：“合约在链副本上测试、未上线…We don't have a launch date yet”，官网 usekrater.xyz 返回 Vercel 登录页）、@ScalarHL、@Pairdfamily、@pecunfinance（migrating to Elysium，时间线未公布）、Clearpad（个人号 @barisseker26 线程）、@tradeonAscend（$ASCEND 已被狙击后的上线复盘，非早期）、@SlayOnStarknet / @Kairos_Elysium / @TecnoCoin（仅第三方提及，无项目官推原帖）。

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新仍 12-09 09:03 CST “PUBLIC MINT IS LIVE”，无新帖、无改期。R2675 已通知 → 不重复。
- Quantum Koala Public 12-09 07:00 CST 已开闸（R2664 已通知）。DotAIPack Genesis 08:00 CST 已开（R2679 新收录并通知），官号无新帖。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST：官号无新帖；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- scanwin 扫库内 schedule：now～+3h 无新的 mint/open 窗口。

## silentAccounts

- ran: true（Starknet 轮换 index 10：user/search “Starknet mint” 首轮 429 x5 后补跑成功，13 个 0 粉 0 帖壳号；silent mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 33/0/0/33（{"posts_unknown": 12, "protected": 1, "already_in_library": 5, "profile_unresolved": 10, "deferred_overflow": 5}；GetXAPI 用户对象字段为 userName，送入 filter 前已补 username）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 09:40 CST

## notify

false — 无真新收录；≤2h 仅 The Eyes Public 已开闸（R2675 已通知）；推送无失败。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2683）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: 7268965
