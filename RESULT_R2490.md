# RESULT R2490

- time: 2026-12-05 09:47 CST（Asia/Shanghai）
- notify: true
- notifyReason: new_admits（herd）
- dsFallback: true
- dsNote: DeepSeek HTTP 401 Authentication Fails, invalid api key (tail e5bb)；本轮探测仍 401（request_id 70f7d6db-8ea6-4452-bd41-86b45edb8605）；判断/文案本地兜底；未用高成本模型；密钥自 R2394 起无效
- discordPeekDeferred: false（R2488 已于 09:06–09:12 CST 做 Discord Peek；本轮为 X 扫描，同 R2489 处理，不立即补 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5572
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，R2450 已通知，本轮 MUST 再读到同一条 03:11 CST 官帖且出售页仍 200，不重推；≤2h 再通知窗口约自 16:00 CST 起）
- 未买未签未桥

## X 配额
- remainingBefore: 860
- remaining: 828
- remainingAfter: 828
- xReads: 30
- xReadsMain: 28
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- mode: ample
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufAccountShard: 50
- checkedAt: 2026-12-05 09:39 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 22（上一轮收工 remaining=882）
- sharedOccupancyDuring: 2
- 计划来源: python3 scripts/x_budget.py remaining=860（探测 from:squeekchain 0 命中后 remaining=859，故 remainingBefore=860）。mode=ample，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 28 次：probe1 + UF2 + must2 + fat4 + thinWatch4 + thinKW6 + coreKW5 + thinMen3 + restMen1。静号 2 次在 softCap 外，合计 30。额度够且实际 xReads 未远低于 minSpend。

## 游标
- ufCursor: 1736（下一把 @playraidfolk；本轮原表 1686 @orrerynode–1735 @lontralaunchxyz，unique=50，shardReads=2，wrap=false，nf=0）
- fatCursors: agentPad 582 / bnAgent 346 / elysium 22（417 触到表尾后回绕 wrap=true）/ freeMint 282
- 本轮 fat 分片（已读去重后 40 unique）：agentPad 542→582（hollycrabonbsc→hoaheartchain，skipped 0）；bnAgent 306→346（allincrypto_ai→qqagent_bnb，0）；elysium 417 回绕 next=22（portedfi→elysiumpunks，0）；freeMint 236→282（ninefoldart→knightsagenttbl，skipped 6）
- 薄栏 Watch 本轮全读，201 个新 handle 打成 4 条查询

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（0 命中仍计 true）

## mentions
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: 打新
- mentionsNext: LayerZero, BTC, Starknet

## silentAccounts
- ran: true
- seen: 57
- sentToReview: 0
- admitted: 0
- skipped: 57（too_many_posts 53 / already_in_library 2 / not_new 1 / profile_unresolved 1）
- deferredHandles: ["Sunrise_DeFi"]（0 帖且粉丝门槛未满足/站点未确认存活，不送审、不收录；下一轮 plan --deferred 带上）
- lane: LayerZero
- index: 4
- userQuery: "LayerZero OFT"（2490%11=4，全栏轮换，不是只搜 Elysium/BNB/Robinhood）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users）
- 第二枪: 延期队列为空，search_posts_all mentions（mentionQuery start_time 2026-12-04T01:41:59Z）
- 静号路径未改轮次号、未改写历史卡

## 新收录
- herd（HERD / @0xforkd / 打新 / Robinhood Chain）
  - 官帖 https://x.com/0xforkd/status/2128888790085149103（2026-12-05 00:32 CST）称免费铸造申请已开放 72 小时（约至 12-08 00:32 CST）
  - Barn 持有者 GTD，Goat Street FCFS，其余做任务申请；Barn 另有 HERD 代币空投，并称游戏在路上
  - 官网 https://herd.quest/ 与申请页 https://herd.quest/apply 于 09:47 CST 均为 HTTPS 200，标题 HERD；静态短 SPA，siteXMutual=false
  - 本轮未单独读官号资料，未见 CA；focus=false；已写入 userFollowWatch 与 freeMintWatch
  - 开窗约 00:32 CST，本轮收录时已过首次 ≤2h，notifyReason 仅 new_admits

## 更新但不重推
- cashmere-mountain：同一条 03:11 CST 官帖 + 出售页仍 200；已通知，不重推
- yorakustudios：yoraku.xyz 仍 200，CTA 仍 Opening soon，Free Mint 站仍 Ahead
- citizens-rh：官网与 WL 页仍 200；第三方称已申请，未独立确认开铸
- agentcardshq：Season 2 销售已于 12-04 22:00 CST 开，窗口已过首次 ≤2h
- nillyfun：ZRO→Base USDC/ETH 兑出说明，不是新开盘
- asteroid-shiba：asteroidshiba.site 本轮 HTTPS 402 DEPLOYMENT_DISABLED；自称池 23:16 CST，尚未 ≤2h
- Canton/Glaze/TokenWorks 及 jose/bull/lol/ordvibe：刷 lastChecked。canton.network / playground.token.works / belikejose.cc / bulloncanton.cc / loloncanton.xyz 仍 200；glazecorp.io 仍 429；glaze.network 仍跳转出售页；ordvibehq.com 仍 200（售罄不重推）

## 明确不收录
- scrochrh：弱号且铸造已因滥用关闭
- circlexgems_：仅第三方合作提及
- GoodCoinRH / perptools / Universal_USDU：帖量过多，不够早
- RobinWifHat：旧币；预告铸造实为已在库的 ai-sloprh 合作
- neverfuckingtrade.com 看板项：本轮未见官方 X 命中，不批量收录
- Sunrise_DeFi：silent 延期，不送审

pushSha: e758136
