# RESULT R3491

- 时间：2026-12-26 00:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.449 -> 114.447 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1046 -> 1096 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2986242)

## 新收录 (5 张)

- the-bivlo｜Bivlo｜@the_bivlo｜打新｜focus:false｜links.x=https://x.com/the_bivlo｜这是极早期 Solana NFT 官号，官号自己公布 Dec 30 以 0.05 SOL 开 mint 和 1000 张限量，现在仍可参与。
- inkedbonesnft｜Inked Bones｜@inkedbonesNFT｜打新｜focus:false｜links.x=https://x.com/inkedbonesNFT｜这是极早官号（tw=1），官号自己预告 Ink Chain 2,500 张 NFT、0.008 ETH 于 2027-03-04 上线，仍可提前参与。
- printrarmy｜Printr.Army｜@PrintrArmy_｜打新｜focus:false｜links.x=https://x.com/PrintrArmy_｜项目自己的官号已预告 $ARMY soon（12-20、12-24），代币尚未发行；士兵等级和每周奖励都可以加入，虽然没公布具体钟点，仍符合极早期可参与这一条件。
- polybothome｜Polybothome｜@polybothome｜台子/Meme｜focus:false｜links.x=https://x.com/polybothome｜Solana 上 Polymarket 交易机器人发射台，官号极早期且今日上线、仍可用 0.03 SOL 发射 bot 代币，符合「官方推特+极早期可参与」两条。
- deepenfi｜Deepen｜@deepenfi｜台子/Meme｜focus:false｜links.x=https://x.com/deepenfi｜Ink 链上的官方账号，账户极早期；$DEEPEN 上线仅数日，LP 挖矿、Ink Points、NFT 做市场景仍开放参与。

## 观察 / 拒绝

- watch (1): @redactpad（虽为极早期官方号（12-23 新建）且定位 private token launchpad，但 0 推文、无官网、无任何官号预告或参与入口，无法确认仍可参与，暂列观察。）
- reject (28): @Super_Guyue（这是 Flap 合作 KOL/群主，发布行情和抽奖类内容，并非项目官号，因此不予建卡。）, @rootnepp（这是个人 NFT 白名单抽奖或转发号，不是项目官号，因此不予收录。）, @1XNEXORIAN（该号没有任何推文，也没有官网和项目定位，仅与抽奖号关联，无法证实是项目官号。）, @jcspinell（这是 CollabFund 的 GP 个人 VC 账号，发布投资观点，不是打新项目官号。）, @RyanMWexler（这是 Signalfire 的 VC 投资人个人号，讨论 AI 与投资，不是项目官号。）, @arpanpunyani（这是 GarudaVC 的 GP 个人号，发布投资组合动态，不是参与型打新官号。）, @christine_tsai（这是 500 Global VC 的 CEO 个人号，以生活类内容为主，不是打新官号。）, @AtomusVentures（这是机构 VC 账号，没有任何推文，也没有打新或代币发行信息。）, @PoolzPad（2023 年即上线、$POOLZ 已发行、$MISFIT 公募已开跑的成熟发射台，不属于极早期仍可参与的新卡。）, @orxyne（免费的代币索引器 API 和 MCP 工具，属于开发者基础设施，没有发行或参与点；仅提及 Elysium，也不算具体的 Elysium 部署。）, @deadpouule（这是 Hookit 创始人个人号，@hookitfun 已上线运营并有大量代币在交易，不属于极早期项目官方号。）, @grokmetaverse（机器人式刷屏 presale 推广，声称先上币安、Coinbase 或 Tier1 CEX，这些话没有依据；账号是 2021 年的老号，也有诈骗特征。）, @Zibitechfun（Solana 上的后量子安全 SDK 和硬件基础设施，12-24 已发布代币合约，属于已经发币上线的基础设施，不是打新。）, @clanker_world（2024 年上线、日均发多条的老牌 Base 发射台，代币早已发行，不属于极早期新卡。）, @AnubisLayer1（主网去年 4 月就已上线，已有 2.8 亿笔交易和 20 万合约，LayerZero 跨链也已经接入，属于老项目而不是极早期；LayerZero 只是自称，尚未核实。）, @donordotcharity（Flap 上的慈善发射台，$DONOR 已上线并开始回购，首日就募到 2 万美元，属于已经发币上线，不是未开盘的早期打新。）, @Hannah_juzi（华语个人 KOL/交易观察号，内容为行情与观点评论，非项目官号，无任何可参与铸造/预售。）, @world_of_stark（Starknet 上链上卡牌游戏（开放 testnet 试玩），属游戏类，按规则游戏不收，无代币首发。）, @Multisea_io（多链 NFT 聚合器/跨链托管桥，属已上线基础设施而非打新发售，无新代币或白名单窗口。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新无关。）, @justbrunoc（个人 KOL 账号，推文为杂谈与工具测评，无自有项目或代币发售。）, @Avimanyutwt（个人号，bio 称 stealth mode 但推文均为 AI 工具与新闻转发，无具体项目或发售入口。）, @3d_punk（NFT 艺术家个人号，主要是转推与行情感想，无项目发射。）, @bitcoin2themars（中文 KOL 个人号，推文为语录与行情互动，无自有项目或代币发售。）, @Jiajia_OKX（OKX 社区大使/品牌经理个人号，内容为直播抽奖与科普，非打新项目。）, @EMPEROR158519（个人 KOL/社区成员号，只转发内容和参与 TapeOut 社区互动，没有自己的项目或开盘预告。）, @xing8047（个人 KOL 号，内容主要是「深挖小孩哥」个人研究，以及游戏拉新充值推广，不是项目官方账号，也没有开盘预告。）, @iqramband（Venmo 联创的个人账号，主要推广已在 Solana 上线的 $HELP meme 和 JellyTerminal，属于个人账号或已发币项目，不是极早期可参与的打新。）
- 404/失效 (1): @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3492)：ufNext=1096, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
