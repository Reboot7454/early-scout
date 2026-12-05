# RESULT R2493

- time: 2026-12-05 10:56 CST（Asia/Shanghai）
- notify: true
- notifyReason: new_admits（doomsrh）
- dsFallback: true
- dsNote: DeepSeek HTTP 401 Authentication Fails, invalid api key (tail e5bb)；本轮未再打密钥，沿用同日 R2492 探测仍 401（request_id 1466cc47-30c7-479b-8fdf-420992dd3ff2）；判断/文案本地兜底；未用高成本模型；密钥自 R2394 起无效
- discordPeekDeferred: false（R2491 已于 10:05 CST 做 Discord Peek；本轮为 X 扫描，同 R2489/R2490/R2492 处理，不立即补 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5575
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，R2450 已通知，本轮 MUST 再读到同一条 03:11 CST 官帖且出售页仍 200，不重推；≤2h 再通知窗口约自 16:00 CST 起）
- 未买未签未桥

## X 配额
- remainingBefore: 746
- remaining: 712
- remainingAfter: 712
- xReads: 32
- xReadsMain: 28
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 2（get_users_by_usernames DoomsRH,scrochrh + from:DoomsRH，用于核实新号，不占砍栏）
- mode: ample
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufAccountShard: 50
- checkedAt: 2026-12-05 10:48 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 24（R2492 收工 remaining=770，至本轮探测前共享占用约 24）
- sharedOccupancyDuring: 2
- 计划来源: python3 scripts/x_budget.py remaining=746（探测 from:squeekchain 0 命中后 remaining=745，故 remainingBefore=746）。mode=ample，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 28 次：probe1 + UF2 + must2 + fat4 + thinWatch4 + thinKW6 + coreKW5 + thinMen3 + restMen1。静号 2 次在 softCap 外，另额外 2 次核实新号，合计 32。额度够且实际 xReads 未远低于 minSpend。

## 游标
- ufCursor: 1836（下一把 @elysiumfamily_；本轮原表 1786 @Motherlode_fun–1835 @spiritbombelys，unique=50，shardReads=2，wrap=false，nf=0）
- fatCursors: agentPad 662 / bnAgent 74 / elysium 102 / freeMint 364
- 本轮 fat 分片：agentPad 622→662（perphook–404naroba，skipped 0）；bnAgent 34→74（codexagentic–derpagent_，skipped 0）；elysium 62→102（flutchdotfun–dimpiesnft，skipped 0）；freeMint 324→364（trenchielive–elybirds，skipped 0）
- 薄栏 Watch 本轮全读，200 个新 handle 打成 4 条查询

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: 打新
- mentionsNext: LayerZero, BTC, Starknet

## silentAccounts
- ran: true
- seen: 17
- sentToReview: 0
- admitted: 0
- skipped: 17（already_in_library 9，profile_unresolved 8）
- deferredHandles: []（未把官方大号 @GIWA_by_Upbit / @RobinhoodApp 或误解析 @p / @ki 写入延期队列）
- lane: GIWA
- index: 7
- userQuery: "GIWA launch"（2493%11=7，全栏轮换，不是只搜 Elysium/BNB/Robinhood）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users；回退帖为 GIWA 社区讨论，已在库项目未送审）
- 第二枪: 延期队列为空，search_posts_all has:mentions (GIWA OR GIWA_by_Upbit) (mint OR launch) -is:retweet
- 静号路径未改轮次号、未改写历史卡；新收录 doomsrh 不走静号路径

## 新收录
- doomsrh（Dooms / @DoomsRH / 打新）
  - 官号 2026-10-16 23:36 CST 开号，本轮 1809 粉 / 71 帖，xUserId 2111118797423751168
  - 资料写 First NFT on Avengers Doomsday，Soon on OpenSea，CM @meekeysjay；资料栏无网站
  - 置顶官帖 https://x.com/DoomsRH/status/2128556054724448303（2026-12-04 02:24 CST）称铸后持有 2+ Perps 可进 OG 免费阶段
  - 本轮经 @BambooRonin 赠位帖见到；第三方 7x GTD + 5x FCFS 约至 2026-12-06 02:59 CST 截止，不是官方开铸窗
  - 未见官网与 CA；项目名带 RH，但链尚未官宣
  - focus=false；已写入 userFollowWatch 与 freeMintWatch；不是当前 ≤2h
  - 同窗查看的 @scrochrh 自称免费铸造已因机器人打满关闭，无官网、仅 2 帖，未收录

## 已知卡更新（不重推）
- kitzyclubz：官帖 https://x.com/Kitzyclubz/status/2128876048964284656（2026-12-04 23:36 CST）宣布 December 9 is mint day，免费铸造，OpenSea eligibility checker 已上线。官网仍 200。不是 ≤2h，不重推。
- agentlabchain：官帖再确认上线日 2026-12-10，7,961 份未领将销毁。不是 ≤2h。
- degen-disorder：巴士页仍 200，39/40 座，车门约 2026-12-06 06:10 CST。不是 ≤2h。并补进 userFollowWatch / elysiumWatch。
- cashmere-mountain / theeyesbtc / agenx / agentorb-live / pixel-puffins / munos：刷新 lastChecked 或进度，均非新的 ≤2h，不重推。
- 补 Watch 漏网（R2480+ 有卡但不在任何 Watch）：lanternhood、quamingeth、tacpadfun、undeadordinals、alethezclick、avrenfun、spurfamily、elysio、theeyesbtc、printormint、qloudislands、degen-disorder、hashward。
- Canton / TokenWorks / José / Bull / LOL / OrdVibe 站点仍 200；glazecorp.io 仍 429；glaze.network 仍跳转出售页。只刷 lastChecked。

## 推送
- docsSynced: true
- pushSha: PENDING
