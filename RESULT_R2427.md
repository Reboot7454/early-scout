# RESULT R2427

- time: 2026-12-04 07:30 CST（Asia/Shanghai）
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: true
- notifyReason: puffoo 官方发射台第一枚代币 $PUFFOO 已于 07:00:24 CST 发出，tokenCount 0→1。属本轮新开盘/≤2h。
- dsFallback: true
- dsNote: 本轮零 X；开盘/站点事实由本地站点+RPC 核验后撰写。DeepSeek HTTP 401 invalid api key 自 R2394 起持续失败，避免重复 401，也未升昂贵模型。alert 由执行端按核验事实撰写。
- discordPeekDeferred: true
- lastFullAfterReset: 2387
- fatCursors: agentPad 387 / bnAgent 169 / elysium 283 / freeMint 66

## xQuota
- remainingBefore: 0
- remaining: 0
- xReads: 0（xReadsMain=0，xReadsSilent=0，xReadsProbe=0）
- mode: zero-x
- softCap: 0
- minSpend: 0
- silentCap: 0
- ufAccountShard: 0
- resetAtCST: 2026-12-04 08:00 CST
- 开跑沿用 R2426 remaining=0，未打拒绝探针。

## ufCursor
- start: 700 @jiepanfun
- kept: 0
- next: 700 @jiepanfun
- wrap: false
- shardReads: 0
- 本轮零 X，分片未刷。

## laneReads
- LayerZero: false
- Tape/电路: false
- GIWA: false
- DogeEVM: false
- BTC: false
- Starknet: false

## coreLaneReads
- 打新: false
- 挖矿: false
- 台子/Meme: false
- GO盘: false
- Elysium: false

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- skipReasons: silentCap=0 (zero-x)
- lane: GIWA
- userQuery: GIWA launch

## newThisRound
- （无）

## le2h
- le2hThisRound: puffoo
- le2hCurrent: puffoo
- le2hAlreadyNotified: 含新增 puffoo-first-token-puffoo-2026-12-04（以及既有 puffoo-launcher-live-2026-12-04、99901-fun-2026-12-03-2130、mopao-2026-12-03-2300、shock-cat-2026-12-04-0000、cartoon-money-2026-12-04-0400 等）
- openedThisRound: puffoo

## alertMessage
【早期打新雷达 R2427】
puffoo 官方发射台已发出第一枚代币：$PUFFOO（CA 0x2b0bc20e7cc73d9754d03f502ca959566c898345），tokenCount 由 0 变为 1。发射于 2026-12-04 07:00:24 CST，块 65742245，tx 0x927d5be175204df4c04433f70f26e1ec0c339721a4d799329c34d9ab23a70b8e，创建者 0xb2d8c700b05437547c2eeef189e117fdf0f4442d，创建时附带 0.05 ETH。总供给 10 亿（18 位小数）。未买未签。面板：https://reboot7454.github.io/early-scout/

## local watch
- puffoo：官网 puffoo.fun 仍 HTTPS 200，标题 puffoo — launch a meme, watch it puff。源码仍写入 Base 主网 LAUNCHER 0x5A8C96566be6ddfa6AD581B86c04D74449952970（CHAIN_ID=8453，DEMO=false）。合约 eth_getCode 仍为 20042 字节；launchesPaused=false、launchFee=0，tokenCount 已由 0 变为 1。官方发射台发出第一枚代币：$PUFFOO / Puffoo，CA 0x2b0bc20e7cc73d9754d03f502ca959566c898345（eth_getCode=1789 字节，decimals=18，totalSupply=10 亿枚）。TokenLaunched 于 2026-12-04 07:00:24 CST（块 65742245，tx 0x927d5be175204df4c04433f70f26e1ec0c339721a4d799329c34d9ab23a70b8e）成功，创建者 0xb2d8c700b05437547c2eeef189e117fdf0f4442d（非 launcher owner），createToken 附带 0.05 ETH。R2426 记录 tokenCount=0；本轮核到首枚代币已出，通知。未买未签。
- cartoon-money：官网仍 HTTPS 200，标题 Cartoon Money · Own the coin. Launch the market.（约 62KB），静态页仍未见代币 CA，可见 publicKey。已通知的 $CBUCKS Launch Day ≤2h 窗已于 04:00 CST 结束；R2418 已通知，本轮官网仍无 CA、未见改期证据，不把到点当成已开盘，不重推。本轮零 X，未能复核官号是否已发或改期。另有官帖称 Ozz Bot 今天 3pm 发 cStarknet，时区未标明；若按 15:00 CST 计则尚未进入 ≤2h。未买未签。
- shock-cat：官网仍 HTTPS 200，标题 Shock Cat — $SHOCK · Built on Elysium，仍写 LIVE ON MONTRA / TRADE NOW，官方 CA 仍为 0xa77c020f4b7c10560f38bff6d425564ca2981708。Montra 接口持有仍 4、成交仍 21、市值约 $2.8k（2753，R2426 约 2767），最近成交仍为 04:09:10 CST，只是市值波动。上线时间仍为 00:00:07 CST。Elysium 99901 复核 name=ShockCat、symbol=SHOCK、decimals=18。开盘 ≤2h 窗约至 02:00 CST 已过；首次官方开盘已在 R2415 通知，不重推。接口仍见跟风盘 QUANTUM MR SHOCK / $MRSHOCK（0x50f337641515dce31188211415a781103dc461ea），于 05:00:04 CST 上线，持有仍 1、成交仍 1，不是官方 CA，不收录。未买未签。
- mopao：官网仍 HTTPS 200、标题 Mopao Terminal（约 2560 字节终端壳页），未写 CA。Montra 首页静态页仍见 Coming soon，仍无 mopao 字样。接口搜索现列 8 枚 $MOPAO（地址与卡片记录相同），官方 CA 仍未核实。较活跃 0xf02a… 持有仍 13、成交仍 44、市值约 $3.5k（3528，R2426 约 3547），最近成交仍为 03:19:01 CST，只是市值波动。其余多为更早的低活跃仿名，不收录跟风盘。23:00 CST 开盘后的 ≤2h 窗约至 01:00 CST 已过；进入该窗已在 R2409 通知、接口出现代币已在 R2413 通知，不重推。
- 99901-fun：官网仍 HTTPS 200，标题仍为 99901.fun | Elysium Launchpad（约 34KB）。官网 RPC 仍可达，块高 16605890 / 2026-12-04 07:27:14 CST（R2426 为 16587362 / 06:55:07 CST），最新块抽样含 5 笔交易。factory 代码仍为 24543 字节。test.99901.fun/rpc 仍为 Cloudflare Access 登录墙。RPC 可达已在 R2411 通知，本轮只是出块进度，不重推。
- alephtape：官网与 Darwin NFT 页仍 HTTPS 200，铸造按钮仍写「铸造尚未开放」。X Layer 两路 RPC totalSupply 仍为 22，不以已记录供应量当作开铸，不重推。勿标 Elysium。
- cashmere-mountain：铸页 mountain.cashmere.exchange 仍 HTTPS 200、标题 Mountain，仍为 Barn Checker，仍写 Actions open when the contracts are live，仍未见合约开铸。档期仍为 2026-12-04 18:00 CST，不是 ≤2h，不重推。
- keystrokenft：官网仍 HTTPS 200。标题仍为 KEYSTROKE TERMINAL · Chapter 03。倒计时脚本仍为快照 12-04 16:00 CST、开铸 12-04 22:00 CST。静态页可见「Holder mint open」「Mint your Terminal now」及倒计时占位，官方时钟未到，不是已开铸，不是 ≤2h，不重推。
- bundledstix：Mosh 页仍 HTTPS 200，仍写 Launch unsuccessful：筹资关闭于 2026-11-30 16:28 UTC，仅募到 22,317 / 213,648 BUN（约 10%），发射窗口至 2026-12-03 16:28 UTC（2026-12-04 00:28 CST）已过，phase 仍为 refund，可退款。未见已发射代币 CA。不是开盘、不是 ≤2h，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，syncing=false，块高 46888 / 2026-12-04 07:24:59 CST（R2426 为 46859 / 06:53:21 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet / zero-mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。atlas.layerzero.network 本轮 GET 仍为 HTTPS 200、标题 ATLAS Builder Portal，JSON-RPC POST 仍为 HTTP 405，仍不是可用公共 RPC，不按站点可打开重推。R2387 已通知 ATLAS is live，不重推。
- sourcebound：官网仍 HTTPS 200。pump.fun 开盘已在 R2396 通知，不重推。
- owltopia：官网仍跳转 www.owltopia.xyz，标题仍为 Owl Raffle。静态仍为 Loading…，未见 4444 / OpenSea / 开铸时钟或 mint is live。既有官宣仍为日期-only 的 2026-12-04 免费 mint，不能按 00:00 CST 或站点标题当作已开铸，不是 ≤2h。本轮零 X，未能复核官号，不重推。
- czcatz：档期仍为 2026-12-04 20:00 CST（12:00 UTC）在 @flapdotsh 发射，不是 ≤2h（进入窗约 18:00 CST）。仍无独立官网。本轮零 X，未能复核官号或 Flap 是否已上线，不重推。
- canton.network 仍 HTTPS 200（跳转 www.canton.network，标题仍为 Canton Network | The Public Blockchain for Finance）；https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks；jose/bull/lol 官网仍 HTTPS 200、标题匹配。glazecorp.io / www.glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 仍跳转至 market.standomains.com 出售页（此前已见过，不按站点易主重推）。只刷 lastChecked。

## skipped
- UF 分片 700–723 因零 X 未读。
- 薄栏/核心栏关键词、官号 mentions、静号、厚表分片均未跑。
- 未把跟风盘 QUANTUM MR SHOCK / $MRSHOCK（持有仍 1、成交仍 1）作为新卡收录。
- 未把跟风盘 $MOPAO（接口现列 8 枚；较活跃盘无新成交，只是市值波动）作为新卡收录或重推。
- 未把 bundledstix 发射失败当作新的开盘/≤2h 通知。
- 未把 keystrokenft 静态「Holder mint open」文案当作已开铸。
- 未把 owltopia 日期-only 的 2026-12-04 免费 mint 按 00:00 CST 或站点标题当作已开铸/≤2h。
- 未把 cartoon-money 已结束的 04:00 CST 窗、官网仍无 CA 的情况当成已开盘或再推 ≤2h。
- 未把 cStarknet 未标明时区的 3pm 提前按 15:00 CST 进入 ≤2h 通知。
- 未把 shock-cat 市值约 2767→2753、最近成交仍为 04:09:10 CST 当作新的开盘通知。
- 未把 mopao 活跃盘市值约 3547→3528、最近成交仍为 03:19:01 CST 当作新的开盘通知。
- 未把 czcatz 20:00 CST 档期提前进入 ≤2h（约 18:00 CST 才进入）。
- 未把 cashmere-mountain 18:00 CST 档期提前进入 ≤2h（约 16:00 CST 才进入）。
- 未把 keystrokenft 快照 16:00 CST / 开铸 22:00 CST 提前进入 ≤2h。
- 未把 atlas.layerzero.network 的 GET 200 / ATLAS Builder Portal 当作新的可用公共 RPC（JSON-RPC 仍 405）。

## push
- pushSha: 2bc1bbad80dcfdb5c3d180fda2fa79340346ef56
- docsSynced: true
