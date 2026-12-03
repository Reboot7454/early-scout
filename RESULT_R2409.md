# R2409 RESULT

- time: 2026-12-03 21:02 CST (Asia/Shanghai)
- round: 2409
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: true
- notifyReason: 既有 Mopao（@mopaoxyz）已进入 ≤2h 开盘窗（今晚 23:00 CST，经 @MontraXYZ 在 Elysium 上线）。无真新收录。99901.fun 仍在今晚 21:30 CST 的 ≤2h 窗内，但进入该窗已在 R2407 通知，倒计时未提前结束，不重推。
- dsFallback: true（DeepSeek HTTP 401 invalid api key，tail e5bb，request_id f12f1328-6f3a-4e6e-9e86-0aabede0685f，同 R2394–R2407；本轮无新卡，alert 为本地文案，未升昂贵模型）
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
- note: 开跑时沿用 R2408 remaining=0，python3 scripts/x_budget.py 给出 mode=zero-x、softCap=0、silentCap=0；日额重置仍为 2026-12-04T00:00:00.000Z = 2026-12-04 08:00 CST。按规则 0→08:00 零 X：未再调用 X（不打拒绝探针）。只做本地 Watch 修+推；薄栏独立 KW、核心栏 KW、mentions、UF 分片、厚表分片、静号均未跑。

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
- mentionsNext: Starknet / LayerZero / Tape（沿用 R2406/R2407/R2408 未跑完的下一轮）

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- deferredHandles: []
- skipReasons: silentCap=0（zero-x），未打静号
- lane: 打新（2409%11=0）
- userQuery: fair mint
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- （无）

## updates (notify: mopao ≤2h)
- mopao：官网 mopao.xyz 仍 HTTPS 200、标题 Mopao Terminal。档期仍为今晚 23:00 CST 经 @MontraXYZ 在 Elysium 上线。现时约 21:02 CST，距开盘约 1h58m，已进入 ≤2h（21:00 CST 起算）。本轮零 X，未能复核官号是否有新于已记录的 17:37 CST 帖。R2407/R2408 尚未进入该窗，本轮首次通知。
- 99901-fun：官网仍 HTTPS 200、标题 Launch Countdown，datetime=2026-12-03T13:30:00Z（今晚 21:30 CST），meta 描述仍为 Launch countdown for December 3, 2026 at 13:30 UTC。静态页倒计时数字为 hidden 占位 00，以 datetime 为准。现时约 21:02 CST，距开盘约 28m，仍在 ≤2h 窗内。本轮零 X，未能复核官号是否有新于已记录的 15:30 CST「6 hours to go」帖。进入该窗已在 R2407 通知，倒计时未提前结束，不重推。
- cashmere-mountain：铸页 mountain.cashmere.exchange 仍 HTTPS 200、标题 Mountain，仍为 Barn Checker。档期仍为 2026-12-04 18:00 CST，不是 ≤2h，不重推。
- keystrokenft：官网 keystrokenft.xyz 仍 HTTPS 200，标题仍为 KEYSTROKE SYNDICATE · Chapter 2。档期仍为快照 12-04 16:00 CST、开铸 12-04 22:00 CST，不是 ≤2h，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，块高 45555 / 2026-12-03 20:58:25 CST（R2408 为 45482 / 20:22:16 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。R2387 已通知 ATLAS is live，不重推。
- canton.network 仍 HTTPS 200；https://playground.token.works/ 仍 HTTPS 200；glazecorp.io / www.glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 本轮 TLS handshake timed out，未取到页面（此前已见过出售页，不按站点易主重推）。只刷 lastChecked。

## skipped
- UF 分片 700–723 因零 X 未读。
- 薄栏/核心栏关键词、官号 mentions、静号、厚表分片均未跑。
- 99901.fun 仍在已通知的 ≤2h 窗，倒计时未提前结束，不重推。

## push
- pushSha: 189f099dff63da8080892ce0b74edaf2cc7acba4

## alertMessage
【早期打新雷达 R2409】
既有 Mopao（@mopaoxyz / https://mopao.xyz/）已进入 ≤2h 开盘窗：官帖确认今晚 23:00 CST（15:00 UTC）经 @MontraXYZ 在 Elysium 上线。本轮 X 日额已用尽，未能复核官号是否有新帖；官网仍可达。
另：既有 99901.fun（@99901dotfun）仍在今晚 21:30 CST 的 ≤2h 开盘窗，官网倒计时未提前结束，已在 R2407 通知，不重推。
面板：https://reboot7454.github.io/early-scout/
未买未签未桥；雷达通知不是挂狙或买入授权。
