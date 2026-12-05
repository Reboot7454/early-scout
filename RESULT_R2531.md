# RESULT R2531

- completedAt: 2026-12-06 02:05:59 CST
- mode: zero-x
- notify: true（无新收录；无首次进入的 ≤2h 窗。本轮独立复核首次确认 Hopburrow / $HOPBR 已出现在 Pons 内盘，至少 3 个同名曲线盘；官网 hopburrow.xyz 仍无 A/AAAA，零 X 未拉官帖，不能单凭 Pons 元数据认定官方 CA。开盘窗已在 R2524 通知，本轮按首次确认 Pons 上线通知一次，先例同 R2527 Quantrigg CA 上线。Satlings / AgenX 仍为 2026-12-07 00:00 CST，universalcapy 仍为今日 22:00 CST，均不是 ≤2h。）
- notifyReason: first confirmed Pons listing for hopburrow (multiple same-name tokens; official site still has no DNS; not a <=2h window)
- newThisRound: []
- clearedPrevNewThisRound: []
- dsFallback: true（本轮零 X；开盘/站点事实由独立 HTTP / DoH 核验后撰写。DeepSeek 密钥仍为自 R2394 起无效，本轮未再打以免重复 401；本地兜底文案，未改用高成本模型。）
- docsSynced: true
- discordPeekDeferred: false（R2525 已于 23:07 CST 做过 Discord 补漏）
- candidateCount: 5611（本轮新增 0）
- lastFullAfterReset: 2387
- panel: https://reboot7454.github.io/early-scout/
- pushSha: e48089d（data/docs e48089d）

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
- silentCap=0，未打静号 X。若有额度，本轮 silentRotation 按 R2531 index=1 会轮到「挖矿 / GPU mine」，但因 silentCap=0 未跑。

## Watch 修
- 无漏挂。R2525 新卡仍挂：kitsusocietyrh @KitsuSocietyRH → UF；qshift100 @Qshift100 → UF。R2523 新卡仍挂：quantriumlab / noticraai / actuallytandem → UF。本轮未改名单、未改历史卡正文、未标焦点。

## 窗口复核（仅官网/独立 HTTP，未拉官帖）
- hopburrow：开盘钟点 2026-12-06 00:00 CST / 16:00 UTC 已过，核验时 2026-12-06 02:05:59 CST，已不在 ≤2h。Google 与 Cloudflare DoH 仍见 hopburrow.xyz 无 A/AAAA（仅 Cloudflare NS/SOA；www 为 NXDOMAIN），独立 httpFetch 无法解析主机名，官网仍未能打开。Pons 首页与 /launchpad 静态 HTML 仍未见 HOPBR（客户端渲染）。本轮用 https://ponsfamily.com/launchpad?q=hopburrow 在 RSC initialPage.items 里首次核到至少 3 个同名 Hopburrow / $HOPBR 曲线盘。最接近官方开盘钟点的一枚：CA 0x71585c958a31a173d379aef5da2180bab7b07896，购买页 https://ponsfamily.com/launchpad/0x71585c958a31a173d379aef5da2180bab7b07896 标题 Hopburrow (HOPBR) | Pons，stage=curve，未毕业，progress=0，threshold=4.2（RH 原生 ETH），createdAt=2026-12-06 00:02:30 CST，lastTradeAt=2026-12-06 00:16:27 CST，核验时 tradeCount=10、volumeUsd≈825.54、marketCapUsd≈2246.27，socials 为 @hopburrow / t.me/hopburrow / hopburrow.xyz，deployer 0x3e505c151de171be3344653c319f8b163a2bce71，factory 0x7ed598bcef8bd9edd8c97a195c6d13f40801ec7e，curve 0xf6e71c79c356f938e83b5fbd4978ae37ed68ec55，creatorTaxBps=200。另两枚更早的同名盘亦挂官方社交：0x171edfceab56ebeff9341a1323f07ce47c689205（2026-12-04 23:01:09 CST）、0xc911a1b215c338dc82904c189aadd72dae22eba9（2026-12-04 22:28:13 CST）。Blockscout 代币页均 200，静态标题无代币名。因官网无 DNS、未拉官帖，不能把任一 CA 定为已官宣唯一合约。开盘窗已在 R2524 通知；本轮按首次确认 Pons 上线通知。le2h=false。
- quantrigg：开盘钟点已过（昨日 23:00 CST）。独立 HTTP 访问官网 quantrigg.live 与 /app 仍失败；独立 DoH A 仍为 31.220.21.118。Pons 购买页与 Blockscout 代币页仍 200，相对 R2527 已公示并通知的官方代币 CA 无新事实。不重推。le2h=false。
- cashmere-mountain：出售页仍 HTTPS 200、标题 Mountain，仍写 Actions open when the contracts are live。已过公开售钟点且已在 R2514 通知，不重推。le2h=false。
- satlings：公开铸仍 2026-12-07 00:00 CST。官网仍 200，标题 Satlings — born inside a satoshi. awakened by rgb.，页上仍写 block 979,000 carries 300 spots。非 ≤2h。
- agenx：开铸仍 2026-12-07 00:00 CST。官网仍 200，页上仍写 Mint opens 6 December, 16:00 UTC，并写开铸前 mint 会 revert not started。免费铸地址 0x811548485ff30E34579B9a31997CcccbCB98C3d3 与付费铸合约 0x39d424ffE626Eb40a4c6ca8Dc7903878e0624e84 仍在静态页；既有 token CA 本轮未出现在静态 HTML。非 ≤2h。
- qubyt：官网仍 200，仍写主网合约未部署、交易禁用。无精确钟点，非 ≤2h。
- belief-nft：白名单页仍 200、标题 BELIEF — Whitelist。开铸钟点仍未公布（页上仅 Coming soon 04 Mint day，并写 No dates promised），非 ≤2h。
- universalcapy：开窗仍 2026-12-06 22:00 CST。非 ≤2h。
- theeyesbtc：独立 HTTP 复核官网仍 200、标题 The Eyes Are Always Watching（静态壳短，无写死钟点）；白名单页 /whitelist/ 亦 200，FAQ 仍写 Exact timing has not yet been confirmed。既有记录仍为 Tuesday Dec 8。非 ≤2h。
- pixel-puffins：仍为 12 月 6 日 RH/OpenSea 免费铸造，未见确切钟点。本轮独立 httpFetch 访问 OpenSea 合集页遇 Cloudflare 403，未能复核合集。未确认今日可操作。非 ≤2h。
- blockpay-genesis：官网仍 200。付费铸截止钟点已过。R2269 已提醒，不按关窗重推。
- asteroid-shiba：官网仍 HTTPS 402，响应为 text/plain：Payment required / DEPLOYMENT_DISABLED。自称交易池钟点已过，站点仍未开放，未确认可操作，不通知。
- cubits：官网 cubitsrh.xyz 仍 200、标题 CUBITS，页上仍写 Coming soon，可见 Apply WL；未见官方确认 12 月 7 日铸造钟点。非 ≤2h，不重推。

## 软债
- Canton / Glaze / TokenWorks lastChecked 已刷至 2026-12-06 02:05:59 CST
- https://www.canton.network/ 仍 HTTPS 200，标题 Canton Network | The Public Blockchain for Finance
- https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks
- jose https://belikejose.cc/ 仍 200、标题 JOSÉ | Be like José. Keep digging.；bull https://www.bulloncanton.cc/ 仍 200、标题 BULL ON CANTON | THE BULLS ARE ONCHAIN.；lol https://www.loloncanton.xyz/ 仍 200、标题 LOL Canton Network
- glazecorp.io 与 www.glazecorp.io 本轮仍 HTTPS 429（Vercel Security Checkpoint），未能复核标题。glaze.network 仍 HTTPS 200 并跳转出售页（标题 Glaze.Network Is For Sale - Stan）。只刷 lastChecked，不按站点易主重推。

## 新收录
无。
