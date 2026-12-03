# R2405 RESULT

- time: 2026-12-03 18:44 CST (Asia/Shanghai)
- round: 2405
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: true
- notifyReason: 真新收录 popularfi（Popular / @popularfi_xyz，GIWA 测试网发射台）。无已核实的新 ≤2h 铸造/开盘窗。
- dsFallback: true（DeepSeek HTTP 401 invalid api key，tail e5bb，同 R2394–R2404；新卡本地收录/文案，未升昂贵模型）
- discordPeekDeferred: true（本 runner 无浏览器登录 Discord，沿用延期，不催登录）
- lastFullAfterReset: 2387（本轮非重置后全量补扫）
- fatCursors frozen: agentPad 387 / bnAgent 169 / elysium 283 / freeMint 66

## X quota
- remainingBefore: 57
- remaining: 42
- xReads: 15（主路径 15 + 静号 0；探针 1 计入 must）
- xReadsMain: 15
- xReadsSilent: 0
- xReadsProbe: 1
- mode: tight
- softCap: 10
- minSpend: 10
- silentCap: 1（不计进 softCap 加总）
- ufAccountShard: 40
- eveningReserve: 80
- resetAtCST: 2026-12-04 08:00 CST
- note: remainingBefore=57（开跑探针前；R2404 结束后 footer 89，开跑前共享占用约 32）。本轮主路径 15 次（UF 1 + must 1 含探针 + 薄栏 Watch 5 + 薄栏 KW 6 + mentions 薄栏 2），略超 softCap 10 以保住薄栏 Watch 全读与六条独立 KW；核心栏 KW 与其余 mentions 按 tight 预算顺延。静号 silentCap=1 但本连接器无 search_users，未打静号。结束后 remaining=42（与算术 57-15 一致，未见中途共享占用）。

## UF cursor
- start: 635 @MehcatBNB
- kept: 40（@MehcatBNB → @reaperexe_）
- next: 675 @ninjaa_turtles_
- wrap: false
- shardReads: 1
- ufCursor: 675

## laneReads
- 薄栏独立 KW：LayerZero=true, Tape/电路=true, GIWA=true, DogeEVM=true, BTC=true, Starknet=true
- 核心栏：打新=false, 挖矿=false, 台子/Meme=false, GO盘=false, Elysium=false（tight 预算顺延）
- mentionsThis: GIWA / DogeEVM
- mentionsRest: none
- mentionsNext: Starknet / LayerZero / Tape

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- deferredHandles: []
- skipReasons: 本连接器无 search_users（GET /2/users/search）；silentCap=1 但无法按 plan 调用，未用推文搜索或砍栏替代
- lane: GIWA（2405%11=7）
- userQuery: GIWA launch
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- popularfi：Popular（@popularfi_xyz，xUserId 2099336130839597059，建于 2026-09-14 11:15:12 CST，779 粉 / 412 帖）。官帖 18:27:18 CST 称已在 @GIWA_by_Upbit 测试网上线发射台（发币/交易/毕业），仅测试 ETH、无真实价值（https://x.com/popularfi_xyz/status/2128435901642522934）；18:27:21 CST 称现为测试网、为 Giwa 主网做准备（https://x.com/popularfi_xyz/status/2128435914799989036）。官网 https://popularfi.xyz/ HTTPS 200，标题 POPULAR · Launchpad and aggregator on Sui and Elysium，与官号互证；站内有 /?net=giwa，同时已是 Sui 发射聚合（页上可见 24h 成交约 $61.5k、40 个代币）。category=GIWA，status=testnet，focus=false，hasTwitter=true。标题还写 Elysium，但本轮未见独立核验的 Elysium 部署，不进 Elysium 栏。不是主网，不是 <=2h。dsFallback 本地收录。

## updates (not re-notify)
- 99901-fun：官网仍 HTTPS 200、标题 Launch Countdown，datetime=2026-12-03T13:30:00Z（今晚 21:30 CST）；本窗官号无新帖。尚未进入 <=2h（约 19:30 CST 起算），不单开。
- mopao：官帖 17:37 CST 再次确认 $MOPAO launch today, 15:00 UTC on Elysium Via @MontraXYZ（今晚 23:00 CST）。官网 mopao.xyz 仍 HTTPS 200。档期与既有记录一致，尚未进入 <=2h（约 21:00 CST 起算），不重推。
- keystrokenft：官帖 18:20 CST 宣布 Terminal（Chapter 03）仅持仓免费铸：快照 12-04 16:00 CST，开铸 12-04 22:00 CST，供应 1555，无公开铸。档期此前已记录，尚未进入 <=2h。Syndicate 售罄已通知过，不重推。官网仍 HTTPS 200，标题仍为 Chapter 2。
- secretwiz-rgb：官帖 18:22 CST 称 SecretWiz 已在 Bitcoin RGB 上线 Grimoire，可预览 WIZ 分配。铸造售罄已处理，不是新的开铸窗，不重推。官网 secretwiz.xyz 仍 HTTPS 200。
- luminaries：官帖 18:12 CST 介绍 Luminary V2 实时 call board。是产品更新，不是 mint/open <=2h，不单开。
- flopx：官帖称已在 fomo 获得 team tag，并公示团队钱包 0xc24ed03cd53684c18075191514e740b64a8d5aff。不是新的开盘窗，不重推。
- zeroportlaunch：无更新于已记录的风险提示，不是开盘，不重推。
- globemkts：官帖介绍跟看来源 UI；仍自称 live。不是新的 mint/开盘，ATLAS 可达已在 R2387 通知，不重推。
- six-family：继续称 $SIX 是 #PONSv3 首个代币。桥已开已在 R2400 通知，不重推。
- aquilon：官帖称 Token soon，唯一真实 CA 将由本账号公布。尚未给 CA，不是开盘，不重推。顺手清掉过期的顶层 le2h 标记。
- isobath：官帖汇报首笔市场借贷已在链上完成。不是 mint/open <=2h，不重推。
- hashpad：本窗无新官帖。开用窗已结束，官方 CA 已在 R2401 通知，不重推。顺手清掉过期的顶层 le2h 标记。
- offrail：本窗无新开盘事实。launch day 已记录，不重推。
- namu：GIWA 测试网 launchpad 仍 live，不是主网、不是 <=2h，不重推。
- giwater：waitlist 自称超 2 万，仍是主网等待名单，不重推。
- giwaup：本窗未见官号新帖。第三方称 Tilekeepers 在主网日开铸，主网日仍未定，不重推。
- zero-chain：https://public.evm.zero.layerzero.network 仍可达，eth_chainId=0x80ea=33002，web3_clientVersion=zero-evm-zone/full-node/0.1.0，块高 45261 / 2026-12-03 18:38:52 CST（R2404 为 45150 / 17:59:17 CST），只是出块进度。另探 public.evm.atlas / zeroatlas / zerointerop / interop / mainnet.layerzero.network 仍为 SSL UNEXPECTED_EOF。R2387 已通知 ATLAS is live，不重推。
- canton.network 与 TokenWorks playground 仍 HTTPS 200；glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 标题仍为 Glaze.Network Is For Sale - Stan，只刷 lastChecked。

## skipped
- TheEyesBTC 免费铸「即将宣布」为推广向赠送，无已核实官网/日期，不收录。
- DeSpell 测试网空投喊单，不收录。
- hamrdotfun / BarkSwap / Doge Museum / Laika DogeOS 等已在库。

## push
- pushSha: 051af9651a62440f7e99f3826c983df48d402703
