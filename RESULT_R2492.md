# RESULT R2492

- time: 2026-12-05 10:21 CST（Asia/Shanghai）
- notify: true
- notifyReason: new_admits（qubyt, pixel-puffins）
- dsFallback: true
- dsNote: DeepSeek HTTP 401 Authentication Fails, invalid api key (tail e5bb)；本轮探测仍 401（request_id 1466cc47-30c7-479b-8fdf-420992dd3ff2）；判断/文案本地兜底；未用高成本模型；密钥自 R2394 起无效
- discordPeekDeferred: false（R2491 已于 10:05 CST 做 Discord Peek；本轮为 X 扫描，同 R2489/R2490 处理，不立即补 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5574
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，R2450 已通知，本轮 MUST 再读到同一条 03:11 CST 官帖且出售页仍 200，不重推；≤2h 再通知窗口约自 16:00 CST 起）
- 未买未签未桥

## X 配额
- remainingBefore: 802
- remaining: 770
- remainingAfter: 770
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
- checkedAt: 2026-12-05 10:16 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 19（R2490 收工 remaining=828，R2491 Discord 公共读 7，其后至本轮探测前共享占用约 19）
- sharedOccupancyDuring: 2
- 计划来源: python3 scripts/x_budget.py remaining=802（探测 from:squeekchain 0 命中后 remaining=801，故 remainingBefore=802）。mode=ample，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 28 次：probe1 + UF2 + must2 + fat4 + thinWatch4 + thinKW6 + coreKW5 + thinMen3 + restMen1。静号 2 次在 softCap 外，合计 30。额度够且实际 xReads 未远低于 minSpend。

## 游标
- ufCursor: 1786（下一把 @Motherlode_fun；本轮原表 1736 @playraidfolk–1785 @pobbscai，unique=50，shardReads=2，wrap=false，nf=0）
- fatCursors: agentPad 622 / bnAgent 34（352 触到表尾后回绕 wrap=true）/ elysium 62 / freeMint 324
- 本轮 fat 分片：agentPad 582→622（oreautos→vaultcrackagent，skipped 0）；bnAgent 346→34 wrap=true（boosterpackhq→carlettarineb，skipped 0，表长 352）；elysium 22→62（mori_elysium→daimonshq，skipped 0）；freeMint 282→324（agentonlybsc→usecreedo，skipped 2）
- 薄栏 Watch 本轮全读，204 个新 handle 打成 4 条查询

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: LayerZero, BTC, Starknet
- mentionsRest: 台子/Meme
- mentionsNext: Tape/电路, GIWA, DogeEVM

## silentAccounts
- ran: true
- seen: 1
- sentToReview: 0
- admitted: 0
- skipped: 1（Sunrise_DeFi suspended）
- deferredHandles: []（已 suspended，不再延期）
- lane: Tape/电路
- index: 6
- userQuery: "TapeOut"（2492%11=6，全栏轮换，不是只搜 Elysium/BNB/Robinhood）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users；回退帖为 Tape 社区讨论，不当成静号官方新号送审）
- 第二枪: 延期队列非空，get_users_by_usernames Sunrise_DeFi；返回 User has been suspended，不送审、不收录、不再写入 deferredHandles
- 静号路径未改轮次号、未改写历史卡

## 新收录
- qubyt（Qubyt / @qubytfun / 台子/Meme / Starknet）
  - 官号 2026-12-04 20:55 CST 开号，本轮 2 粉、4 帖
  - 官帖 https://x.com/qubytfun/status/2129036437895233671（2026-12-05 10:13 CST）自称 Starknet 消费级发射台
  - 官网 https://qubyt.fun/ 于 10:21 CST HTTPS 200，标题 Qubyt — quantum launches on Starknet，与官推互证（siteXMutual=true）
  - 产品：一笔交易发币，100% 进入 STRK 配对 Ekubo 池且 LP 永久锁定；但官网写主网合约尚未部署、地址为占位、交易禁用，未见 CA
  - focus=false；已写入 userFollowWatch 与 starknetWatch；不是当前 ≤2h，也不是已开盘
- pixel-puffins（Pixel Puffins / @PixelPuffins_rh / 打新 / Robinhood Chain）
  - 官帖 https://x.com/PixelPuffins_rh/status/2128931935389147460（约 2026-12-05 03:18 CST）称 12 月 6 日在 Robinhood / OpenSea 免费铸造，供应 7472
  - 本轮经 @goofies_nft 转帖见到官帖；未单独读官号资料
  - 常见官网域名无法解析或超时，OpenSea 集合页 403，未见官网与 CA；siteXMutual=false
  - 与库内 puffin-rh（@PuffinRH，供应 555）同题材不同号，未证实同一团队
  - focus=false；已写入 userFollowWatch 与 freeMintWatch；铸日为 12-06，不是当前 ≤2h

## 更新但不重推
- cashmere-mountain：同一条 03:11 CST 官帖 + 出售页仍 200；已通知，不重推
- agenx：官帖再确认合约已上线并给出代币/铸造合约地址，开铸仍为 2026-12-07 00:00 CST；官网 agenx.app 仍 200；距开铸约 14 小时，不是当前 ≤2h，不重推
- Canton/Glaze/TokenWorks/jose/bull/lol、ordvibe：只刷 lastChecked（canton.network / playground.token.works / belikejose.cc / bulloncanton.cc / loloncanton.xyz / ordvibehq.com 仍 200；glazecorp.io 仍 429；glaze.network 仍跳转出售页）。不按站点易主重推

## 推送
- docsSynced: true（bash scripts/sync_docs_panel.sh）
- pushSha: ba730b1
