# R2407 RESULT

- time: 2026-12-03 19:48 CST (Asia/Shanghai)
- round: 2407
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: true
- notifyReason: 99901.fun（@99901dotfun）已进入 ≤2h 开盘窗（今晚 21:30 CST）。无真新收录。mopao 今晚 23:00 CST 尚未到 21:00 CST 起算点，不重推。
- dsFallback: true（DeepSeek HTTP 401 invalid api key，tail e5bb，同 R2394–R2406；本轮无新卡，alert 为本地文案，未升昂贵模型）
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
- eveningReserve: 80
- resetAtCST: 2026-12-04 08:00 CST
- note: 开跑第一次 X 调用（from:99901dotfun，本拟作 must/≤2h）即被日额拒绝：daily limit 1000 已用尽，重置 2026-12-04T00:00:00.000Z = 2026-12-04 08:00 CST。拒绝调用不计入成功读，xReads=0。R2406 结束 footer remaining=6，开跑前共享占用已耗尽。按规则 0→08:00 零 X：只做本地 Watch 修+推；薄栏独立 KW、核心栏 KW、mentions、UF 分片、厚表分片、静号均未跑。未再调用 X。

## UF cursor
- start: 700 @jiepanfun（校正：R2406 将 next 记为 699 @jiepanfun，但 699 实为上一轮末号 @MineCatNGU，@jiepanfun 在 700）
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
- mentionsNext: Starknet / LayerZero / Tape（沿用 R2406 未跑完的下一轮）

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- deferredHandles: []
- skipReasons: silentCap=0（zero-x），未打静号
- lane: BTC（2407%11=9）
- userQuery: Ordinals mint
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- （无）

## updates (notify: 99901 ≤2h)
- 99901-fun：官网仍 HTTPS 200、标题 Launch Countdown，datetime=2026-12-03T13:30:00Z（今晚 21:30 CST），meta 描述仍为 Launch countdown for December 3, 2026 at 13:30 UTC。静态页倒计时数字为 hidden 占位 00，以 datetime 为准。现时约 19:48 CST，距开盘约 1h42m，已进入 ≤2h（约 19:30 CST 起算）。本轮零 X，未能复核官号是否有新于已记录的 15:30 CST「6 hours to go」帖。按规则 notify。
- mopao：官网 mopao.xyz 仍 HTTPS 200、标题 Mopao Terminal。档期仍为今晚 23:00 CST 经 @MontraXYZ 在 Elysium 上线。尚未进入 ≤2h（约 21:00 CST 起算），不重推。本轮零 X，未刷官号。
- cashmere-mountain：铸页 mountain.cashmere.exchange 仍 HTTPS 200、标题 Mountain，仍为 Barn Checker。档期仍为 2026-12-04 18:00 CST，不是 ≤2h，不重推。
- keystrokenft：本轮零 X 且未再打开站点；档期仍为快照 12-04 16:00 CST、开铸 12-04 22:00 CST，不是 ≤2h，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，块高 45390 / 2026-12-03 19:44:37 CST（R2406 为 45329 / 19:11:13 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。R2387 已通知 ATLAS is live，不重推。
- canton.network 仍 HTTPS 200；https://playground.token.works/ 仍 HTTPS 200；glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 本轮本箱 HTTP 403 Forbidden（openresty），未再取到此前「Is For Sale - Stan」标题，视为访问受限，不按站点易主重推。只刷 lastChecked。

## skipped
- UF 分片 700–723 因零 X 未读。
- 薄栏/核心栏关键词、官号 mentions、静号、厚表分片均未跑。
- Czcatz / Puffoo / Bellborn / antagent / fagent / sheafcash / cartoon-money 本轮零 X，未刷官号；无新的已核实 ≤2h 窗。

## push
- pushSha: 429e719b965073e1a8d87cf8e9c36e7aa92f868f
