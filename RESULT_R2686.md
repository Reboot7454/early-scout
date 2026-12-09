# RESULT R2686

- 时间：2026-12-09 10:18 CST
- provider: getxapi（共享 X 未调用；scripts/x_budget.py 读到共享 remaining 19，near-exhausted，softCap 8；按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫，不砍栏）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：31 次成功读 = 25 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 台子/Meme user/search 1 + 静号 台子/Meme mentions 1 + 核心栏 5 含打新 + 薄栏 mentions LayerZero/DogeEVM/BTC 3 + 其余 mentions Elysium 1），全部首次成功 + 6 次 user/tweets（@FrostyWaddle_RH、@TheEyesBTC、@KitzyClubz、@glasslaunch、@Quantum_koala01、@dotaipack）。余额 38.509 → 38.478，spendUsdEst ≈ $0.031，balance_total 38.478
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1300 @hamstertowersqk → 1350 @stockmonapp（50 号，1300-1349，4 条 from: 查询 20/20/20/20 帖；分片 50 号全部已在库）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions LayerZero / DogeEVM / BTC，其余 mentions Elysium；下一轮 mentionsNext=["Starknet", "Tape/电路", "GIWA"]，mentionsNextRest=["GO盘"]
- 静号轮换：本轮 台子/Meme（index 2）；下一轮 silentNext=GO盘（x_budget.silent_rotation(2687)）
- kwDeferred: []

## 新收录

- 无（DS 首筛 admit=[]，DS 复核 finalAdmit=[]，均 deepseek-flash 思考开启，JSON 可解析，dsFallback=false）
- 本轮新出现观察未收（DS 判）：@lindylaunchpad（自称抗 rug 发射台官号，lindylaunch.fun，已上线自有 AMM/锁仓只买/费用衰减，无铸造/开盘钟点）、@basemintlaunch（仅第三方喊单提及 Base 新发射台并给 CA）、@gravemint（Solana NFT 发射台，第三方周年帖）、@wormwtf（Solana 预测市场 waitlist，第三方介绍）
- R2685 观察未收维持（无新证据）：@xwickD、@legion_cro（Cronos）、@0xMysthend、@piglets_hq、@RATSBNB、@Pairdfamily（仍“tomorrow on Elysium”，无钟点）、@pecunfinance、@modelosfinance、Clearpad（@barisseker26，GIWA Sepolia 测试网）
- R2684 新收 Frosty Waddles（@FrostyWaddle_RH）：官号仍只有 12-09 08:55 / 08:56 CST 两帖，官网仍写 Soon

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新仍 12-09 09:03 CST “PUBLIC MINT IS LIVE”，无新帖、无改期。R2675 已通知 → 不重复。
- Quantum Koala Public 12-09 07:00 CST 已开闸（R2664 已通知）。DotAIPack Genesis 08:00 CST 已开（R2679 新收录并通知），官号无新帖。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST：官号无新帖；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- scanwin 扫库内 schedule：now～+2.5h 无新的 mint/open 窗口（命中项为 lastChecked/addedAt 或 2026-11-09/2022 旧日期误匹配）。

## silentAccounts

- ran: true（台子/Meme 轮换 index 2：user/search “launchpad” 首次成功，20 个 0 粉 0 帖壳号；silent mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 44/0/0/44（{"posts_unknown": 20, "already_in_library": 3, "profile_unresolved": 10, "deferred_overflow": 11}）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新

## notify

false — 无真新收录；≤2h 仅 The Eyes Public 已开闸（R2675 已通知）；推送无失败。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2686）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: 424dae3
