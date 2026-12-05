# RESULT R2526

- completedAt: 2026-12-05 23:11:45 CST
- mode: zero-x
- notify: false（无新收录。R2525 Discord 补漏已收录 kitsusocietyrh / qshift100 并已通知，本轮只清「本轮新」标记，不重推。hopburrow $HOPBR 开盘 2026-12-06 00:00 CST / 16:00 UTC 仍在 ≤2h，已在 R2524 首次通知，不重推。Quantrigg $QTRIGG 开盘钟点今日 23:00 CST / 15:00 UTC 已过，已在 R2521 首次通知，不重推。Cashmere 公开售已在 R2514 通知且已过钟点。推送见 pushSha）
- notifyReason: zero-x local recheck after origin R2525 Discord peek; no new admits; hopburrow still <=2h already notified in R2524; quantrigg open clock passed, already notified in R2521; R2525 admits already notified
- newThisRound: []
- clearedPrevNewThisRound: ["kitsusocietyrh", "qshift100"]
- dsFallback: true（本轮零 X；开盘/站点事实由本地与独立 HTTP 站点核验后撰写。DeepSeek 密钥仍为自 R2394 起无效，本轮未再打以免重复 401；本地兜底文案，未改用高成本模型。）
- docsSynced: true
- discordPeekDeferred: false（R2525 已于 23:07 CST 做过 Discord 补漏）
- candidateCount: 5611（本轮新增 0；库内比 R2524 多出的 2 张为 R2525 已收录）
- lastFullAfterReset: 2387
- panel: https://reboot7454.github.io/early-scout/
- pushSha: 90cf884（data/docs 90cf884）

## X 配额
- remainingBefore: 0（x_budget.py 按上一轮 X 雷达 R2519 已用尽的日额给出 0；日额重置 2026-12-06 08:00 CST。本轮未再打 X 探测）
- remaining / remainingAfter: 0
- xReads: 0（xReadsMain=0，xReadsSilent=0，xReadsProbe=0）
- mode: zero-x
- softCap: 0
- minSpend: 0
- silentCap: 0
- ufAccountShard: 0
- eveningReserve: 0
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 0（自 R2519 收工 remaining=0 起日额仍为 0；R2520/R2523/R2525 Discord 补漏用公共 X 核短名单，未改 x_budget）
- sharedOccupancyDuring: 0
- 主路径 0 次：按 remaining=0 规则只做本地 Watch 核验 + 官网复核 + 推送；厚表分片冻结；薄栏独立 KW、核心栏 KW 与 mentions 全部延后。不为凑 minSpend 再打 X。

## 游标与栏
- ufCursor: 2505 @AgentDragons09（本轮零 X 未读分片，cursor 未前进。UF_LEN=2964，含 R2523 已挂的 3 个新号与 R2525 已挂的 2 个新号）
- fatCursors 冻结: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444
- laneReads: LayerZero=false Tape/电路=false GIWA=false DogeEVM=false BTC=false Starknet=false（zero-x 延后）
- coreKwDeferred: 打新, 挖矿, 台子/Meme, GO盘, Elysium
- mentionsDeferred: true（mentionsNext 仍 LayerZero / BTC / Starknet；mentionsNextRest 台子/Meme）

## silentAccounts
- ran: false
- seen: 0 / sentToReview: 0 / admitted: 0 / skipped: 0
- silentCap=0，未打静号 X。若有额度，本轮 silentRotation 按 R2526 index=7 会轮到「GIWA / GIWA launch」，但因 silentCap=0 未跑。

## Watch 修
- 无漏挂。R2525 新卡已挂：kitsusocietyrh @KitsuSocietyRH → UF；qshift100 @Qshift100 → UF。R2523 新卡仍挂：quantriumlab / noticraai / actuallytandem → UF。本轮未改名单、未改历史卡正文、未标焦点。开跑前曾与另一号并行写出未推送的冲突 R2525 zero-x，已丢弃未推送提交并改在 origin R2525 之上跑本轮，未覆盖对方的 Discord 补漏。

## 窗口复核（仅官网，未拉官帖）
- hopburrow：开盘仍 2026-12-06 00:00 CST（16:00 UTC）。官网仍 200，标题 Hopburrow · Carrot farming on Robinhood Chain，页上仍写 $HOPBR CA Coming soon · launching on Pons。核验时 2026-12-05 23:11:45 CST，仍在 ≤2h（通知窗约自 22:00 CST 起），已在 R2524 首次通知，不重推。le2h=true。
- quantrigg：开盘仍按既有官宣为今日 23:00 CST（15:00 UTC），核验时已过钟点。本机 urllib/curl 对本域 TLS unexpected eof；经独立 HTTP 复核，官网与 /app 均仍 200，主站标题 Quantrigg ($QTRIGG) · one order, two triggers for Pons coins，/app 标题 App · Quantrigg，导航仍写 CA at launch（title: The $QTRIGG address is published at token launch），质押文案仍写 Staking opens at token launch。页上既有订单簿/质押/分账合约地址未变，静态 HTML 未见新的代币 CA。已在 R2521 首次通知，不重推。le2h=false。
- cashmere-mountain：出售页仍 HTTPS 200、标题 Mountain，仍写 Actions open when the contracts are live。已过 19:00 公开售钟点且已在 R2514 通知，不重推。le2h=false。
- satlings：公开铸仍 2026-12-07 00:00 CST。官网仍 200，标题 Satlings — born inside a satoshi. awakened by rgb.，页上仍写 block 979,000 carries 300 spots。非 ≤2h。
- agenx：开铸仍 2026-12-07 00:00 CST。官网仍 200，页上仍写 Mint opens 6 December, 16:00 UTC。非 ≤2h。
- qubyt：官网仍 200，仍写主网合约未部署、交易禁用。无精确钟点，非 ≤2h。
- belief-nft：白名单页仍 200、标题 BELIEF — Whitelist。开铸钟点仍未公布（页上仅 Coming soon 04 Mint day），非 ≤2h。
- universalcapy：开窗仍 2026-12-06 22:00 CST。非 ≤2h。
- theeyesbtc：本机 urllib/curl 对本域 TLS unexpected eof；经独立 HTTP 复核，官网仍 200、标题 The Eyes Are Always Watching；白名单页 /whitelist/ 亦 200，标题 Whitelist | The Eyes。本轮静态壳较短未见新钟点；既有记录仍为 Tuesday Dec 8。非 ≤2h。
- pixel-puffins：仍为 12 月 6 日 RH/OpenSea 免费铸造，未见确切钟点。OpenSea 合集页 https://opensea.io/collection/pixel-puffins 仍 200，标题 Pixel Puffins - Collection | OpenSea。非 ≤2h。
- blockpay-genesis：官网仍 200。付费铸截止钟点已过。R2269 已提醒，不按关窗重推。

## 软债
- Canton / Glaze / TokenWorks lastChecked 已刷至 2026-12-05 23:11:45 CST
- https://www.canton.network/ 仍 HTTPS 200，标题 Canton Network | The Public Blockchain for Finance
- https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks
- jose https://belikejose.cc/ 仍 200、标题 JOSÉ | Be like José. Keep digging.；bull https://www.bulloncanton.cc/ 仍 200、标题 BULL ON CANTON | THE BULLS ARE ONCHAIN.；lol https://www.loloncanton.xyz/ 仍 200、标题 LOL Canton Network
- glazecorp.io 与 www.glazecorp.io 本轮仍 HTTPS 429（Vercel Security Checkpoint），未能复核标题。glaze.network 仍 HTTPS 200 并跳转出售页（标题 Glaze.Network Is For Sale - Stan）。只刷 lastChecked，不按站点易主重推。

## 新收录
无。
