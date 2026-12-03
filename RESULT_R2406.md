# R2406 RESULT

- time: 2026-12-03 19:16 CST (Asia/Shanghai)
- round: 2406
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: true
- notifyReason: 真新收录 antagent（ANTAGENT / @ANTAGENT_BSC，Flap ANTB 卡牌预售已于约 18:23 CST 售罄）。无已核实的新 ≤2h 铸造/开盘窗（99901 今晚 21:30 CST，尚未到 19:30 CST 起算点）。
- dsFallback: true（DeepSeek HTTP 401 invalid api key，tail e5bb，同 R2394–R2405；新卡本地收录/文案，未升昂贵模型）
- discordPeekDeferred: true（本 runner 无浏览器登录 Discord，沿用延期，不催登录）
- lastFullAfterReset: 2387（本轮非重置后全量补扫）
- fatCursors frozen: agentPad 387 / bnAgent 169 / elysium 283 / freeMint 66

## X quota
- remainingBefore: 16
- remaining: 6
- xReads: 6（主路径 6 + 静号 0；探针 1 计入 must/探路）
- xReadsMain: 6
- xReadsSilent: 0
- xReadsProbe: 1
- mode: near-exhausted
- softCap: 8
- minSpend: 6
- silentCap: 0（不计进 softCap 加总；near-exhausted 强制为 0）
- ufAccountShard: 24
- eveningReserve: 80
- resetAtCST: 2026-12-04 08:00 CST
- note: remainingBefore=16（开跑探针前；R2405 结束后 footer 42，开跑前共享占用约 26）。本轮主路径 6 次（探针 1：UF 下一号 @ninjaa_turtles_ 为 Not Found，本轮不连刷 + UF 分片 1 + must/≤2h 3 + 新卡官号档案 1），命中 minSpend 6、未超 softCap 8。near-exhausted（remaining<50）：只跑 UF+必盯/≤2h，薄栏独立 KW、核心栏 KW、mentions、厚表分片均顺延。结束后 remaining=6（算术 16-6=10，中途另有共享占用约 4）。

## UF cursor
- start: 675 @ninjaa_turtles_
- kept: 24（@ninjaa_turtles_ → @MineCatNGU）
- next: 699 @jiepanfun
- wrap: false
- shardReads: 1
- ufCursor: 699
- 探针确认 @ninjaa_turtles_ 本轮 Not Found，未连刷；已包含在 UF from: 合查中，无帖。

## laneReads
- 薄栏独立 KW：LayerZero=false, Tape/电路=false, GIWA=false, DogeEVM=false, BTC=false, Starknet=false（near-exhausted，按规则延后）
- 核心栏：打新=false, 挖矿=false, 台子/Meme=false, GO盘=false, Elysium=false
- mentionsThis: none
- mentionsRest: none
- mentionsNext: Starknet / LayerZero / Tape（沿用 R2405 未跑完的下一轮）

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- deferredHandles: []
- skipReasons: silentCap=0（near-exhausted），未打静号
- lane: DogeEVM（2406%11=8）
- userQuery: DogeEVM
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- antagent：ANTAGENT（@ANTAGENT_BSC，xUserId 1553238666863972352，资料栏开号 2022-07-30 12:39:03 CST，178 粉 / 18 帖，未认证）。简介称 Many ants, one card, shared yield，Anthropic 主题池，支持币安 Agent 钱包。资料栏网站 https://flap.sh/apps/antagent?lang=zh，Telegram https://t.me/ANTAGENT2。官帖 https://x.com/ANTAGENT_BSC/status/2128315226290614478 称预售今日开始，基于 ANTB（tokenized Anthropic stock）池与 Flap 基础设施，预售 8,429 张（标题还写 777,777 total cap），阶梯定价从 0.02 ANTB 起；约 17:46 CST https://x.com/ANTAGENT_BSC/status/2128425373268668458 称 officially live；约 18:23 CST https://x.com/ANTAGENT_BSC/status/2128433608490971590 称上线仅 30 分钟即全部铸完，8,429 张售罄，预售结束并进入 next chapter。本箱访问官方 Flap 入口为 HTTP 403「该服务在您所在的地区不可用」，本轮未见独立核验的代币 CA。本卡由 UF 分片里 @fagent_ 的转发补到，已写入 flapPadWatch。category=打新，status=watching，focus=false，hasTwitter=true，le2h=false。预售已结束，不是当前 ≤2h 铸造窗。dsFallback 本地收录。

## updates (not re-notify)
- 99901-fun：官网仍 HTTPS 200、标题 Launch Countdown，datetime=2026-12-03T13:30:00Z（今晚 21:30 CST）；本窗官号无新于已记录的 15:30 CST「6 hours to go」帖。尚未进入 ≤2h（约 19:30 CST 起算），不单开。
- mopao：本窗官号无新于已记录的 17:37 CST 帖，档期仍为今晚 23:00 CST 经 @MontraXYZ 在 Elysium 上线。官网 mopao.xyz 仍 HTTPS 200。尚未进入 ≤2h（约 21:00 CST 起算），不重推。
- keystrokenft：官号 18:29 CST 回复确认持仓资格与档期（快照 12-04 16:00 CST、开铸 12-04 22:00 CST），与 R2405 已记录的 Terminal 仅持仓免费铸一致，尚未进入 ≤2h，不重推。
- cashmere-mountain：官帖 18:04 CST 称 24 hours until barn mint，铸页 https://mountain.cashmere.exchange/#sale 仍可达，与既有 Founding Barn GTD 2026-12-04 18:00 CST 一致，不是 ≤2h，不重推。
- fagent：@fagent_ 本窗转发了 ANTAGENT 开盘与售罄官帖，不是 FAGENT 自己的新开铸。官网 https://fagent.live/ 仍 HTTPS 200，页上显示已铸造 37,041 / 总发行 770,000，属既有进行中的公平铸，不按新开盘重推。
- typesol：官帖介绍 TypeSOL 程序哈希用法，属产品更新，不是 mint/open，不重推。官网 typesol.com 仍 HTTPS 200。
- sheafcash：本窗官号无新帖，仍无精确开盘钟点与 CA，不按 ≤2h，不重推。
- cartoon-money：本窗未见把既有 2026-12-04 档期提前的官宣，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，块高 45329 / 2026-12-03 19:11:13 CST（R2405 为 45261 / 18:38:52 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。R2387 已通知 ATLAS is live，不重推。
- canton.network 仍 HTTPS 200；https://playground.token.works/ 仍 HTTPS 200；glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 标题仍为 Glaze.Network Is For Sale - Stan，只刷 lastChecked。

## skipped
- UF 分片其余账号本窗无新的极早期官宣；@ninjaa_turtles_ 本轮资料 Not Found，未连刷。
- Czcatz / Puffoo / Bellborn 本窗无官号新帖。

## push
- pushSha: 645f1827dd0df4590e98b9de4045a5fdddd13b5b
