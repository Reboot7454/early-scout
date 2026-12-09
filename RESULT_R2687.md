# RESULT R2687

- 时间：2026-12-09 10:31 CST
- provider: getxapi（共享 X 未调用；scripts/x_budget.py 读到共享 remaining 19，near-exhausted，softCap 8；按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫，不砍栏）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：31 次成功读 = 25 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 GO盘 user/search 1（3 次 429 后第 4 次成功）+ 静号 GO盘 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions Starknet/Tape/GIWA 3 + 其余 mentions GO盘 1）+ 6 次 user/tweets（@FrostyWaddle_RH、@TheEyesBTC、@KitzyClubz、@glasslaunch、@Quantum_koala01、@dotaipack）。余额 38.478 → 38.447，spendUsdEst ≈ $0.031，balance_total 38.447
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1350 @stockmonapp → 1400 @Agentdeskonsol（50 号，1350-1399，4 条 from: 查询 20/20/20/20 帖；分片 50 号全部已在库）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- 静号轮换：本轮 GO盘（index 3）；下一轮 silentNext=LayerZero（x_budget.silent_rotation(2688)）
- kwDeferred: []

## 新收录

- 无（DS 首筛 admit=[]，DS 复核 finalAdmit=[]，均 deepseek-flash 思考开启，JSON 可解析，dsFallback=false）
- 本轮新出现观察未收（DS 判）：@Rabu4571（个人号，bio “whal is whale”，166 粉）12-09 10:21 CST 喊单 “$Lendr Fairlaunch @clanker_world launch my token on Elysium”，无项目官推与开盘钟点
- 前轮观察未收维持（无新证据）：@xwickD（09:56 CST 同一叙事帖）、@trench_warrior3（06:12 CST Safe Zone coming to Starknet，Soon）、@pecunfinance、Clearpad（GIWA Sepolia 测试网）、@lindylaunchpad 等
- R2684 新收 Frosty Waddles（@FrostyWaddle_RH）：官号仍只有 12-09 08:55 / 08:56 CST 两帖

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新仍 12-09 09:03 CST “PUBLIC MINT IS LIVE”，无新帖、无改期。R2675 已通知 → 不重复。
- Quantum Koala Public 12-09 07:00 CST 已开闸（R2664 已通知）。DotAIPack Genesis 08:00 CST 已开（R2679 新收录并通知），官号无新帖。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST：官号无新原创帖；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- 库内候选扫描 now～+2.5h 无新的 mint/open 窗口。

## silentAccounts

- ran: true（GO盘 轮换 index 3：user/search “GO launch” 3 次 429 后第 4 次成功，20 个 0 粉 0 帖壳号；silent mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 42/0/0/42

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新

## notify

false — 无真新收录；≤2h 仅 The Eyes Public 已开闸（R2675 已通知）；推送无失败。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2687）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: PENDING
