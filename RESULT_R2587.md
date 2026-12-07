# RESULT R2587

- round: 2587
- time: 2026-12-07 10:45:52 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 717
- remaining: 684
- xReads: 33
- xReadsMain: 30
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 776 @AiPullpad
- ufShard: 704 @BSCAgentAI → 775 @CrimeCoin_PF（unique=50，wrap=false；跳过 21 个已知 NF/suspended；下一 cursor 776 @AiPullpad）
- fatCursors: agentPad 577 @Bagent_binance / bnAgent 272 @PepeAgentbnb / elysium 342 @escragents / freeMint 18 @BNBanksAgentic（wrap）
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsNext: BTC, Starknet, LayerZero
- mentionsNextRest: 台子/Meme
- coreKwThis: 打新, Elysium, GO盘, 挖矿
- coreKwDeferred: [台子/Meme]
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: 新收录 vee2（@vee2fun）。Satlings 12:00 CST 公售窗已在 R2586 通知，本轮不因同一窗重推。
- newThisRound: [vee2]
- le2h: [satlings]
- firstTimeLe2h: []（satlings-2026-12-07-1200 已在 R2586 通知）
- openedThisRound: []
- candidateCount: 5653
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: 6964ed11d5a1fc4dbd95438427da4e48414ab489
- focusBanRespected: true
- fatFrozen: 历史残留标志未再冻结游标；本轮继续从 R2586 游标推进。

## laneReads
- userFollowWatch shard: ran（2 reads；704 @BSCAgentAI 起，跳过 21 个已知 NF/suspended，取 50 unique，止 775 @CrimeCoin_PF，cursor 前进至 776 @AiPullpad，wrap=false）
- must/≤2h: ran（2 reads）
- thinWatch: ran（8 batches / 210 unique；qlen≤512 无法压进更少批次，全读优先于 softCap；NF TapeFractal）
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran
- thinKW BTC: ran
- thinKW Starknet: ran
- fat agentPad: ran（548 @patchagentbnb → next 577 @Bagent_binance，n=26，1 read）
- fat bnAgent: ran（243 @VAULT_GENT → next 272 @PepeAgentbnb，n=25，1 read）
- fat elysium: ran（317 @shroomsdotfun → next 342 @escragents，n=25，1 read）
- fat freeMint: ran（576 @Kuroshironft → wrap next 18 @BNBanksAgentic，n=25，1 read）
- coreKW 打新: ran
- coreKW Elysium: ran（补上轮延期）
- coreKW GO盘: ran
- coreKW 挖矿: ran
- coreKW 台子/Meme: deferred（本轮 4 条核心栏已含打新与补扫 Elysium）
- mentionsThin Tape/电路: ran
- mentionsThin GIWA: ran
- mentionsThin DogeEVM: ran
- mentionsRest 挖矿: ran

## silentAccounts
- ran: true
- seen: 62
- sentToReview: 0
- admitted: 0
- skipped: 62
- deferredHandles: []
- skipReasons: {too_many_posts: 54, already_in_library: 7, protected: 1}
- lane: 台子/Meme
- index: 2
- userQuery: launchpad
- reads: 2
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions（上一轮队列已空）
- note: index=2 台子/Meme，userQuery「launchpad」，全栏轮换未锁在 Elysium/BNB/Robinhood。search_users 不可用，第一枪 fallback 为 search_posts_all「launchpad」。第二枪搜别人帖里的 @。filter 未见 0 帖膨胀壳。payload 在 /tmp 与 _r2587_x，未提交。未改轮次号逻辑、未改写历史卡正文。

## 新收录
- vee2 / @vee2fun / https://vee2.fun/（台子/Meme，zoneOf=meme，focus=false）
  - 开号 2026-12-01 20:01 CST，本轮约 37 粉 / 63 帖。
  - 官网 HTTPS 200，标题 vee2 - two-step bonding curve；资料栏 t.co 解析到官网，页内回链 https://x.com/vee2fun（siteXMutual=yes）。
  - 两段式 bonding curve：Step 1 约 $5k–$18k，Step 2 至 $99k 后锁池；支持 Solana / Robinhood Chain / Elysium / BNB（可用 Phantom）。未把该卡标进 Elysium 栏，避免多链发币台占栏。
  - 10:15 CST 官帖 https://x.com/vee2fun/status/2129761563946946977 称 Robinhood Chain 股票配对盘已上线。
  - 官网 $VEE2 仍写 CA coming soon，资料栏地址未核验，不当作官方合约。非免费 mint。已挂入 userFollowWatch。

## 明确跳过
- DramaChain3 / dapp.dramachain.io：官网 200，但已上线约 12 天，非早期。
- FCAKEMemecoin：未见已确认官网（fair-launch 链接 403），泛 Solana meme + NFA。
- TradeRivolt：仅第三方转帖，站点超时/SSL 失败。
- 静号路径 62 个均为 too_many_posts / already_in_library / protected，0 送审。

## 库内刷新（不重推）
- Satlings：公售仍为今日 12:00 CST（核验时约 1.24 小时后），官网与 /check 仍 200。@UnseenOrdo 10:28 CST 提醒免费名额 04:00 UTC 到期。同一公售窗已在 R2586 通知，不重推。
- Pixel Puffins：10:16 CST 官帖 3,902 / 7,472 minted，Instant reveal 仍在。开铸窗此前已通知，不重推。
- qubyt：10:23 CST 官帖称主网上线不到 24 小时，回购/销毁进度更新。不是新的首次开盘窗，不重推。
- HOKORI QUANTUM：10:12 CST 庆祝 500 粉。不是新铸窗，不重推。
- Canton / Glaze / TokenWorks：canton.network 200；glaze.network 仍为 Stan 待售页；glazecorp.io 429；playground.token.works 200。只刷 lastChecked。

## xQuota 说明
R2587 为重置后本配额日第五轮（R2583 已做 post-reset-full，勿再全量补扫），mode=ample。
探针 earlyscoutquota_r2587 已预先消耗 1 读，remainingAfterProbe=716，remainingBefore=717（相对 R2586 收工 746 约有 29 的共享占用）。
主路径 30 次（UF2+must2+thinWatch8+fat4+kwThin6+kwCore4+mentionsThin3+mentionsRest1）；thinWatch 因 qlen≤512 需 8 批全读，因而主路径略超 softCap 28，未砍栏、未砍打新。核心栏含打新，并补上轮延期的 Elysium。静号 2 次在 softCap 之外。无额外核验读。收工 remaining 684/1000（算术 717-33=684）。

## alert
【早期打新雷达 R2587】
新收录 vee2（@vee2fun）：两段式 bonding curve 发币台，官网 vee2.fun 已开（与官推互证）。支持 Solana / Robinhood / Elysium / BNB；本轮官帖称 Robinhood Chain 股票配对盘已上线。非免费 mint，$VEE2 合约官网仍写 coming soon。
Satlings 今日 12:00 CST 公售窗已在上一轮通知，本轮不重复推送。
面板：https://reboot7454.github.io/early-scout/
