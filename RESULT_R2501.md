# RESULT R2501

- time: 2026-12-05 13:44 CST
- notify: false
- notifyReason: no_new_no_le2h（无新收录；cashmere-mountain GTD 仍至 18:00 CST，此前已通知，MUST 再读到同一条 03:11 CST「GTD ends and WL FCFS in 15 hours」旧帖且窗未变，不重推；≤2h 再通知窗口约自 16:00 CST 起。Hopburrow 开盘仍为 2026-12-06 00:00 CST，非 ≤2h。universalcapy 官宣 Base Shinobi Keys 仍为 2026-12-06 22:00 CST，非 ≤2h）
- dsFallback: true
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把（tail e5bb）；本轮未再打密钥。判断/文案本地兜底；未用高成本模型。
- discordPeekDeferred: false（R2500 已于 13:08–13:15 CST 做 Discord alpha 补漏并新收 2；本轮为 X 扫描，不立即再 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5584
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，此前已通知，不重推）
- clearedPrevNewThisRound: kurvoxyz, qed-bsc
- 未买未签未桥
- pushSha: 7129355f09a3bf72da7e783b274726342d33680b
- remainingBefore: 475
- remaining: 453
- remainingAfter: 453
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
- checkedAt: 2026-12-05 13:44 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 22（R2499 收工 remaining=503，R2500 Discord 核短名单 6 次后约 497，至本轮探测前共享占用 22）
- sharedOccupancyDuring: 2（475−20−2=453）
- 计划来源: python3 scripts/x_budget.py remaining=475（探测 from:squeekchain start 2026-12-04T16:00:00Z，0 命中后 footer 474/1000，故 remainingBefore=475）。mode=pace，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 18 次：probe1 + UF2 + must2 + thinWatch4 + thinKW6 + coreKW3。pace 下冻结厚表分片，以保住薄栏 Watch 全读与六条独立 KW；核心栏 KW 本轮跑上轮 X 扫描延后的挖矿 / 台子/Meme，并轮到 GO盘；Elysium 与打新核心 KW 以及 mentions 延后至下轮。静号 2 次在 softCap 外，无额外核实读，合计 20。额度够且实际主路径 xReadsMain 等于 minSpend。六条薄栏独立关键词均已跑（DogeEVM、Starknet、核心栏挖矿 KW 0 命中仍计 laneReads=true）。

## 游标
- ufCursor: 2080（下一把 @robinyieldrh；本轮原表 2032 @spindleneobank 起 unique=48，shardReads=2，wrap=false，skipped 0；uf2 窗内 0 命中）
- fatCursors: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444（冻结，kept=0）
- 薄栏 Watch 本轮全读，unique 203 打成 4 条查询（51/51/51/50），skipped 43（去重）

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
- coreKwThis: 挖矿, 台子/Meme, GO盘
- coreKwDeferred: Elysium, 打新

## silentAccounts
- ran: true
- seen: 66
- sentToReview: 1（@Latticedsafe）
- admitted: 0
- skipped: 65（too_many_posts 58 + already_in_library 7）
- deferredHandles: []
- lane: 台子/Meme
- index: 2
- userQuery: "launchpad"（上轮 X 扫描 R2499 跑 index 1 挖矿，本轮按连续轮换取 index 2，全栏轮换；不用 Discord R2500 的 index 3）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users；将 includes.users 转成 search_users 结构后再跑 filter，否则会漏掉作者号）
- 第二枪: 延期队列为空，search_posts_all has:mentions (launchpad OR "bonding curve" OR SocialFi OR …) -is:retweet
- 送审未收：@Latticedsafe（今日 13:33 CST 建号 / 1粉 / 1推，CA 为 pump.fun 地址 AVAgXERf3GiVvmBUt13YiU5gYW1vqwHS9pFLDVbypump，站点 https://latticed.fun/ 本轮 200、标题 Latticed）。与已收录 Lattice Pad @LatticePad_PQ（latticepad.sh / Flap BNB，id latticepad）不是同一号，不并卡。刚开的 1 粉 pump.fun 模因盘、独立发射台证据不足，宁缺毋滥不收。
- 静号路径未改轮次号、未改写历史卡。

## 新收录
- 无

## 已知卡 / 跳过 / 续更
- universalcapy：开窗仍为 2026-12-06 22:00 CST 在 Base 发放 35 枚 Shinobi Keys，非 ≤2h，不通知
- satlings：再读到登陆 @thesatsea 并向 SatSea Pearls 榜前 200 空投免费铸造白名单的同一条官帖；官网 satlings.xyz 本轮 200。第三方「Sunday」仍未当作官方开铸时刻。不是 ≤2h，不重推
- hopburrow：开盘仍为 2026-12-06 00:00 CST，官网 hopburrow.xyz 本轮 200，页内 CA Coming soon。非 ≤2h，不通知
- cashmere-mountain：仍 le2h=true，GTD 至 18:00 CST，出售页 mountain.cashmere.exchange 本轮 200，本轮不重推
- agenx：再读到 Tomorrow 16:00 UTC（2026-12-07 00:00 CST）确认帖，非 ≤2h
- agentorb-live：小时窗此前已通知，不重推
- agentlabchain：仍指向 12-10
- degen-disorder：doors 仍为 2026-12-06 06:10 CST，非 ≤2h
- theeyesbtc：仍为 12-08 免费铸造、WL 12-07 关闭，再读到同一条官帖及转发，不重推
- montra：再读到 Enter_Elysium 转发 Composites 的同一条，产品向更新，无铸造窗，不重推
- ShieldedNaka 再转发 @Ob1_Wan_Satoshi「Quantum Inscriptions are coming to Ord Dropz tonight」：无独立新项目官推核验，未另开探索性读，不建新卡、不按 ≤2h 通知
- OwlLfg 观察名单提到的 @H00dR00st / @Reind33r1 / @Noodle_Fi 库内暂无卡，本轮仅见第三方点名、未再开探索性读，不收录
- @JosephDEVing 发帖称 QSHIELD live（站点 qshield.fun），账号简介为个人 Dev、263 推，静号闸门 too_many_posts；本轮 HTTPS 500 / 证书不匹配，无独立官推核验，未另开探索性读，不收录
- Canton / Glaze / TokenWorks：本轮刷新 lastChecked；canton.network 200，glazecorp.io 429，playground.token.works 200

## 站点抽查
- hopburrow.xyz 200（标题 Hopburrow · Carrot farming on Robinhood Chain）
- mountain.cashmere.exchange 200（标题 Mountain）
- satlings.xyz 200（标题 Satlings — born inside a satoshi. awakened by rgb.）
- canton.network 200
- glazecorp.io 429
- playground.token.works 200
- latticed.fun 200（标题 Latticed；送审未收）
- qshield.fun HTTP 500 / HTTPS 证书不匹配

## alert
（notify=false，无 alert）
