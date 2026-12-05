# RESULT R2497

- time: 2026-12-05 12:10 CST（Asia/Shanghai）
- notify: true
- notifyReason: new_admits（hydelayer, pumpstark, qstark）
- dsFallback: true
- dsNote: DeepSeek HTTP 401 Authentication Fails, invalid api key (tail e5bb)；本轮未再打密钥，沿用同日 R2494/R2493 探测仍 401（request_id 50fd36ab-2e0f-4f92-99d4-e215fb416b30 / 1466cc47-30c7-479b-8fdf-420992dd3ff2）；判断/文案本地兜底；未用高成本模型；密钥自 R2394 起无效
- discordPeekDeferred: false（R2496 已于 12:02–12:04 CST 做 Discord alpha 补漏，无新收录；本轮为 X 扫描，不立即再 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5582
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，此前已通知，本轮 MUST 再读到「GTD ends and WL FCFS in 15 hours」旧帖且窗未变，不重推；≤2h 再通知窗口约自 16:00 CST 起）
- 未买未签未桥
- pushSha: 7be2cc0
- numberingNote: 12:00 CST 例行开跑时仓库仍是 R2495；信号拉取期间 R2496 Discord 补漏（无新收录，12:04 CST，pushSha 91590e2）已先推上 main，故本轮 X 扫描编号改为 R2497，未改写 R2496 历史卡或 RESULT。

## X 配额
- remainingBefore: 625
- remaining: 593
- remainingAfter: 593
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
- checkedAt: 2026-12-05 12:00 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 30（R2495 收工 remaining=655，至本轮探测前共享占用约 30）
- sharedOccupancyDuring: 2（625−30−2=593）
- 计划来源: python3 scripts/x_budget.py remaining=625（探测 from:squeekchain start 2026-12-04T16:00:00Z，0 命中后 footer 624/1000，故 remainingBefore=625）。mode=ample，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 28 次：probe1 + UF2 + must2 + fat4 + thinWatch4 + thinKW6 + coreKW5 + thinMen3 + restMen1。静号 2 次在 softCap 外，无额外核实读，合计 30。额度够且实际 xReads 未远低于 minSpend。六条薄栏独立关键词均已跑（DogeEVM、Starknet KW 0 命中仍计 laneReads=true；核心栏挖矿 0 命中；fat_elysium 本分片 0 命中）。

## 游标
- ufCursor: 1936（下一把 @bawspad；本轮原表 1886 @justheadzhq 起 unique=50，shardReads=2，wrap=false，skipped 0）
- fatCursors: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444
- 本轮 fat 分片：agentPad 702→743（nectarfunxyz–capybarao_nft，kept 40，skipped 1 NF，next @bnbroster）；bnAgent 115→175（handln–agentbond_fun，kept 40，skipped 20 NF，next @agentixstudio）；elysium 142→183（standssocial–usecarryfield，kept 40，skipped 1 与 must @enter_elysium 去重，next @cloakonelysium）；freeMint 404→444（agntx_hq–chaoticordernft，kept 40，skipped 0，next @justheadzhq）
- 薄栏 Watch 本轮全读，unique 202 打成 4 条查询（51/51/50/50），skipped 43（去重/NF）

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: 台子/Meme
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 挖矿（本轮 rest 已跑 台子/Meme）

## silentAccounts
- ran: true
- seen: 24
- sentToReview: 2
- admitted: 2（pumpstark, qstark）
- skipped: 22（官方 silent_accounts.py filter 把 @PumpStarkfun（14 帖）和 @qSTARKfun（4 帖）标成 too_many_posts，原始 sentToReview=0 / skipped=24；本地复核仍送审并收录，因二者均为昨日/今日开号的官方发射台且官网已确认存活。其余 skipReasons：too_many_posts 20 + already_in_library 2（@qubytfun / @everytradepays））
- deferredHandles: []
- lane: Starknet
- index: 10
- userQuery: "Starknet mint"（按本轮扫描计划 2496%11=10 取栏，编号让给已推上的 Discord R2496 后未重打 X；全栏轮换，不是只搜 Elysium/BNB/Robinhood）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users）
- 第二枪: 延期队列为空，search_posts_all has:mentions (Starknet OR Bramble) (mint OR launchpad) -is:retweet
- 静号路径未改轮次号、未改写历史卡。hydelayer 走主路径核心栏（kwCore_Elysium）收录，不计入静号 admitted

## 新收录
- hydelayer（HYDE / @hydelayer / Elysium）
  - 官号 2026-11-30 05:49 CST 开号，本轮 294 粉 / 145 帖，xUserId 2127157906172727296
  - 官网 https://hydelayer.xyz/ 200，标题 HYDE，页内称 $HYDE is live on Montra；官帖 https://x.com/hydelayer/status/2129063220220457094（2026-12-05 12:00 CST）自称 Elysium 隐私层
  - 资料栏 t.co 指向 hydelayer.xyz，静态页未见回链官推；本轮未独立核到 CA
  - focus=false；已写入 userFollowWatch 与 elysiumWatch；不是当前 ≤2h
- pumpstark（PumpStark / @PumpStarkfun / 台子/Meme · Starknet）
  - 官号 2026-12-05 00:59 CST 开号，本轮 20 粉 / 14 帖，xUserId 2128896876841934848
  - 官网是 https://starkpump.fun/（pumpstark.fun 本轮 DNS 失败），200，标题 PumpStark，页内回链 https://x.com/PumpStarkfun，自称可用 SOL 在 Starknet 发币，已有 5 个代币上线
  - 官帖 https://x.com/PumpStarkfun/status/2128915086173684080（2026-12-05 02:11 CST）
  - Official CA BjGg6BLHs48mX6df9nLQZUDRYNSDiyXNq1FeNd8zpump（caUnverified=true）
  - 经静号 Starknet 提及路径收录；focus=false；已写入 userFollowWatch 与 starknetWatch；不是当前 ≤2h
- qstark（qSTARK / @qSTARKfun / 台子/Meme · Solana）
  - 官号 2026-12-04 20:04 CST 开号，本轮 14 粉 / 4 帖，xUserId 2128822286656434177
  - 官网 https://qstark.fun/ 200，标题 qSTARK，自称在 pump.fun 上发币并给每币加可撤销金库，启动费约 0.02 SOL
  - 官帖 https://x.com/qSTARKfun/status/2128826606806245588（2026-12-04 20:19 CST）
  - 名称虽带 STARK，但是 Solana/pump.fun 产品，未进 Starknet 栏，也未标 Elysium；页内 CA 复制按钮为空
  - 经静号 users-fallback（search_posts_all "Starknet mint"）路径收录；focus=false；已写入 userFollowWatch；不是当前 ≤2h

## 已知卡 / 跳过
- cashmere-mountain：仍 le2h=true，GTD 至 18:00 CST，本轮不重推
- agenx：仍指向 2026-12-07 00:00 CST，非 ≤2h
- agentorb-live：小时窗此前已通知，不重推
- agentlabchain：仍指向 12-10
- degen-disorder：doors 2026-12-06 06:10 CST，非 ≤2h
- ordvibe：已售罄 / Wave 02 Dec 15
- HonestBull「mint now open」仍拒绝（自 R1921 起已关闭）
- qubyt / @qubytfun：已在库（R2492）
- @StarkLaunchy：已在库（R310）
- rgbhorse：已在库
- tastyco_io：过晚（2025-03-17 开号，5516 粉 / 829 帖，tastyco.io 本轮 CF 403），不收录
- Canton / Glaze / TokenWorks：本轮刷新 lastChecked；canton.network 200，glazecorp.io 429，playground.token.works 200

## 站点抽查
- hydelayer.xyz 200
- starkpump.fun 200（pumpstark.fun DNS 失败）
- qstark.fun 200
- canton.network 200
- glazecorp.io 429
- playground.token.works 200

## alert
【早期打新雷达 R2497】
本轮新收录 3 个：PumpStark（@PumpStarkfun，Starknet 发射台，官网 starkpump.fun 已开，可用 SOL 发币，官方面显示已有 5 个代币上线）、qSTARK（@qSTARKfun，Solana 发射台，官网 qstark.fun 已开，自称每币带可撤销金库，不要误标 Starknet 栏）、HYDE（@hydelayer，Elysium 隐私层，官网 hydelayer.xyz，$HYDE 自称已在 Montra 上线）。均非当前 ≤2h 铸造窗。
面板：https://reboot7454.github.io/early-scout/
