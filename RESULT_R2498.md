# RESULT R2498

- time: 2026-12-05 12:36 CST
- notify: false
- notifyReason: no_new_no_le2h（无新收录；cashmere-mountain GTD 仍至 18:00 CST，此前已通知，MUST 再读到同一条 03:11 CST「GTD ends and WL FCFS in 15 hours」旧帖且窗未变，不重推；≤2h 再通知窗口约自 16:00 CST 起。Hopburrow 新官宣开盘为 2026-12-06 00:00 CST，非 ≤2h）
- dsFallback: true
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把（tail e5bb）；本轮未再打密钥。判断/文案本地兜底；未用高成本模型。
- discordPeekDeferred: false（R2496 已于 12:02–12:04 CST 做 Discord alpha 补漏，无新收录；本轮为 X 扫描，不立即再 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5582
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，此前已通知，不重推）
- 未买未签未桥
- pushSha: 96c73f1
- remainingBefore: 573
- remaining: 547
- remainingAfter: 547
- xReads: 20
- xReadsMain: 18
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufAccountShard: 48
- checkedAt: 2026-12-05 12:36 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 20（R2497 收工 remaining=593，至本轮探测前共享占用 20）
- sharedOccupancyDuring: 6（573−20−6=547）
- 计划来源: python3 scripts/x_budget.py remaining=573（探测 from:squeekchain start 2026-12-04T16:00:00Z，0 命中后 footer 572/1000，故 remainingBefore=573）。mode=pace，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 18 次：probe1 + UF2 + must2 + thinWatch4 + thinKW6 + coreKW3。pace 下冻结厚表分片，以保住薄栏 Watch 全读与六条独立 KW；核心栏 KW 本轮跑打新 / 挖矿 / 台子/Meme，GO盘与 Elysium 核心 KW 以及 mentions 延后至下轮。静号 2 次在 softCap 外，无额外核实读，合计 20。额度够且实际主路径 xReadsMain 等于 minSpend。六条薄栏独立关键词均已跑（DogeEVM、Starknet KW 0 命中仍计 laneReads=true；核心栏挖矿 0 命中）。

## 游标
- ufCursor: 1984（下一把 @ZeroPunksNFT；本轮原表 1936 @bawspad 起 unique=48，shardReads=2，wrap=false，skipped 0）
- fatCursors: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444（冻结，kept=0）
- 薄栏 Watch 本轮全读，unique 202 打成 4 条查询（51/51/50/50），skipped 44（去重/NF）

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: （本轮 pace 延后）
- mentionsRest: （本轮 pace 延后）
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 台子/Meme
- coreKwThis: 打新, 挖矿, 台子/Meme
- coreKwDeferred: GO盘, Elysium

## silentAccounts
- ran: true
- seen: 48
- sentToReview: 0
- admitted: 0
- skipped: 48（too_many_posts 31 + already_in_library 9 + not_new 1（@scrochrh，2023-12-23 开号）+ profile_unresolved 7）
- deferredHandles: []（filter 列出的 TeamYouTube / phantom / WatcherGuru / ethereum / LindaSunshine66 / Blip_Cards / BARK_RH 为明显大号、钱包或无关白名单求助，不下轮排队）
- lane: 打新
- index: 0
- userQuery: "fair mint"（上轮 X 扫描 R2497 按 2496%11=10 跑 Starknet，本轮按连续轮换取 index 0，避免跳过打新；全栏轮换，不是只搜 Elysium/BNB/Robinhood）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users）
- 第二枪: 延期队列为空，search_posts_all has:mentions has:links ("fair mint" OR "free mint" OR whitelist OR beetleai.fun OR beetleai) -is:retweet
- 静号路径未改轮次号、未改写历史卡。

## 新收录
- 无

## 已知卡 / 跳过 / 续更
- hopburrow：官帖 2026-12-05 12:29 CST 宣布 2026-12-06 00:00 CST 在 Robinhood Chain / Pons 上线 $HOPBR，Warren mint 0.03 ETH，CA 开盘时公布；官网 hopburrow.xyz 本轮 200，页内 CA Coming soon。已写入日程，非 ≤2h，不通知。
- cashmere-mountain：仍 le2h=true，GTD 至 18:00 CST，本轮不重推
- agenx：仍指向 2026-12-07 00:00 CST（官帖再确认 Tomorrow 16:00 UTC），非 ≤2h
- agentorb-live：小时窗此前已通知，不重推
- agentlabchain：仍指向 12-10
- degen-disorder：doors 2026-12-06 06:10 CST（Dec 5, 22:10 UTC），非 ≤2h
- theeyesbtc：仍为 12-08 免费铸造、WL 12-07 关闭，再读到同一条 06:00 CST 官帖，不重推
- ordvibe：已售罄 / Wave 02 Dec 15
- HonestBull「mint now open」仍拒绝（自 R1921 起已关闭）
- scrochrh：静号见到关免费铸造公告，但 2023-12-23 开号，filter 标 not_new，不收录
- Canton / Glaze / TokenWorks：本轮刷新 lastChecked；canton.network 200，glazecorp.io 429，playground.token.works 200

## 站点抽查
- hopburrow.xyz 200（标题 Hopburrow · Carrot farming on Robinhood Chain）
- canton.network 200
- glazecorp.io 429
- playground.token.works 200

## alert
（notify=false，无 alert）
