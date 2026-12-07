# RESULT R2588

- round: 2588
- time: 2026-12-07 11:24:17 CST (Asia/Shanghai)
- mode: ample
- remainingBefore: 653
- remaining: 617
- xReads: 33
- xReadsMain: 30
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufCursor: 844 @hongbao_agents
- ufShard: 776 @AiPullpad → 843 @Agent_KILLERDOG（unique=50，wrap=false；跳过 18 个已知 NF/suspended；下一 cursor 844 @hongbao_agents）
- fatCursors: agentPad 607 @useampad / bnAgent 297 @coinfinfun / elysium 367 @Ported_Finance / freeMint 57 @glyphmind
- mentionsThis: BTC, Starknet, LayerZero
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 打新
- coreKwThis: 打新, 台子/Meme, GO盘, 挖矿
- coreKwDeferred: [Elysium]
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: 新收录 qubit-pad（@QubitPadSolana）与 qwoop（@qwoopfun）。Satlings 今日 12:00 CST 公售窗已在 R2586 通知，本轮不重复推送。
- newThisRound: [qubit-pad, qwoop]
- le2h: [satlings]
- firstTimeLe2h: []（satlings-2026-12-07-1200 已在 R2586 通知）
- openedThisRound: []
- candidateCount: 5655
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: f8363be4fdf38741ca6cbbf652e58fc6f76c6094
- focusBanRespected: true
- fatFrozen: 历史残留标志未再冻结游标；本轮继续从 R2587 游标推进。

## laneReads
- userFollowWatch shard: ran（2 reads；776 @AiPullpad 起，跳过 18 个已知 NF/suspended，取 50 unique，止 843 @Agent_KILLERDOG，cursor 前进至 844 @hongbao_agents，wrap=false）
- must/≤2h: ran（2 reads；本轮 must 含 @vee2fun）
- thinWatch: ran（8 batches / 208 unique；qlen≤512 无法压进更少批次，全读优先于 softCap；NF TapeFractal；12 dups）
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran
- thinKW BTC: ran
- thinKW Starknet: ran
- fat agentPad: ran（577 @Bagent_binance → next 607 @useampad，n=26，1 read）
- fat bnAgent: ran（272 @PepeAgentbnb → next 297 @coinfinfun，n=25，1 read）
- fat elysium: ran（342 @escragents → next 367 @Ported_Finance，n=25，1 read）
- fat freeMint: ran（18 @BNBanksAgentic → next 57 @glyphmind，n=25，1 read）
- coreKW 打新: ran
- coreKW 台子/Meme: ran（补上轮延期）
- coreKW GO盘: ran
- coreKW 挖矿: ran
- coreKW Elysium: deferred（本轮 4 条核心栏已含打新与补扫 台子/Meme）
- mentionsThin BTC: ran
- mentionsThin Starknet: ran
- mentionsThin LayerZero: ran
- mentionsRest 台子/Meme: ran

## silentAccounts
- ran: true
- seen: 18
- sentToReview: 0
- admitted: 0
- skipped: 18
- deferredHandles: []
- skipReasons: {too_many_posts: 17, already_in_library: 1}
- lane: GO盘
- index: 3
- userQuery: GO launch
- reads: 2
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions（上一轮队列已空）
- alreadyInLibrary: [gangdotfun]
- note: index=3 GO盘，userQuery「GO launch」，全栏轮换未锁在 Elysium/BNB/Robinhood。search_users 不可用，第一枪 fallback 为 search_posts_all「GO launch」。第二枪搜别人帖里的 @。filter 未见 0 帖膨胀壳。payload 在 /tmp 与 _r2588_x，未提交。未改轮次号逻辑、未改写历史卡正文。

## 新收录
- qubit-pad / @QubitPadSolana / https://qubitpad.fun/（台子/Meme，Solana，zoneOf=meme，focus=false）
  - 开号 2026-12-05 12:29:49 CST，本轮 0 粉 / 1 帖 / 关注 2。
  - 首帖 11:16:50 CST https://x.com/QubitPadSolana/status/2129777123875512677：自称搭在 IBM ibm_kingston（156 qubits）上的 Solana memecoin 发射台，一币一 qubit，整点测量，读 1 分奖池。
  - 资料栏无网站。独立打开 qubitpad.fun HTTPS 200，标题 Qubit Pad，文案与首帖一致。页内 x.com 仅出现在发币表单校验与分享 intent，未回链 @QubitPadSolana（siteXMutual=no）。qubit.fun 是无关落地页。
  - 无已核验代币合约。非免费 mint。已挂入 userFollowWatch。
- qwoop / @qwoopfun / https://qwoop.fun/（台子/Meme，Algorand，zoneOf=meme，focus=false）
  - 官网 HTTPS 200，标题 “Qwoop: trade any Algorand token, launch your own”；页内 twitter:site 为 @qwoopfun（siteXMutual=yes）。
  - 可交易任意已有 Algorand 代币（Tinyman v2），也可一笔发自己的币；约 28 秒同价窗口，LP 永久锁定。
  - 本轮未见官号自己的帖；信号来自第三方 @crypto_universo（https://x.com/crypto_universo/status/2129773804541112798，称数小时前出现）。未读到粉数/开号时间。
  - 无已核验平台币合约。非免费 mint。已挂入 userFollowWatch。

## 明确跳过
- cubits / www.cubitsrh.xyz：官网仍 DEMO MODE（no contract connected yet），倒计时 MINT STARTS IN --，0 / 2,222。第三方称今日 13:00 UTC 开铸，官网未给出此时钟，不按官方窗处理，也不是 ≤2h。
- quantum-punks：官网仍 Not started，WL 20:00 CST / 公售 21:00 CST，核验时距 WL 约 8.6 小时，尚未进入 ≤2h，不提前通知。
- theeyesbtc：铸造仍写 12 月 8 日、无精确时钟；本轮仅见对 @hoopaverse 的互动。
- algopad.fun / @algopaddotfun：仅第三方代币讨论，不足以作为早期官方新卡。
- Elyon_Chain / hoopaverse 等：第三方或互动帖，不是本轮可收的早期官方新卡。
- 静号路径 18 个均为 too_many_posts / already_in_library（@gangdotfun），0 送审。

## 库内刷新（不重推）
- Satlings：公售仍为今日 12:00 CST（核验时约 0.60 小时后）。10:59 CST 官帖最后提醒：免费白名单领取 04:00 UTC 截止，未领名额滚入公售；检查 satlings.xyz/check，铸造 satsea.xyz/collection/237。官网与 /check 仍 HTTPS 200。同一 12:00 CST 公售窗已在 R2586 通知，不重推。
- vee2：11:10 CST 官帖公布 $VEE2 回购销毁（本笔 292,119，累计 25,254,503，约 2.53% 供给）及自称 CA BCxcMGm48WrXJeRV9PpsWn8xne3cS5FXpYLdp6bXNsMU（本轮未独立链上复核）。vee2.fun 本轮 SSL UNEXPECTED_EOF。不是新的首次开盘窗，不重推。
- runin-ai：10:53 CST 官帖再次提到 $RMINE 每日 20:00 CST 的已知 Agent ID PoW 挖矿窗。不是新的首次开盘，不重推。
- Canton / Glaze / TokenWorks：canton.network 200；glaze.network 仍为 Stan 待售页；glazecorp.io 429；playground.token.works 200。只刷 lastChecked。

## xQuota 说明
R2588 为重置后本配额日第六轮（R2583 已做 post-reset-full，勿再全量补扫），mode=ample。
探针 earlyscoutquota_r2588 已预先消耗 1 读，remainingAfterProbe=652，remainingBefore=653（相对 R2587 收工 684 约有 31 的共享占用）。
主路径 30 次（UF2+must2+thinWatch8+fat4+kwThin6+kwCore4+mentionsThin3+mentionsRest1）；thinWatch 因 qlen≤512 需 8 批全读，因而主路径略超 softCap 28，未砍栏、未砍打新、未砍 UF。核心栏含打新，并补上轮延期的 台子/Meme；Elysium 核心栏本轮延期。静号 2 次在 softCap 之外。无额外核验读。收工 remaining 617/1000（算术 653-33=620，跑中另有约 3 的共享占用）。

## alert
【早期打新雷达 R2588】
新收录 2 个：Qubit Pad（@QubitPadSolana / qubitpad.fun），自称搭在 IBM ibm_kingston 真量子机上的 Solana memecoin 发射台，开号约 2 天、0 粉，官网文案与首帖一致，页内未回链官推；Qwoop（@qwoopfun / qwoop.fun），Algorand 发币与交易台，官网已开且与官推互证，约 28 秒同价窗口、LP 永久锁定。均非免费 mint。
Satlings 今日 12:00 CST 公售窗已在 R2586 通知，本轮不重复推送。
面板：https://reboot7454.github.io/early-scout/
