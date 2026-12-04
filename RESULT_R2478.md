# 早期打新雷达 R2478 RESULT

- time: 2026-12-05 04:27 CST（Asia/Shanghai）
- notify: true
- notifyReason: ordvibe 开盘翻转：官网前端 mintLive 于 2026-12-05 04:25 CST 到点后为真；Foundry 公售阶段标 Live。无新收录。cashmere-mountain 仍在已通知的 GTD 开售窗内（至 12-05 18:00 CST），不重推该窗。ordvibe 仍在已通知的首次 ≤2h 窗内（R2473 已通知该窗），本轮通知的是开盘翻转。
- docsSynced: true
- dsFallback: true（本轮零 X；开盘/站点事实由本地站点核验后撰写。DeepSeek 密钥仍为自 R2394 起无效，本轮未再打以免重复 401；本地兜底文案，未改用高成本模型）
- discordPeekDeferred: false（本轮为零 X 本地 Watch 轮未开浏览器；R2477 已由同期 Discord alpha 补漏于 04:12 CST 完成并推送，距本轮约 15 分钟，按近轮先例本轮不重复排队）
- newThisRound: （无）
- clearedPrevNewThisRound: citizens-rh, qubertxyz（R2477 本轮新，已清）
- le2hCurrent: cashmere-mountain（链上 GTD 已开至 12-05 18:00 CST，R2450 已通知）；ordvibe（档期 12-05 04:25 CST 已到点开闸，R2473 已作为首次 ≤2h 通知；本轮通知开盘翻转）
- firstTimeLe2h: （无）
- liveFlips: ordvibe
- xReads: 0
- xReadsMain: 0
- xReadsSilent: 0
- xReadsProbe: 0
- remainingBefore: 0
- remaining / remainingAfter: 0
- mode: zero-x
- softCap: 0
- minSpend: 0
- silentCap: 0
- ufAccountShard: 0
- ufCursor: 1586（本轮计划 1586 @TheSyndicateRH 起；零 X 未读，cursor 未前进）
- fatCursors: agentPad 471 / bnAgent 253 / elysium 367 / freeMint 150（本轮 zero-x，厚表冻结未刷）
- fatCursorsFrozen: true
- laneReads: layerZero=false tape=false giwa=false dogeEvm=false btc=false starknet=false（zero-x 按规定延后薄栏独立 KW）
- silentAccounts: ran=false seen=0 sentToReview=0 admitted=0 skipped=0（silentCap=0，未为静号打 X；R2446 留下的 deferredHandles 10 个原样保留）
- lastFullAfterReset: 2387（本轮不是重置后首轮全量补扫）
- sharedOccupancyBeforeProbe: 0（R2462 结束 remaining=0）
- sharedOccupancyDuring: 0
- xReads breakdown: zero-x，未打 X；must/UF/KW/mentions/silent 均未打
- mentionsThis: （延后；下一轮额度回升后仍轮换 BTC / Tape）
- candidateCount: 5558（本轮新增 0）
- pushSha: a0b683d (a0b683d1fe4f643e260ad81d61cb4629130474c8)
- note: 开跑时沿用 R2462 remainingAfter=0（22:36 CST 已确认耗尽），R2463–R2477 亦为零 X（其中 R2469、R2472、R2474、R2477 为 Discord 补漏，X 仍为 0）；现为 2026-12-05 04:27 CST，距 2026-12-05 08:00 CST 重置仍约 3.5 小时。按规则未做 X probe（zero-x 不为查额再打 X）。x_budget.py 0 于 2026-12-05 04:23 CST 确认 remaining=0、mode=zero-x、softCap=0、minSpend=0、silentCap=0。只做本地 Watch 修+官网复核+推送，不为凑 minSpend 打 X。

## 新收录
无。

## 重要更新
- **ordvibe** 本轮零 X 未拉官号。官网 ordvibehq.com 于 2026-12-05 04:25:26 CST 仍 HTTPS 200，标题仍为 VIBE CODERS: GENESIS | 150 Bitcoin Ordinals · Free Mint on F◉UNDRY。前端脚本 /assets/index-Bx1jY2Kv.js 仍写 wave1MintDateIso=2026-12-04T20:25:00Z、wave1MintLabel=DEC 4 · 12:25 PM PST（即 2026-12-05 04:25 CST）。官方判定 `function dd(d=Date.now()){return d>=new Date(te.wave1MintDateIso).getTime()}`，到点后核验 now>=该时间戳为真，前端会显示 F◉UNDRY FREE MINT LIVE NOW 与按钮「MINT FREE ON F◉UNDRY」。铸造页 https://ord.net/foundry/72c002ff-0cad-4ac3-984f-4051f5219d3e/vibe-coders-genesis 于到点后核验 HTTPS 200，标题 Vibe Coders: Genesis | Wave 01 Free Mint | ORD.NET Foundry；Public 阶段标 Live、价 FREE；已确认铸造 0/150，内存池 87 笔，剩余 63；公售倒计时约 23h 58m。已将状态改为 live。按开盘翻转通知。仍在已通知的首次 ≤2h 窗内（R2473 已通知该窗，约 02:25–06:25 CST）。
- **cashmere-mountain** 本轮零 X 未拉官号。出售页 mountain.cashmere.exchange 于 2026-12-05 04:24 CST 仍 HTTPS 200、标题 Mountain，静态 HTML 仍写 Actions open when the contracts are live。未再查链上已售份数。GTD 仍至 12-05 18:00 CST。仍在已通知的开售窗内，不重推。
- **wizpawfun** 本轮零 X。官网 wizpaw.fun 本轮未能打开：DoH A=31.220.55.35，直连真实 IP 仍 TLS 失败（curl 35 tlsv1 alert internal error）。未能复核是否仍写 not issued。沿用 R2462 22:34 CST 上次成功核验（当时尚未发行、无 CA，「Buy on Pons」aria-disabled）。约定 22:00 CST 已到，仍不能按已开盘翻转。≤2h 窗约至 12-05 00:00 CST，此前已出窗。R2455 已作为新收录并带出该窗，不重推。
- **keystrokenft** 本轮零 X 未拉官号。官网 keystrokenft.xyz 于 2026-12-05 04:24 CST 仍 HTTPS 200，标题 KEYSTROKE TERMINAL · Chapter 03。可见文案仍为 Mint free on OpenSea: 4 Dec · 14:00 UTC，并写「Holder mint open」「Mint your Terminal now」，指向 https://opensea.io/collection/keystroke-terminal 。免费，1 Syndicate = 1 Terminal，仅 gas，无公售。「Holder mint open」仍在 hidden 块。未点开 OpenSea 下单页核验。≤2h 窗约至 12-05 00:00 CST，此前已出窗。R2460 已通知开盘翻转，不重推。
- **pi-mint** 本轮零 X。官网仍 HTTPS 200，标题 Pi · 份额锻造；/api/progress 于 2026-12-05 04:24 CST 返回 started=true，currentShares=0，minterCount=0，窗口 21:00 CST 起至 12-07 21:00 CST，blockNumber=137442553。开窗已过 2 小时，本轮 le2h=false；锻造窗仍开。R2457 已通知开窗，不重推。
- **czcatz** 本轮零 X 未拉官号。约定 2026-12-04 20:00 CST 官方 Flap 已过，≤2h 窗约至 22:00 CST 此前已结束。仍无独立官网与官方 CA，未能核验是否已开盘，未把状态改为 live。R2450 已首次通知，不重推。
- **kitzyclubz** 本轮零 X 未拉官号。官网于 2026-12-05 04:24 CST 仍 HTTPS 200，标题 Kitzyclubz — Small paws. Big adventures.。可见文案仍写游戏在开发/预览中，未见铸造钟点或 22:00 快照文案，铸造钟点仍未官宣，不按 ≤2h，不重推。
- **satlings** 本轮零 X 未拉官号。官网 satlings.xyz 于 2026-12-05 04:24 CST 仍 HTTPS 200，标题匹配。页上仍写白名单免费、公售 6,000 sats，仍无明确铸造钟点，不是 ≤2h，不重推。
- **yorakustudios** 抽查官网 yoraku.xyz 于 2026-12-05 04:24 CST 仍 HTTPS 200，标题 Yoraku Studios，CTA 仍写 Opening soon，并见 Not issued yet；未见开盘翻转。R2461 已作为新收录通知，不重推。

Canton / Glaze / TokenWorks 已刷 lastChecked。canton.network、playground.token.works、belikejose.cc、bulloncanton.cc、loloncanton.xyz 均 HTTPS 200、标题匹配；glazecorp.io 与 www.glazecorp.io 本轮 429（Vercel Security Checkpoint），未能复核标题。glaze.network DoH A=165.140.157.13，仍 HTTPS 200 并跳转出售页（标题 Glaze.Network Is For Sale - Stan）。
