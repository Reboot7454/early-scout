# RESULT R2605

- round: 2605
- at: 2026-12-07 21:08 CST (Asia/Shanghai)
- notify: false
- notifyReason: 无新收录。Quantum Punks 公售已于 21:00 CST 到点，官方进度切换为 phase=public，minted 435/10000（confirmed 114，queued 184）；独立地址 chain tx_count=821，内存池未确认约 216 笔。白名单首次 ≤2h 已在 R2600 通知，到点出数已在 R2603 通知，公售到点属同一已通知日程，本轮只续报，不重推。Pi 份额锻造窗已到点结束但尚未 finalize（仍 10 份 / 1 个铸造地址）；BIBIAI、RuninAI 均为已通知窗口；Coffee Agents 官方免费截止已过但无法独立确认关窗，不重推。
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- discordPeekDeferred: true
- newThisRound: []
- le2h: [quantum-punks]
- firstTimeLe2h: []
- candidateCount: 5660
- officialAutoBuy: N/A

## alertMessage
（notify=false，不向用户推送）

【早期打新雷达 R2605】
无新收录，无需推送。
面板：https://reboot7454.github.io/early-scout/

## X quota / pacing
- remainingBefore: 0
- remainingAfterProbe: 0（先遇共享通道分钟级 429，不计读；随后日额探针被拒绝，不计读）
- remaining: 0
- xReads: 0（probe 0 + main 0 + silent 0）
- mode: zero-x
- softCap: 0
- minSpend: 0
- silentCap: 0（不计 softCap）
- ufAccountShard: 0
- startTime: 2026-12-07T06:00:00Z
- lastFullAfterReset: 2583（本轮不是重置后全量补扫）
- note: 开跑时先遇共享 X 通道分钟级 429（约至 21:05:18 CST 恢复，不计读数），随后探针 from:Enter_Elysium 被拒绝：日额 1000 已用尽，remaining=0，重置 2026-12-08 00:00 UTC = 2026-12-08 08:00 CST。相对 R2600–R2604 开跑已是 remaining=0，至本轮开跑（约 21:03 CST）仍未重置。探针被拒绝，不计 xReads。按硬规则零 X：只做本地 Watch 修 + 独立 HTTP 官网/进度/链上复核 + 推送。未为凑 minSpend 再打 X。

## laneReads
- LayerZero: false（zero-x 延期）
- Tape/电路: false（zero-x 延期）
- GIWA: false（zero-x 延期）
- DogeEVM: false（zero-x 延期）
- BTC: false（zero-x 延期）
- Starknet: false（zero-x 延期）
- kwCore打新: false（zero-x alloc kwCore=0，仍全 0）
- kwCore 挖矿: false（zero-x 延期）
- kwCore Elysium: false（zero-x 延期）
- kwCore 台子/Meme: false（zero-x 延期）
- kwCore GO盘: false（zero-x 延期）
- mentionsThin Tape/电路, GIWA, DogeEVM: false（zero-x 延期，mentionsNext 仍为这三栏）
- mentionsRest 打新: false（zero-x，mentionsNextRest 打新）

## cursors
- ufCursor: 1354 @zolva_agent 冻结（zero-x 未读分片）。R2599 已从 1329 @oxano_io 读到该终点；本轮保持对齐，避免下轮重读同一片。
- fatCursors: 冻结在 R2598 终点——agentPad 870 @CrawlersAgent；bnAgent 273 @baseddenim402；elysium 182 @usecarryfield；freeMint 370 @hokiseries

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- reason: silentCap=0（zero-x）
- 结转上一轮 deferredHandles 仍为 R2595–R2597 的 10 个（Starknet, starkpad, Raydium, Pumpfun, solarkdotfun, StarkWareLtd, circuitxtrade, Whiskrchain, GraffitiBLKCHN, magicking_），本轮未解析。silentRotation 指针未推进，仍停在 R2598 / index=2 / 台子/Meme / launchpad。

## admits / updates
- 无新收录。
- 刷新 quantum-punks：零 X 未读官号。官网 quantumpunks.fun 仍 HTTPS 200，标题 Quantum Punks · Bitcoin Ordinals。官方进度接口 https://progress.quantumpunks.fun/progress 于 2026-12-07 21:05:00 CST 报 minted 435 / 10,000（phase=public，confirmed 114，queued 184），相对 R2604 的 minted 17 / phase=wl 已切换到公售。今日 21:00 CST 公售已到点（核验时约 0.14 小时前），价仍 0.00005 BTC。独立复核官方铸造地址 bc1pyu3pj7zs64v5pgkk9fzwaa7te8gz7cpgw0zh44m2skxnfp99a6msltv9g7：mempool.space/blockstream 链上 tx_count=821（funded_txo 与 spent_txo 数量较大，不能直接等同铸造成交，以官方进度为准）；内存池未确认约 216 笔。最早确认块仍为 979155（20:00:19 CST）；本轮另见块 979159（21:04:35 CST）的新确认。白名单首次 ≤2h 已在 R2600 通知，到点出数已在 R2603 通知，公售到点属同一已通知日程，本轮只续报，不重推。卡片 status 仍为 live；schedule.status=live，officialPhase=public，freeMintLIVE=false（公售为付费 0.00005 BTC），le2h=true（公售开后仍在 2 小时内）。
- 刷新 bibi-ai：官网 bibiai.meme 仍 HTTPS 200，页上仍写「BNB Chain · BIBIAI 铸造已开启」。距 15:44 CST 已通知开窗约 5.41 小时，已离开 ≤2h 通知窗，不重推。
- 刷新 runin-ai：官网 runinai.com 本轮 curl TLS 握手失败（unexpected eof），与 vee2 同类，未改判下线。每日 20:00 CST 窗口仍按已知日程。今日日常窗已到点，但是已通知的已知日常窗，不是新的首次 ≤2h，不重推。
- 刷新 pi-mint：官网 mintagent.meme 仍 HTTPS 200，标题 Pi · 份额锻造。/api/progress 报 started=true、currentShares=10、minterCount=1、isFinalized=false、isSuccess=false、timeLeft=0。窗已于 2026-12-07 21:00 CST 到点结束，但尚未 finalize，份额仍为 10/10000、铸造地址 1 个。该开窗已在更早轮次通知，不是新的首次 ≤2h 窗，不重推。
- 刷新 coffee-agents：官网 coffeeagents.netlify.app 仍 HTTPS 200，标题 Coffee Agents — Mint。静态页仍写 mint closes（December 7），无实时已领计数。官方免费窗截止 20:00 CST 已过约 1.14 小时，本轮无法独立确认是否已关窗或付费阶梯是否开启。此前已是 LIVE 并已通知，不重推。
- 刷新 jumak-sanjeok：既有记录为每日结果 12:30 UTC / 20:30 CST。今日 20:30 CST 档已过，零 X 未核官帖。属每日节奏，不是新的铸造窗，不按新窗推送。下一档约为 2026-12-08 20:30 CST。
- 刷新 coinop-tape：站点 1-2-441.tapekit.org 仍 HTTPS 200，标题 tape://。Tournament #3 报名截止仍为今日 22:00 CST，不是主网免费 mint/开盘窗，不按开铸通知。
- 轻刷 lastChecked（均独立 HTTP，无 X）：kitzyclubz（仍 200，未见新钟点）、void-giwa（仍 200）、starkpad-fun（仍 200，本轮未解析到 title，无新精确钟点）、vee2（本轮 TLS unexpected eof，未改判下线）、nova-starknet（仍 200）、ordvibe（仍 200，Wave 02 仍 12 月 15 日）、qwoop（仍 200）、hatchpad（pages.dev 仍 200，标题 HATCHPAD；hatchpad.fun 仍 525）、hermes-liquid（仍 200，已 live 续报）、tapefomo（仍 200、COMING SOON）、satlings（仍 200，售罄不重推）、montra-bot（仍 200）。Canton/Glaze/TokenWorks 刷 lastChecked；canton.network 仍 200，playground.token.works 仍 200，glazecorp.io 仍 429，belikejose.cc 仍 200。

## push
- pushSha: 56f346f1fbbfda52693b0bc864fae8322f41dfa6
- dataCommit: 56f346f R2605: watchlist refresh, zero-x local site recheck
- remote: origin/main 已推送 (3a43745..56f346f)
- 面板：https://reboot7454.github.io/early-scout/
- docsSynced: true（精简面板 docs/data.json cands=545，含 quantum-punks / pi-mint）
