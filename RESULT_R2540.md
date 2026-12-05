# RESULT R2540

- completedAt: 2026-12-06 07:15:11 CST
- mode: zero-x
- notify: false（无新收录；无首次进入的 ≤2h 开盘/开铸窗。Hopburrow 官网仍无 DNS，Pons 候选盘成交笔数相对 R2539 仍为 10、最后成交仍为 00:16:27 CST。Quantrigg Pons 曲线仍在、未见毕业，成交笔数仍为 53、最后成交仍为 02:10:54 CST，已通知过的开盘与 CA 上线不重推。Satlings / AgenX 仍为 2026-12-07 00:00 CST，universalcapy 仍为今日 22:00 CST。Pixel Puffins 的 OpenSea 合集页仍为 200，仍为 1 件/1 持有人、drop 为空，未确认今日可操作。Noroshi 官网截止钟点 04:21 CST 已过；OpenSea 合集页仍为 200，mintStatus=MINTED_OUT、1000/1000 售罄、944 名持有人、97 件挂单（相对 R2539 仍为 97）、地板 0.000299 ETH。开窗已在 12-02，不按售罄、关窗或挂单数波动重推。Degen Disorder 巴士页仍 200，但已从 R2539 的 39/40、status=open 改为 Refunds open / This bus never left，status=refundable，仅船长 1 人上座，0/1 笔退款已送出，仍有 0.075 HYPE 待退；门关 06:10 CST 已过，不按关窗、未发车或退款台开放重推。The Eyes 官网本轮 TLS 失败，既有记录仍为 Tuesday Dec 8。）
- notifyReason: zero-x local site recheck; no new admits; no first-time <=2h window
- newThisRound: []
- clearedPrevNewThisRound: []
- dsFallback: true（本轮零 X；开盘/站点事实由独立 HTTP / DoH 核验后撰写。DeepSeek 密钥仍为自 R2394 起无效，本轮未再打以免重复 401；本地兜底文案，未改用高成本模型。）
- docsSynced: true
- discordPeekDeferred: false（R2525 已于 23:07 CST 做过 Discord 补漏）
- candidateCount: 5611（本轮新增 0）
- lastFullAfterReset: 2387
- panel: https://reboot7454.github.io/early-scout/
- pushSha: 38ba16e（data/docs 38ba16e）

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
- sharedOccupancyBeforeProbe: 0（自 R2519 收工 remaining=0 起日额仍为 0）
- sharedOccupancyDuring: 0
- 主路径 0 次：按 remaining=0 规则只做本地 Watch 核验 + 官网复核 + 推送；厚表分片冻结；薄栏独立 KW、核心栏 KW 与 mentions 全部延后。不为凑 minSpend 再打 X。

## 游标与栏
- ufCursor: 2505 @AgentDragons09（本轮零 X 未读分片，cursor 未前进。UF_LEN=2964）
- fatCursors 冻结: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444
- laneReads: LayerZero=false Tape/电路=false GIWA=false DogeEVM=false BTC=false Starknet=false（zero-x 延后）
- coreKwDeferred: 打新, 挖矿, 台子/Meme, GO盘, Elysium
- mentionsDeferred: true（mentionsNext 仍 LayerZero / BTC / Starknet；mentionsNextRest 台子/Meme）

## silentAccounts
- ran: false
- seen: 0 / sentToReview: 0 / admitted: 0 / skipped: 0
- silentCap=0，未打静号 X。若有额度，本轮 silentRotation 按 R2540 index=10 会轮到「Starknet / Starknet mint」，但因 silentCap=0 未跑。

## Watch 修
- 无漏挂。R2525 新卡仍挂：kitsusocietyrh @KitsuSocietyRH → UF；qshift100 @Qshift100 → UF。R2523 新卡仍挂：quantriumlab / noticraai / actuallytandem → UF。R2520 新卡仍挂：pallasquantum / qualiboat / platonone_ → UF。本轮未改名单、未改历史卡正文、未标焦点。

## 窗口复核（仅官网/独立 HTTP，未拉官帖）
- hopburrow：开盘钟点 2026-12-06 00:00 CST 已过，核验时 2026-12-06 07:15:11 CST，已不在 ≤2h。Google 与 Cloudflare DoH 仍见 hopburrow.xyz 无 A/AAAA（仅 Cloudflare NS/SOA：karina/jermaine.ns.cloudflare.com；A 查询 Status 0），www 为 NXDOMAIN（Status 3）；独立 curl 无解析到的地址，请求失败（TLS unexpected EOF，无 HTTP 状态），官网仍未能打开。Pons 搜索与购买页仍见至少 3 个同名 Hopburrow / $HOPBR 曲线盘，均未毕业。最接近官方开盘钟点的一枚 CA 仍为 0x71585c958a31a173d379aef5da2180bab7b07896，购买页 200、标题 Hopburrow (HOPBR) | Pons，stage=curve，tradeCount 仍为 10，lastTradeAt 仍为 2026-12-06 00:16:27 CST（相对 R2539 无新成交），核验时 volumeUsd≈806.89、marketCapUsd≈2195.52。开盘窗已在 R2524 通知，Pons 上线已在 R2531 通知，不重推。le2h=false。
- quantrigg：开盘钟点已过（昨日 23:00 CST）。独立 HTTP 访问官网 quantrigg.live 与 /app 仍失败（TLS unexpected EOF）；独立 DoH A 仍为 31.220.21.118。Pons 购买页与 Blockscout 代币页仍 200；本轮 Pons 见 tradeCount=53、lastTradeAt 仍为 2026-12-06 02:10:54 CST（相对 R2539 无新成交）、volumeUsd≈2116.50、marketCapUsd≈2192.09，stage=curve，progress=0.0033，未毕业。相对 R2527 已公示并通知的官方代币 CA 无新开盘/新上线事实，不重推。le2h=false。
- cashmere-mountain：出售页仍 HTTPS 200、标题 Mountain，仍写 Actions open when the contracts are live。已过公开售钟点且已在 R2514 通知，不重推。le2h=false。
- satlings：公开铸仍 2026-12-07 00:00 CST。官网与 /check/ 仍 200，页上仍写 block 979,000 carries 300 spots。非 ≤2h。
- agenx：开铸仍 2026-12-07 00:00 CST。官网仍 200，页上仍写 Mint opens 6 December, 16:00 UTC，并写开铸前 mint 会 revert not started。免费铸地址与付费铸合约仍在静态页；既有 token CA 本轮未出现在静态 HTML。非 ≤2h。
- qubyt：官网仍 200，仍写主网合约未部署、交易禁用。无精确钟点，非 ≤2h。
- belief-nft：白名单页仍 200、标题 BELIEF — Whitelist。开铸钟点仍未公布（Coming soon，并写 No dates promised），非 ≤2h。
- universalcapy：开窗仍 2026-12-06 22:00 CST。非 ≤2h。
- theeyesbtc：独立 DoH A 仍为 212.1.210.178；本轮独立 curl（含 --resolve）访问官网 eyes4384.com 与 /whitelist/ 均失败，TLS unexpected EOF，未能复核标题或 FAQ。既有记录仍为 Tuesday Dec 8；此前 R2536 官网与白名单页曾为 200、FAQ 写 Exact timing has not yet been confirmed，自 R2537 起仍未能打开。非 ≤2h，不按未打开的站点改窗或通知。
- pixel-puffins：仍为 12 月 6 日 RH/OpenSea 免费铸造，未见确切钟点。本轮独立 curl（DoH A + --resolve）打开 https://opensea.io/collection/pixel-puffins 为 HTTPS 200，标题 Pixel Puffins - Collection | OpenSea。合集仍为 totalSupply=1、uniqueItemCount=1、ownerCount=1、listedItemCount=0，成交额 0，drop=null，未见铸造阶段。未确认今日可操作。非 ≤2h，不通知。
- noroshiart：官网 noroshi.art 仍 200，标题 Noroshi — a thousand living masks on Ethereum，仍写公开铸 1 December 2026 20:21 UTC（2026-12-02 04:21 CST）至 5 December 2026 20:21 UTC（2026-12-06 04:21 CST）、0.005 ETH。核验时该截止钟点已过。本轮独立 curl 打开 OpenSea 合集页为 HTTPS 200，标题 Noroshi 0.0003 ETH - Collection | OpenSea；嵌入数据 mintStatus=MINTED_OUT，remainingSupply=0，已铸 1000/1000，944 名持有人，97 件挂单（相对 R2539 仍为 97），地板 0.000299 ETH（约 0.40 美元），成交额约 84.00 美元 / 0.05 ETH。开窗已于 12-02，不按售罄、关窗或挂单数波动重推。le2h=false。
- degen-disorder：巴士页仍 200，标题 Certified Degens ($DEGEN) · Bus #1 | Degen Disorder。相对 R2539 页上仍写 39 of 40 seats left、status=open：本轮嵌入数据已改为 status=refundable、state=waiting、seatsLeft=0、passengerCount=1、quorum=10；页上写 Refunds open、This bus never left. Every passenger gets back exactly what they paid。仅船长座位（Seat 01 / 0xA915b078c82d1Ff1e4B481A4b3340BDB302D1917）曾上座，页上写 Only 1 of the 10 passengers needed were aboard when the doors closed；0 of 1 refund sent，仍有 0.075 HYPE still to return。token 与 pool 仍为空。门关仍为 2026-12-06 06:10:54 CST，核验时该钟点已过。不是首次进入的 ≤2h 开盘/开铸窗，不按关窗、未发车或退款台开放重推。le2h=false。
- blockpay-genesis：官网仍 200。付费铸截止钟点已过。R2269 已提醒，不按关窗重推。
- asteroid-shiba：官网仍 HTTPS 402，响应为 text/plain：Payment required DEPLOYMENT_DISABLED（与 R2539 相同）。自称交易池钟点已过，站点仍未开放，未确认可操作，不通知。
- cubits：apex 域名 cubitsrh.xyz 本轮返回 308 后跟随跳转到 www.cubitsrh.xyz，最终 HTTPS 200；www.cubitsrh.xyz 仍 200，标题 CUBITS，页上仍写 Coming soon，可见 Apply WL，0 / 2,222 minted，MINT STARTS IN --。未见官方确认 12 月 7 日铸造钟点。非 ≤2h，不重推。
- pi-mint：官网 mintagent.meme 仍 200，标题 Pi · 份额锻造；/api/progress 仍 started=true、currentShares=0、minterCount=0，窗仍至 2026-12-07 21:00 CST。开窗已过，不重推。

## 软债
- Canton / Glaze / TokenWorks lastChecked 已刷至 2026-12-06 07:15:11 CST
- https://www.canton.network/ 仍 HTTPS 200，标题 Canton Network | The Public Blockchain for Finance
- https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks
- jose https://belikejose.cc/ 仍 200、标题 JOSÉ | Be like José. Keep digging.；bull https://www.bulloncanton.cc/ 仍 200、标题 BULL ON CANTON | THE BULLS ARE ONCHAIN.；lol https://www.loloncanton.xyz/ 仍 200、标题 LOL Canton Network
- glazecorp.io 与 www.glazecorp.io 本轮仍 HTTPS 429（Vercel Security Checkpoint），未能复核标题。glaze.network 仍 HTTPS 200 并跳转出售页（标题 Glaze.Network Is For Sale - Stan）。只刷 lastChecked，不按站点易主重推。

## 新收录
无。
