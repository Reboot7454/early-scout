# R2414 RESULT

- time: 2026-12-03 23:52 CST (Asia/Shanghai)
- round: 2414
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: false
- notifyReason: 无真新收录。Mopao 仍在已通知的 23:00 CST 开盘 ≤2h 窗内，接口代币仅成交进度（较活跃 0xf02a… 持有 11→13 / 成交 34→41），官方 CA 仍未核实，不重推。99901.fun 与 Zero 公共 RPC 只是出块进度，可达变化已在此前轮次通知。puffoo.fun 由先前 403 变为 HTTPS 200，但源码仍为 DEMO（LAUNCHER 为空），档期仍为 2026-12-04 且无具体钟点，不按站点可访问重推。alephtape totalSupply 21→22，站点仍写铸造尚未开放，不以微量增发当作开铸。cashmere / keystrokenft 档期仍为 12-04，不是 ≤2h。
- dsFallback: true（本轮零 X、无新卡/无筛选，未调用 DeepSeek。自 R2394 起 DeepSeek 密钥持续 401，避免重复打失败请求，也未升昂贵模型）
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
- note: 本轮开跑时沿用 R2413 remaining=0，python3 scripts/x_budget.py 给出 mode=zero-x、softCap=0、silentCap=0；日额重置仍为 2026-12-04T00:00:00.000Z = 2026-12-04 08:00 CST。按规则 0→08:00 零 X：未再调用 X（不打拒绝探针）。只做本地 Watch 修+推；薄栏独立 KW、核心栏 KW、mentions、UF 分片、厚表分片、静号均未跑。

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
- lane: LayerZero（x_budget 在开跑时 meta.round 仍为 2413 时给出）
- userQuery: LayerZero OFT
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- （无）

## updates (notify: false)
- mopao：官网 mopao.xyz 仍 HTTPS 200、标题 Mopao Terminal（约 2927 字节终端壳页），未写 CA。Montra 首页 montramarkets.xyz 仍 HTTPS 200，标题 Montra · The house of all launches on Elysium；静态页仍见 Coming soon，仍无 mopao 字样。接口搜索仍列出多枚 $MOPAO，官方 CA 仍未核实。较活跃 0xf02ab742aebfe0e1171d0554f22c5ea5d41ac223 持有 11→13、成交 34→41、市值约 $3.5k，最近成交约 23:34:44 CST。另两枚跟风盘持有/成交未变。仍在 23:00 CST 开盘后的 ≤2h 窗内（至约 01:00 CST）；进入该窗已在 R2409 通知，接口出现代币已在 R2413 通知，本轮只是成交进度，不重推。
- 99901-fun：官网 https://99901.fun/ 仍 HTTPS 200，标题仍为 99901.fun | Elysium Launchpad（约 34KB），发射台壳页仍在，Official Coin 市值仍为 —。官网 RPC 仍可达，块高 16339651 / 2026-12-03 23:49:22 CST（R2413 为 16321029 / 23:16:51 CST），最新块抽样含 13 笔交易。factory 0xB779c33a7F1CD61bee5612362C70Ac30b856A672 代码仍为 24543 字节。test.99901.fun/rpc 仍为 Cloudflare Access 登录墙。RPC 可达已在 R2411 通知，本轮只是出块进度，不重推。
- puffoo：官网 puffoo.fun 本轮已可打开（HTTPS 200，此前记录为 403），标题 puffoo — launch a meme, watch it puff。源码仍写 LAUNCHER 为空、DEMO mode，未见主网发射合约。档期仍为 2026-12-04、无具体钟点，不是 ≤2h，不按站点可访问重推。
- alephtape：官网与 Darwin NFT 页仍 HTTPS 200，铸造按钮仍写「铸造尚未开放」。X Layer 两路 RPC totalSupply 21→22，不以微量增发当作公开铸造已开，不重推。勿标 Elysium。
- shock-cat：官网 shockcat.xyz 仍 HTTPS 200，页仍写 NOT TRADING YET，未见 CA，不重推。
- cartoon-money：官网 Cartoon-Money.com 仍 HTTPS 200。既有档期仍为 2026-12-04（时区未标明的 3pm），不是 ≤2h，不重推。
- cashmere-mountain：铸页 mountain.cashmere.exchange 仍 HTTPS 200、标题 Mountain，仍为 Barn Checker / Founding Barn。档期仍为 2026-12-04 18:00 CST，不是 ≤2h，不重推。
- keystrokenft：官网 keystrokenft.xyz 仍 HTTPS 200，标题仍为 KEYSTROKE SYNDICATE · Chapter 2。档期仍为快照 12-04 16:00 CST、开铸 12-04 22:00 CST，不是 ≤2h，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，syncing=false，块高 46050 / 2026-12-03 23:48:47 CST（R2413 为 45968 / 23:16:17 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet / zero-mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。R2387 已通知 ATLAS is live，不重推。
- canton.network 仍 HTTPS 200（跳转 www.canton.network，标题现为 Canton Network | The Public Blockchain for Finance，相对此前 The Canton Network 属标题变化，不是 mint/open）；https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks；jose/bull/lol 官网仍 HTTPS 200、标题匹配。glazecorp.io / www.glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 仍跳转至 market.standomains.com 出售页（此前已见过，不按站点易主重推）。只刷 lastChecked。

## skipped
- UF 分片 700–723 因零 X 未读。
- 薄栏/核心栏关键词、官号 mentions、静号、厚表分片均未跑。
- 未把跟风盘 $MOPAO 或 puffoo DEMO 页作为新卡收录。

## push
- pushSha: 0c54350996f36c73bd2cccca1c0c2097a9f25c8e
- docsSynced: true
