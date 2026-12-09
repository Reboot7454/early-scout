# RESULT R2685

- 时间：2026-12-09 10:07 CST
- provider: getxapi（共享 X 未调用；scripts/x_budget.py 读到共享 remaining 19，near-exhausted，softCap 8；按用户 2026-12-08 22:22 CST 授权全部栏位走付费 GetXAPI，按 ample 力度扫，不砍栏）
- xBlocked: false
- 共享 X：0 次；remainingBefore 19 → remaining 19（未动）；evening_reserve 80 未改
- GetXAPI：31 次成功读 = 25 次栏位（UF 4 + 必盯/薄栏 Watch 4 + 六薄栏独立 KW 6 + 静号 挖矿 user/search 1 + 静号 挖矿 mentions 1 + 核心栏 5 含打新 + 薄栏 mentions Starknet/Tape/电路/GIWA 3 + 其余 mentions GO盘 1）+ 6 次 user/tweets（@FrostyWaddle_RH、@TheEyesBTC、@KitzyClubz、@glasslaunch、@Quantum_koala01、@dotaipack）。静号 user/search “GPU mine” 首轮 429 x4，第 5 次成功（20 个用户）；之后单次补试又 429。余额 38.54 → 38.509，spendUsdEst ≈ $0.031，balance_total 38.509
- mode: 共享 near-exhausted → GetXAPI ample；softCap 18 / minSpend 18（ample 口径）；silentCap 2（付费口径）
- ufCursor: 1250 @pixelmonsv2tr → 1300 @hamstertowersqk（50 号，1250-1299，4 条 from: 查询 20/20/20/20 帖；分片 50 号全部已在库）
- fatCursors: 未读，不变
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- 静号轮换：本轮 挖矿（index 1）；下一轮 silentNext=台子/Meme（x_budget.silent_rotation(2686)）
- kwDeferred: []

## 新收录

- 无（DS 首筛 admit=[]，DS 复核 finalAdmit=[]，均 deepseek-flash 思考开启，JSON 可解析，dsFallback=false）
- 观察但未收录：@xwickD（个人 builder 号，bio 挂 gu_labs/gu.exchange；讲在 Elysium 做 DeFi primitives/multipool indexes，无 mint/开盘钟点）、@legion_cro（Cronos Ambassador 个人号，Cronos 非九栏目标链）、@0xMysthend（第三方小号称 $MADANG 尚未上线、将在 GIWA 主网独家上线）、@piglets_hq、@RATSBNB、@Pairdfamily、@pecunfinance、@modelosfinance、Clearpad（@barisseker26，GIWA Sepolia 测试网）—— R2684 观察项本轮无新证据。
- 上轮新收 Frosty Waddles（@FrostyWaddle_RH）：官号仍只有 12-09 08:55 / 08:56 CST 两帖，官网仍写 Soon、倒计时全 0。

## ≤2h 窗口

- The Eyes（@TheEyesBTC）Public 12-09 09:00 CST：官号时间线最新仍 12-09 09:03 CST “PUBLIC MINT IS LIVE”，无新帖、无改期。R2675 已通知 → 不重复。
- Quantum Koala Public 12-09 07:00 CST 已开闸（R2664 已通知）。DotAIPack Genesis 08:00 CST 已开（R2679 新收录并通知），官号无新帖。
- KitzyClubz GTD 12-09 22:00 CST / FCFS 23:00 / Public 12-10 00:00 CST：官号无新帖；不在 ≤2h。
- Glass Launchpad $GLASS 12-10 01:00 CST：官号无新帖；不在 ≤2h。
- scanwin 扫库内 schedule：now～+2.5h 无新的 mint/open 窗口（erupt-fun / dualforge-bsc 命中为 2026-11-09 旧日期误匹配）。

## silentAccounts

- ran: true（挖矿轮换 index 1：user/search “GPU mine” 首轮 429 x4 后第 5 次成功，20 个 0 粉 0 帖壳号；silent mentions 成功 20 帖）
- seen/sentToReview/admitted/skipped: 42/0/0/42（{"posts_unknown": 19, "already_in_library": 2, "profile_unresolved": 10, "deferred_overflow": 11}；GetXAPI 用户对象字段为 userName，送入 filter 前已补 username）

## 软债

- Canton www.canton.network 200；Glaze glazecorp.io 429；TokenWorks www.token.works 200 → lastChecked 已刷新 10:07 CST

## notify

false — 无真新收录；≤2h 仅 The Eyes Public 已开闸（R2675 已通知）；推送无失败。

- docsSynced: true（bash scripts/sync_docs_panel.sh → docs/data.json round 2685）
- discordPeekDeferred: true（无浏览器）
- dsFallback: false
- pushSha: (pending)
