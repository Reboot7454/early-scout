# RESULT R2583

- round: 2583
- time: 2026-12-07 08:27 CST (Asia/Shanghai)
- mode: post-reset-full
- remainingBefore: 984
- remaining: 940
- xReads: 44
- xReadsMain: 41
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 50
- minSpend: 24
- silentCap: 2
- ufCursor: 509 @bububullfun
- ufShard: 395 @torpornet → 508 @nuxusapp（unique=80，wrap=false；下一 cursor 509 @bububullfun）
- fatCursors: agentPad 444 / bnAgent 147 / elysium 243 / freeMint 491
- mentionsThis: Tape/电路, GIWA, DogeEVM, LayerZero
- mentionsNext: BTC, Starknet
- mentionsNextRest: 打新
- coreKwThis: 打新, GO盘, 挖矿, 台子/Meme, Elysium
- coreKwDeferred: []
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: 9 new admits（含正在免费铸造的 Schrödinger Cats）；既有 Pixel Puffins / Satlings 官宣已开铸，但其开窗此前已通知，不重推；无新的首次 ≤2h 窗
- newThisRound: schrodinger-cats, hexagon-labs, nova-starknet, hermes-liquid, hydra-elysium, monetas, lockpad-pf, fom-capital, x0x-live
- le2h: []
- openedThisRound: []
- candidateCount: 5648
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: b9b23a48a7465bf38c447ed9999fa58c54dd29a0
- focusBanRespected: true

## laneReads
- userFollowWatch shard: ran（4 reads；395 @torpornet 起 80 账号，止 508 @nuxusapp，cursor 前进至 509 @bububullfun，wrap=false）
- must/≤2h: ran（3 reads）
- thinWatch: ran（9 batches / 204 unique）
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran
- thinKW BTC: ran
- thinKW Starknet: ran
- fat agentPad: ran（368 polyformcash → next 444 abtc_agent，n=30）
- fat bnAgent: ran（81 CrestOnBNB → next 147 shibagentid，n=30）
- fat elysium: ran（213 Elytypess → next 243 nouns_elysium，n=30）
- fat freeMint: ran（458 INMATES_RH → next 491 kangozro，n=30）
- coreKW 打新: ran
- coreKW GO盘: ran
- coreKW 挖矿: ran
- coreKW 台子/Meme: ran
- coreKW Elysium: ran
- mentionsThin Tape/电路: ran
- mentionsThin GIWA: ran
- mentionsThin DogeEVM: ran
- mentionsThin LayerZero: ran
- mentionsRest 挖矿: ran
- mentionsRest 台子/Meme: ran

## silentAccounts
- ran: true
- seen: 10
- sentToReview: 0
- admitted: 0
- skipped: 10
- deferredHandles: []
- skipReasons: {too_many_posts: 10}
- lane: BTC
- index: 9
- userQuery: Ordinals mint
- mentionQuery: null
- searchUsersFallback: search_posts_all
- secondGun: get_users_by_usernames
- admittedIds: []
- reviewedRejected: []
- reads: 2
- note: silentCap=2，不计入 softCap。index=9 BTC，userQuery「Ordinals mint」，全栏轮换未锁在 Elysium/BNB/Robinhood。search_users 工具不可用，第一枪 fallback 为 search_posts_all；队列非空，第二枪批量解析上一轮 deferredHandles（Counselor_Ayo, sovrentech, RxMannaPK, clanceeinfinity, cypherpunk, FlareNetworks, HugoPhilion, FlareDevHub, Hex_Trust, HOSTPAY_SOL）。10 个全部 too_many_posts，不送审、不收录，队列清空。payload 在 /tmp 与本机 _r2583_x，未提交。未改轮次号、未改写历史卡。pqsbcats / Schrödinger Cats 经主路径 kwThin:BTC 收录，不记入 silent admitted。未用④换③。

## xQuota note
R2583 为 08:00 CST 日额重置后本配额日第一轮（上一配额日第一轮是 R2542，已过 08:25，当时不是 post-reset-full）。开跑先查 remaining，再 python3 scripts/x_budget.py remaining=983 SCOUT_ROUND=2583。08:17 CST 时 remaining≥950 且 minute<25，mode=post-reset-full，softCap=50，minSpend=24，silentCap=2，alloc uf=4 / mustLe2h=3 / kwThin=6 / kwCore=4（实际跑满 5 条核心栏，因 softCap 允许）/ mentionsThin=4 / mentionsRest=2 / ufAccountShard=80 / silent=2。探针 earlyscoutquota_r2583 后 remaining=983/1000（开跑前约 984，共享占用约 16）。start_time 取约 24h 回看 2026-12-06T00:17:00Z（覆盖隔夜 zero-x）。主路径 41 次：① UF 分片 4、② 必盯/≤2h 3、薄栏 Watch 9、厚表分片 8、③ 六条薄栏独立关键词各 1、⑤ 核心栏 5（含打新，清掉连续 29 轮 GO盘/打新欠账）、⑥ 薄栏 mentions 4、⑦ 其余 mentions 2。④ 静号 2 次在 softCap 之外。同 handle 每轮只读 1 次。xReads=44（probe 1 + main 41 + silent 2），不低于 minSpend=24，也未远超 softCap=50。收工 remaining 约 940/1000。首波曾遇共享 X HTTP 429（非用户日额耗尽，未计读），等到 00:21:16Z 与 00:23Z 后分批重试成功。薄栏/厚表 from: 查询在花费前按 qlen≤512 重切。未砍①，未用④换③，六条薄栏独立 KW 均跑到。打新关键词本轮已跑，coreKwDeferred 清空。下轮 mentionsNext 为 BTC、Starknet；mentionsNextRest 为 打新。未为凑额度探索性读。

## admits
- schrodinger-cats（@pqsbcats / https://www.schrodingercats.xyz/）：Bitcoin 抗量子（PQSB）像素猫 Ordinals，总量 2,100，经 Ord Dropz 免费铭刻。官网 HTTPS 200 且回链 @pqsbcats。2026-12-07 08:16 CST 官帖称正在免费打，已确认 250+（另有 40+ 锁定中），0 mint 费仅付 BTC gas。官号约 11 天、101 粉。与库内 schrodingerhook 不是同一项目。真新且铸造进行中，通知。
- hexagon-labs（@hxglabsxyz / https://hexagonlabs.xyz/）：Elysium / HyperCore 无需许可 keeper 网络。官网 HTTPS 200。06:55 CST 官帖称 Elysium 首日 1,451 笔订单、1,113 笔成交、22,332 美元成交额。开号约 8 天、0 粉 / 4 帖。明确部署在 Elysium。
- nova-starknet（@NovaStarknetBot / https://www.tradewithnova.online/）：Starknet Telegram 交易/发币机器人。官网 HTTPS 200。当天开号，39 粉。08:05 CST 官帖介绍如何从 Telegram 直接在 Starknet 发币。
- hermes-liquid（@hermesliquid / https://hermesliquid.xyz/）：自称 Elysium 上最高 1000x 永续。官网 HTTPS 200。开号约 3 天、219 粉。资料栏自报 CA 0x1de6DC5e51967671Bbc85244A5cE29aeF141B7D9，未独立核验。无精确开盘钟点。与 encrypted-finance 同赛道不同项目。
- hydra-elysium（@HydraOnElysium / https://hydrafi.io/）：Elysium 上的 HYPE 流动性金库。官网 HTTPS 200，标题写明 Elysium。07:49 CST 官帖称现有金库已在产生费用，并在建 MONTRA/KNTQ v4 hook 池。开号约 7 天、225 粉。
- monetas（@monetastrade / https://www.monetas.trade/）：链上外汇，结算在 Elysium。官网 HTTPS 200。07:42 CST 官帖称首笔 FX 已在 Elysium 成交。开号约 7 天、74 粉。
- lockpad-pf（@Lockpad_pf / https://uselockpad.fun/）：Solana / pump.fun 后量子 SLH-DSA 封印发币台。官网 HTTPS 200。当天 07:54 CST 开号，0 粉 / 1 帖。与库内 lockpad（@usedlockpad / locklaunch.fun）同名不同项目。
- fom-capital（@FomLaunch / https://fom.capital/）：FOM 发币台，官网已有 Launchpad 与 LaunchPass 质押。开号约 9 天、2,676 粉。无精确新盘钟点。
- x0x-live（@x0xlive / https://x0x.live/）：Solana 代币经济可视化编程工具。官网 HTTPS 200。开号约 2 天、77 粉。资料栏自报 pump.fun CA，官帖称已有一笔金库创建的发币。CA 未独立核验。

全部新卡 focus=false，均有推特链接。评分与文案为本地兜底（dsFallback）。

## updates (no re-notify)
- pixel-puffins：08:01 CST 官帖确认 Minting is now live（即时揭示），稍早官帖写 3,875 / 7,472 minted。官方开铸钟点 2026-12-06 22:45 CST 已过，R2566 已通知该 ≤2h 窗（le2hAlreadyNotified.pixel-puffins-2026-12-06-2245），已改 live，不重推。
- satlings：02:11 CST 官帖确认已开铸（1,100+ minted），白名单 04:00 UTC=今日 12:00 CST 关闭后公售 6,000 sats。官网 satlings.xyz HTTPS 200。R2566 已通知既有 00:00 CST 窗（le2hAlreadyNotified.satlings-2026-12-07-0000），已改 live，不重推。新的白名单截止/公售 12:00 CST 核验时约 3.5 小时，尚未 ≤2h，本轮不提前通知。
- quantum-punks：官帖再确认 WL 12:00 UTC=20:00 CST 免费 1/钱包、公开 13:00 UTC=21:00 CST 0.00005 BTC。官网 quantumpunks.fun HTTPS 200。核验时距白名单铸约 11.5 小时，不是 ≤2h，不提前通知。
- encrypted-finance：07:05 CST 官号称 We are launching today，仍无精确钟点。官网 encrypted.finance HTTPS 200，页上仍有 Start Trading。不把 today 改成 live，不是 ≤2h，不重推。
- chunk-punks：官号仍写 OpenSea 免费铸 soon、在收 30 个 GTD 钱包，无开铸钟点。官网 chunkpunks.xyz HTTPS 200。不重推。
- theeyesbtc：官号仍称铸造细则今晚发 Discord，开铸仍为 Tuesday（2026-12-08），无精确钟点。不重推。
- lockpad：在旧卡上注明与新卡 lockpad-pf 不是同一项目。
- Canton / Glaze / TokenWorks：本轮独立 HTTP 复核 lastChecked。canton.network 200；glaze.network 仍为待售页；glazecorp.io 429；playground.token.works 200。

## skips
未收录跟风/转发与无官网互证的 meme 喊单。静号 10 个因 too_many_posts 全部跳过，不送审。0 帖且粉丝≥500、站点没确认存活、也没有链上证据的规则本轮未触发（这 10 个是帖数过多而非空壳）。

## notes
- Discord Peek 仍推迟（discordPeekDeferred=true）。上一轮成功尝试停在 Discord 登录墙（R2564peek，约 21:14 CST）。本轮无浏览器补 Peek，请父代理在有会话时立刻补 Discord Peek。
- 未重试 DeepSeek 密钥。
- 未把 LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet 关键词或官号 mentions 并进 Elysium / BNB / Robinhood 大搜索。
- 同步：已跑 bash scripts/sync_docs_panel.sh，docs/data.json 为面板瘦身副本（cands=570），与根目录完整 data.json 一并提交。
