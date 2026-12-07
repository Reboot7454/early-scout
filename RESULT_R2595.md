# RESULT R2595

- round: 2595
- at: 2026-12-07 ~15:40 CST (Asia/Shanghai)
- notify: true
- notifyReason: 本轮新收录 Montrabot（@Montra_Bot）。无首次进入的 mint/开盘 ≤2h 窗。Quantum Punks 白名单铸仍约今日 20:00 CST（核验时约 4.42 小时），尚未 ≤2h，不提前通知。
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- discordPeekDeferred: true
- newThisRound: [montra-bot]
- le2h: []
- candidateCount: 5658

## X quota / pacing
- remainingBefore: 228
- remainingAfterProbe: 227
- remaining: 190
- xReads: 29（probe 1 + main 26 + silent 2）
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2（不计 softCap）
- ufAccountShard: 48
- startTime: 2026-12-07T06:00:00Z
- lastFullAfterReset: 2583（本轮不是重置后全量补扫）
- note: 主路径 26 次因 thinWatch 8 批 + must 3 批超过 softCap 18；overflow 只裁 mentionsThin / mentionsRest，未砍 UF、未砍六条薄栏 KW、未砍打新。收工 remaining 190/1000；算术 228-29=199，跑中另有 9 次共享占用。无额外核验读。

## laneReads
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true
- BTC: true
- Starknet: true
- kwCore打新: true
- kwCore 挖矿: true（补上轮延期）
- kwCore Elysium: true（补上轮延期）
- kwCore 台子/Meme: false（本轮延期）
- kwCore GO盘: false（本轮延期）
- mentionsThin Tape/电路, GIWA, DogeEVM: false（overflow 延期，mentionsNext 仍为这三栏）
- mentionsRest 打新: false（overflow，mentionsNextRest 打新）

## cursors
- ufCursor: 1209 @BroccoliAgentID（本轮 1161 @digent_coin 起，n=48，wrap=false，nf=0）
- fatCursors: agentPad 798 @Duckslife9；bnAgent 189 @BNB_SAFE_COIN；elysium 108 @Estock_；freeMint 295 @GrumpGuysNFT

## silentAccounts
- ran: true
- seen: 48
- sentToReview: 0
- admitted: 0
- skipped: 48
- lane: Starknet
- index: 10
- userQuery: Starknet mint
- reads: 2
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions（上一轮队列空）
- skipReasons: too_many_posts 18, already_in_library 4, profile_unresolved 10, deferred_overflow 16
- deferredHandles: 供下一轮一次批量解析（profile_unresolved 的 10 个，另有 overflow 排队）
- 未见需送审的 0 帖壳号。payload 在 /tmp 与 _r2595_x，未提交。

## admits / updates
- 新收录 montra-bot / Montrabot（@Montra_Bot，xUserId 2129694099137871872）：2026-12-07 05:47:56 CST 开号，14:53 CST 首帖宣布 tag @Montra_Bot 即可在 Elysium 发币、于 Montra 交易；官网 https://montrabot.xyz/ HTTPS 200，标题 Montrabot Landing Page，页内回链官推。自称独立项目，不是 Montra/Elysium 官方运营，故进 台子/Meme，不进 Elysium 栏。focus=false，有官推。0 粉 / 3 帖。
- 更新 void-giwa：新官号 @voiddex_fun / https://voiddex.fun/（HTTPS 200，标题 VOID DEX — The Trading Terminal on GIWA），保留 @void_dex 为 xAlt。不是新卡，不通知。
- 刷新 quantum-punks：官网仍 200，WL 仍今日 20:00 CST / 公售 21:00 CST，距 WL 约 4.42 小时，le2h=false，不提前通知。
- 轻刷 lastChecked：runin-ai（已知每日 20:00 CST $RMINE 窗，不重推）、elysio（产品说明，不重推）、honestbull（第三方“mint now open”转发，保持 closed，不重开）、satlings（售罄后说明，不重推）。Canton/Glaze/TokenWorks 仅刷 lastChecked。
- 跳过 TheMazeOS：themaze.online 仅为游戏加载页，今日帖转到 Dogecoin 官帖，无铸造窗。
- 未另建 Qubit Cats 卡：库内仅有 qcats-starknet（@QCatsnft），@0xwhom 仍在必盯名单，其帖是开 DM，不是新铸造窗。

## push
- pushSha: 8147633fdf318c1edb052ff3c2f1d5397abe3703
- dataCommit: 8147633 R2595: admit Montrabot, watchlist refresh
- remote: origin/main 已推送 (61d363a..8147633)
- 再补 RESULT。
- 面板：https://reboot7454.github.io/early-scout/
