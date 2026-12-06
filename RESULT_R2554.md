# RESULT R2554

- round: 2554
- time: 2026-12-06 15:27 CST (Asia/Shanghai)
- mode: pace
- remainingBefore: 251
- remaining: 219
- xReads: 28
- xReadsMain: 25
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 212 @ExtinctInc
- ufShard: 150 @starx_xlayer → 212 @ExtinctInc n=48 wrap=false
- fatCursors: agentPad 231 / bnAgent 290 / elysium 115 / freeMint 359
- mentionsThis: Tape/电路, GIWA, DogeEVM
- mentionsRest: 打新
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 挖矿
- lastFullAfterReset: 2387
- docsSynced: true
- dsFallback: true
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- newThisRound: ["qpadsolana", "funguysrh"]
- le2h: ["qubyt"]
- candidateCount: 5637
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: 24f1801

## laneReads
- userFollowWatch shard: ran (2 queries, 48 unique, 150 @starx_xlayer → 212 @ExtinctInc, wrap=false)
- must/≤2h: ran (2 batches; included newly admitted @TapeFomo from R2553)
- thinWatch: ran (4 batches; 201 unique after dedup, 12 already in UF/must)
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran (0 hits, still counted)
- thinKW BTC: ran
- thinKW Starknet: ran (0 hits, still counted)
- coreKW: ran (3: 挖矿/Elysium/台子/Meme; GO盘 and 打新 deferred this pace rotation after R2553 ran 台子/Meme/GO盘/打新)
- mentionsThin Tape/电路, GIWA, DogeEVM: ran (as announced last round)
- mentionsRest 打新: ran
- fat agentPad/bnAgent/elysium/freeMint: ran (186→231 / 266→290 / 89→115 / 333→359, no wrap this round)

## silentAccounts
- ran: true
- seen: 61
- sentToReview: 0
- admitted: 0
- skipped: 61
- deferredHandles: []
- skipReasons: too_many_posts 47, no_product_signal 3, already_in_library 10, not_new 1
- lane: 台子/Meme
- index: 2
- userQuery: launchpad
- mentionQuery: has:mentions (launchpad OR "bonding curve" OR SocialFi OR Buzzchain OR buzzchain.io OR pseudochain OR "Proof of Engagement" OR hostile.xyz OR hostilexyz OR "stock launchpad" OR "stock token" OR telemarket.org OR Telemarket OR "Oracle DAO" OR "prediction market") -is:retweet
- searchUsersFallback: search_posts_all
- secondGun: search_posts_all mentions (queue empty)
- admittedIds: []
- note: silentCap=2，在 softCap 之外。search_users 不可用，第一枪回退 search_posts_all query=launchpad（本轮静号栏按 index=2 轮到 台子/Meme，属全栏轮换，不是把静号固定在 Elysium，也不是用静号代替薄栏 KW）。队列空，第二枪搜别人帖子里的 @（官方 mentionQuery），不解析空队列。filter 后 sentToReview=0，admitted=0，skipped=61（too_many_posts 47 / no_product_signal 3 / already_in_library 10 / not_new 1）。主扫描新收 qpadsolana、funguysrh 不计入 silentAccounts.admitted。未改写历史卡。未用④换③。

## xQuota note
R2554 为重置后第十三轮 X 扫描（R2542 已是本配额日第一轮，故不是 post-reset-full）。开跑 remainingBefore=251；探针 earlyscoutquota 后 250/1000。相对 R2553 收工 280，共享占用约 29。主路径 25 次（UF2+must2+thinWatch4+fat4+thinKW6+coreKW3+mentionsThin3+mentionsRest1）。核心栏跑 挖矿/Elysium/台子/Meme（补上轮推迟的前两项并再跑 台子/Meme；GO盘 与 打新 轮空）。mentions 按上轮预告跑 Tape/电路、GIWA、DogeEVM + 其余 打新。主路径 25 高于 softCap 18，是为保住 ②③ 与四张厚表分片+薄栏全读，不是砍栏。另静号 2 次在 softCap 之外，探针 1 次。收工 remaining=219/1000（扫描期间额外共享占用约 4）。六条薄栏独立 KW 均已跑（DogeEVM、Starknet 0 命中仍计已跑）。UF 150 @starx_xlayer 起前进 48 个至 212 @ExtinctInc。未砍①，未用④换③。额度够，实际主路径 25 ≥ minSpend 18。

## admits
- qpadsolana / Quantpad（quantpad.family）（@qpadsolana）：Solana 后量子发币台。官网 https://quantpad.family/ 本轮 HTTPS 200，标题 Quantpad · Post-Quantum Launchpad & Trading Terminal，页内回链 @qpadsolana（siteXMutual=true）。官号 2026-11-23 23:23:52 CST 开号，本轮 92 粉 / 9 帖。$QPAD is live 只在第三方转帖里见到，未再消耗 X 额度去读原帖；自称 CA dd5KBMwr7dRmy8ZevsqTFjEdkoHAaq3ay5wJVbTpump，未独立核验。新卡 focus=false，已补进 userFollowWatch。与库内已有 quantPAD（@useQuantPad / quantpad.run，id quantpad）和 QuantPad（@quantpadcfd / quantpad.cfd，id quantpad-cfd）不是同一项目（为此用 id qpadsolana，避免撞 id）。不是 ≤2h 铸造窗。
- funguysrh / FunGuys（@Funguysrh）：Robinhood Chain 上 2,222 份蘑菇 NFT，自称 Free mint coming soon，未见开铸钟点。无独立官网。官号 2026-11-29 21:56:22 CST 开号，本轮 112 粉 / 22 帖。新卡 focus=false，已补进 userFollowWatch 与 freeMintWatch。不是 ≤2h。

## updates (notify)
- qubyt / Qubyt（@qubytfun）：官方帖 https://x.com/qubytfun/status/2129472624246010083 于 2026-12-06 15:06:51 CST 称 QBYT is live on Starknet mainnet，可在 Ekubo 与 AVNU 交易，流动性已锁，并设 10 分钟 3.33% 钱包上限（按开盘时刻推算约 15:16 CST 已过）。随后官帖给出 CA 0x44e0672fd5e50de73696693d3d9eebf3a06490d8b0012b6f0203c0d5325eccc（未独立核验；第三方 @klipguy 多写了一个 0）。发射台网页 https://qubyt.fun/ 本轮 HTTPS 200，标题 Qubyt — quantum launches on Starknet，页面仍写还要过一会儿才开。R2553 卡片仍写 mainnetDeployed=false。这是库内已有卡的首次主网开盘，且开盘信号距本轮 ≤2h，故 le2h=true、status=live，需要通知。不是新卡。

## skipped (not admitted)
- @JoshuaMorgmaz1 / @Jayvz9e — QPAD 转帖号，不是项目官号
- @QuantResistance — 1 粉 / 2 帖，quantr.fun NXDOMAIN，仍在开发，不够收
- @ciat6w / @Unknownbdvt / @Sony30193 / @Nuramin5689 — 评论号
- @MiramcpXYZ — miramcp.xyz 写 Private work for AI agents, over MCP，不是打新/发币台，页内无官推
- @DigiGolds999 — 库内已有 digigolds 的小号
- @Enangenong1 — Yoraku 农号
- @Elyon_Chain — 23,511 粉，2026-05 开号，不够极早期；站点 403 CF
- @glasslineapp — Windows 11 界面应用，不是加密打新
- @Numpayapp — 2025-07 开号，2893 粉，不够极早期
- @RetiumChain — 约 16k 粉的 L1，不够极早期
- @klipguy — Qubyt 评论/转发号
- already in library this window: overdriveagents, gama_giwa, undeadordinals, mutantlabrh, zero_kitties, pixel-puffins, agenx, writ_fi, zayrotrade, qubyt, coinop-tape 等

## schedule updates (no re-notify)
- pixel-puffins: still 2026-12-06 22:45 CST OpenSea free mint, not yet ≤2h (OpenSea collection HTTPS 200)
- satlings: official still 2026-12-07 00:00 CST, not ≤2h (satlings.xyz HTTPS 200)
- agenx: official still 2026-12-07 00:00 CST, not ≤2h (agenx.app HTTPS 200)
- theeyesbtc: still Tuesday 2026-12-08, no exact clock this window
- coinop-tape: Season 0 entries close 2026-12-07 00:00 CST; tournament window, not a mint, no re-notify
- universalcapy: official “Round 3 mint has closed” at 2026-12-06 14:57:38 CST — prior 22:00 CST Shinobi Keys window treated as un-reconfirmed/closed, no re-notify
- ingothook / tapefomo: no new clock this window, no re-notify

## other
- Canton / Glaze / TokenWorks lastChecked brushed this apply; live site check: playground.token.works 200 “Playground · TokenWorks”; belikejose.cc 200 “JOSÉ | Be like José. Keep digging.”; bulloncanton.cc 200 “BULL ON CANTON | THE BULLS ARE ONCHAIN.”; loloncanton.xyz 200 “LOL Canton Network”
- Discord Peek: no browser used this round; last successful peek was R2525 and is stale; R2552 peek hit Discord login wall; discordPeekDeferred=true, not faked
- DeepSeek not retried this round (known HTTP 401, key suffix e5bb since R2394); local fallback only, no high-cost model
- start_time main=2026-12-05T21:30:00Z; silent=2026-12-04T21:30:00Z
- previous newThisRound was ["tapefomo"] (cleared)
- official Qubyt live post time 2026-12-06 15:06:51 CST (Asia/Shanghai)
