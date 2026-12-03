# R2411 RESULT

- time: 2026-12-03 22:12 CST (Asia/Shanghai)
- round: 2411
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: true
- notifyReason: 既有 99901.fun（@99901dotfun）官网 RPC 已从 R2410 的 HTTP 403 变为可达（chainId=99901，出块中，factory 已核到合约代码）。无真新收录。Mopao 仍在今晚 23:00 CST 的已通知 ≤2h 窗内，档期未见提前，不重推。
- dsFallback: true（DeepSeek HTTP 401 invalid api key 自 R2394 起持续失败；本轮无新卡，alert 为本地文案，未升昂贵模型。本轮未再打 DeepSeek，避免重复 401。）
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
- note: 开跑时沿用 R2410 remaining=0，python3 scripts/x_budget.py 给出 mode=zero-x、softCap=0、silentCap=0；日额重置仍为 2026-12-04T00:00:00.000Z = 2026-12-04 08:00 CST。按规则 0→08:00 零 X：未再调用 X（不打拒绝探针）。只做本地 Watch 修+推；薄栏独立 KW、核心栏 KW、mentions、UF 分片、厚表分片、静号均未跑。

## UF cursor
- start: 700 @jiepanfun
- kept: 0（零 X，未刷分片）
- next: 700 @jiepanfun
- wrap: false
- shardReads: 0
- ufCursor: 700
- 本轮未读 700–723（@jiepanfun → @agentpetsnft）；下轮若额度恢复从此片开始。

## laneReads
- 薄栏独立 KW：LayerZero=false, Tape/电路=false, GIWA=false, DogeEVM=false, BTC=false, Starknet=false（zero-x，按规则未跑）
- 核心栏：打新=false, 挖矿=false, 台子/Meme=false, GO盘=false, Elysium=false
- mentionsThis: none
- mentionsRest: none
- mentionsNext: Starknet / LayerZero / Tape（沿用 R2406/R2407/R2408/R2409/R2410 未跑完的下一轮）

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- deferredHandles: []
- skipReasons: silentCap=0（zero-x），未打静号
- lane: 台子/Meme（2411%11=2）
- userQuery: launchpad
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- （无）

## updates (notify: 99901.fun official RPC live)
- 99901-fun：官网 https://99901.fun/ 仍 HTTPS 200，标题仍为 99901.fun | Elysium Launchpad（约 34KB），倒计时页未回流。相对 R2410：官网 RPC https://99901.fun/rpc 已从 HTTP 403 变为可达（HTTP 200）。本轮核到 eth_chainId=0x1863d=99901、net_version=99901，块高 16284467 / 2026-12-03 22:12:27 CST，最新块抽样含 17 笔交易，仍在出块。factory 0xB779c33a7F1CD61bee5612362C70Ac30b856A672 的 eth_getCode 返回 24543 字节，已在链上独立核到合约代码。test.99901.fun/rpc 跟随重定向后为 Cloudflare Access 登录墙，仍非公开；web3_clientVersion 返回 RPC method not allowed。本轮零 X，未能复核官号是否有开盘帖。不是新收录。按规则 notify。
- mopao：官网 mopao.xyz 仍 HTTPS 200、标题 Mopao Terminal。档期仍为今晚 23:00 CST 经 @MontraXYZ 在 Elysium 上线。现时约 22:12 CST，距开盘约 48 分钟，仍在 ≤2h 窗内。进入该窗已在 R2409 通知，档期未见提前结束，不重推。本轮零 X，未能复核官号是否有新于已记录的 17:37 CST 帖。
- cashmere-mountain：铸页 mountain.cashmere.exchange 仍 HTTPS 200、标题 Mountain，仍为 Barn Checker。档期仍为 2026-12-04 18:00 CST，不是 ≤2h，不重推。
- keystrokenft：官网 keystrokenft.xyz 仍 HTTPS 200，标题仍为 KEYSTROKE SYNDICATE · Chapter 2。档期仍为快照 12-04 16:00 CST、开铸 12-04 22:00 CST，不是 ≤2h，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，块高 45735 / 2026-12-03 22:12:02 CST（R2410 为 45628 / 21:33:38 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。R2387 已通知 ATLAS is live，不重推。
- canton.network 仍 HTTPS 200（跳转 www.canton.network，标题 The Canton Network）；https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks；jose/bull/lol 官网仍 HTTPS 200、标题匹配。glazecorp.io / www.glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 本轮跳转至 market.standomains.com 出售页（此前已见过出售页，不按站点易主重推）。只刷 lastChecked。

## skipped
- UF 分片 700–723 因零 X 未读。
- 薄栏/核心栏关键词、官号 mentions、静号、厚表分片均未跑。
- mopao 仍在已通知的 ≤2h 窗，档期未见提前，不重推。

## push
- pushSha: 22834b835e6f2a7823d37a426a8cd6110602612f
- docsSynced: true

## alertMessage
【早期打新雷达 R2411】
既有 99901.fun（@99901dotfun / https://99901.fun/）官网 RPC 已从 R2410 的 HTTP 403 变为可达：https://99901.fun/rpc 返回 chainId=99901（0x1863d），块高 16284467 / 2026-12-03 22:12:27 CST，近块仍在出块（本轮抽样最新块含 17 笔交易）。factory 0xB779c33a7F1CD61bee5612362C70Ac30b856A672 链上已有合约代码（24543 字节）。官网仍为 Elysium Launchpad 主界面。test.99901.fun/rpc 仍需 Cloudflare Access 登录。本轮 X 日额已用尽，未能复核官号新帖。
另：既有 Mopao（@mopaoxyz）仍在今晚 23:00 CST 的 ≤2h 开盘窗，已在 R2409 通知，不重推。
面板：https://reboot7454.github.io/early-scout/
未买未签未桥；雷达通知不是挂狙或买入授权。
