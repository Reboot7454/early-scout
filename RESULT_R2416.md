# R2416 RESULT

- time: 2026-12-04 01:05 CST (Asia/Shanghai)
- round: 2416
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: false
- notifyReason: 无新收录。shock-cat 仍在已通知的 00:00:07 CST 开盘 ≤2h 窗内（至约 02:00 CST），本轮只是成交进度（持有仍 4、成交 8→13）。mopao 的 23:00 CST 窗约至 01:00 CST 已过，官方 CA 仍未核实，只是成交进度。其余为出块/站点进度或已记录档期，均不重推。
- dsFallback: true（本轮零 X、无新卡筛选；本地站点+RPC 核验后撰写。自 R2394 起 DeepSeek 密钥持续 401，避免重复打失败请求，也未升昂贵模型）
- discordPeekDeferred: true（本 runner 无浏览器登录 Discord，沿用延期，不催登录）
- lastFullAfterReset: 2387（本轮为零 X，非重置后全量补扫）
- fatCursors frozen: agentPad 387 / bnAgent 169 / elysium 283 / freeMint 66

## X quota
- remainingBefore: 0
- remaining: 0
- xReads: 0
- xReadsMain: 0
- xReadsSilent: 0
- xReadsProbe: 0
- mode: zero-x
- softCap: 0
- minSpend: 0
- silentCap: 0（不计进 softCap 加总；zero-x 强制为 0）
- ufAccountShard: 0
- eveningReserve: 0（已过 20:00 CST）
- resetAtCST: 2026-12-04 08:00 CST
- note: 本轮开跑时沿用 R2415 remaining=0，python3 scripts/x_budget.py 给出 mode=zero-x、softCap=0、silentCap=0；日额重置仍为 2026-12-04T00:00:00.000Z = 2026-12-04 08:00 CST。按规则 0→08:00 零 X：未再调用 X（不打拒绝探针）。只做本地 Watch 修+推；薄栏独立 KW、核心栏 KW、mentions、UF 分片、厚表分片、静号均未跑。

## UF cursor
- start: 700 @jiepanfun
- kept: 0（零 X，未刷分片）
- next: 700 @jiepanfun
- wrap: false
- shardReads: 0
- ufCursor: 700
- 本轮未读 700–723（@jiepanfun 起）；下轮若额度恢复从此片开始。

## laneReads
- 薄栏独立 KW：LayerZero=false, Tape/电路=false, GIWA=false, DogeEVM=false, BTC=false, Starknet=false（zero-x，按规则未跑）
- 核心栏：打新=false, 挖矿=false, 台子/Meme=false, GO盘=false, Elysium=false
- mentionsThis: none
- mentionsRest: none
- mentionsNext: Starknet / LayerZero / Tape（沿用未跑完的下一轮）

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- deferredHandles: []
- skipReasons: silentCap=0（zero-x），未打静号
- lane: Tape/电路（x_budget 在开跑时 meta.round 仍为 2415 时给出）
- userQuery: TapeOut
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- （无）

## updates (notify: false)
- shock-cat：官网仍 HTTPS 200，标题仍为 Shock Cat — $SHOCK · Built on Elysium，仍写 LIVE ON MONTRA / TRADE NOW，官方 CA 仍为 0xa77c020f4b7c10560f38bff6d425564ca2981708。Montra 持有仍 4、成交 8→13、市值约 $3.0k，最近成交约 00:30:16 CST；上线时间仍为 00:00:07 CST。Elysium 99901 复核 name=ShockCat、symbol=SHOCK、decimals=18，eth_getCode 仍为 45 字节代理。仍在开盘 ≤2h 窗内（至约 02:00 CST）；首次官方开盘已在 R2415 通知，本轮只是成交进度，不重推。未买未签。
- mopao：官网仍 HTTPS 200、标题 Mopao Terminal（约 2560 字节终端壳页），未写 CA。Montra 首页静态页仍见 Coming soon，仍无 mopao 字样。接口搜索仍列出多枚 $MOPAO，官方 CA 仍未核实。较活跃 0xf02a… 持有 13→14、成交 41→43、市值约 $3.6k，最近成交约 00:43:17 CST。另两枚跟风盘持有/成交未变。23:00 CST 开盘后的 ≤2h 窗约至 01:00 CST，本轮复核时（01:04 CST）该窗已过；进入该窗已在 R2409 通知、接口出现代币已在 R2413 通知，本轮只是成交进度，不重推。
- 99901-fun：官网仍 HTTPS 200，标题仍为 99901.fun | Elysium Launchpad（约 34KB）。官网 RPC 仍可达，块高 16381465 / 2026-12-04 01:01:29 CST（R2415 为 16360254 / 00:25:03 CST），最新块抽样含 9 笔交易。factory 代码仍为 24543 字节。test.99901.fun/rpc 仍为 Cloudflare Access 登录墙。RPC 可达已在 R2411 通知，本轮只是出块进度，不重推。
- puffoo：官网 puffoo.fun 仍 HTTPS 200，源码仍写 LAUNCHER 为空、DEMO mode。页上未见具体开盘钟点；既有档期记录仍为 2026-12-04、无具体钟点，不是 ≤2h，不重推。
- alephtape：官网与 Darwin NFT 页仍 HTTPS 200，铸造按钮仍写「铸造尚未开放」。X Layer 两路 RPC totalSupply 仍为 22，不以已记录供应量当作开铸，不重推。勿标 Elysium。
- cartoon-money：官网 Cartoon-Money.com 仍 HTTPS 200，未见新 CA。既有档期仍为 2026-12-04（时区未标明的 3pm）；按 15:00 CST 或 3pm EST≈04:00 CST 均尚未进入 ≤2h，不重推。
- cashmere-mountain：铸页 mountain.cashmere.exchange 仍 HTTPS 200、标题 Mountain，仍未见合约开铸。档期仍为 2026-12-04 18:00 CST，不是 ≤2h，不重推。
- keystrokenft：官网仍 HTTPS 200。标题由 KEYSTROKE SYNDICATE · Chapter 2 改为 KEYSTROKE TERMINAL · Chapter 03，并给出 OpenSea Terminal 收藏夹；倒计时脚本仍为快照 12-04 16:00 CST、开铸 12-04 22:00 CST。页上「Mint your Terminal now」为静态文案，不是已开铸。档期未提前，不是 ≤2h，不重推。
- bundledstix：Mosh 页仍 HTTPS 200，写 Launch unsuccessful：筹资关闭于 2026-11-30 16:28 UTC，仅募到 22,317 / 213,648 BUN（约 10%），发射窗口至 2026-12-03 16:28 UTC（2026-12-04 00:28 CST）已过，可退款。未见已发射代币 CA。不是开盘、不是 ≤2h，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，syncing=false，块高 46262 / 2026-12-04 01:01:17 CST（R2415 为 46137 / 00:25:01 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet / zero-mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。R2387 已通知 ATLAS is live，不重推。
- canton.network 仍 HTTPS 200（跳转 www.canton.network，标题仍为 Canton Network | The Public Blockchain for Finance）；https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks；jose/bull/lol 官网仍 HTTPS 200、标题匹配。glazecorp.io / www.glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 仍跳转至 market.standomains.com 出售页（此前已见过，不按站点易主重推）。只刷 lastChecked。

## skipped
- UF 分片 700–723 因零 X 未读。
- 薄栏/核心栏关键词、官号 mentions、静号、厚表分片均未跑。
- 未把跟风盘 $MOPAO 或 puffoo DEMO 页作为新卡收录。
- 未把 keystrokenft 标题改版或 bundledstix 发射失败当作新的开盘/≤2h 通知。

## push
- pushSha: 97e427de4efaa008fc84b94a035d58d670e7a378
- docsSynced: true
