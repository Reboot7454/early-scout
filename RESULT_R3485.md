# RESULT R3485

- 时间：2026-12-25 21:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.562 -> 114.557 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 746 -> 796 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2987522)

## 新收录 (11 张)

- inferonai｜Inferon｜@inferonai｜打新｜focus:false｜links.x=https://x.com/inferonai｜官号明确公告 $INFR 将于 12 月 26 日在 @techfun 发射，并向硬件贡献者开放 20 席，属于极早期且仍可参与。
- inkchann｜InkChan｜@InkChann｜台子/Meme｜focus:false｜links.x=https://x.com/InkChann｜该项目是在 Ink 上 Hookit 刚刚发射的 lore 型艺术 Memecoin，官方 CA 已公布且仍可参与，属于极早期项目。
- jelly-stamps｜Jelly Stamps｜@jelly_stamps｜台子/Meme｜focus:false｜links.x=https://x.com/jelly_stamps｜该项目是在 Solana 上 JellyTerminal 发射的极早期明信片叙事 Meme，$STAMP 官方合约和回购机制已公开，仍可参与。
- elymineplay｜ELY Mine｜@ELYMinePlay｜挖矿｜focus:false｜links.x=https://x.com/ELYMinePlay｜12-12 新建官号仅 1 条推文，官号首发 $ELY，在 Base 上的 @quadracomputer 打新、人类与 AI agent 同场挖矿，CA 已公布，仍可参与，属极早期挖矿盘。
- bytecomputerink｜BYTE Computer｜@bytecomputerink｜台子/Meme｜focus:false｜links.x=https://x.com/bytecomputerink｜12-25 新建官号（tw=8、fwing=14），官号连发多条并在 @hookitfun 首发 $BYTE 与 CA，官网可查，属 Ink 极早期台子/Meme，按规则收录。
- inkstonersv｜Inkstone Reserve｜@InkstoneRSV｜打新｜focus:false｜links.x=https://x.com/InkstoneRSV｜Ink上极早期NFT项目，官号明确GTD申请开放，仍可参与。
- lamb-fun｜lambfun｜@lamb_fun｜台子/Meme｜focus:false｜links.x=https://x.com/lamb_fun｜BNB/X Layer上极早期后量子发射台，官号宣布内部税代币coming soon且平台已上线可参与。
- inktrapad｜Inktra｜@inktrapad｜台子/Meme｜focus:false｜links.x=https://x.com/inktrapad｜Ink上极早期多池发射台，官号宣布已上线且自动费用分发more soon，仍可参与。
- marigraphdev｜MariGraph｜@MariGraphdev｜台子/Meme｜focus:false｜links.x=https://x.com/MariGraphdev｜Ink上极早期预测agent项目，官号宣布$GRAPH已上线且可参与签名预测，属极早期可参与。
- shrinkfinance｜Shrink Finance｜@ShrinkFinance｜台子/Meme｜focus:false｜links.x=https://x.com/ShrinkFinance｜Ink上极早期隐私DeFi，官号宣布$SHRINK已上线且桥/永续即将上线，仍可参与。
- zumipadotlol｜Zumipad｜@zumipadotlol｜台子/Meme｜focus:false｜links.x=https://x.com/zumipadotlol｜官方推特极早期（81粉、11推、fwing 4），Ink 链首个把 NFT 与 Meme 绑定的 launchpad AMM，产品已上线仍可参与，符合新收录两条要求。

## 观察 / 拒绝

- watch (6): @BuildNesoma（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 12-20 新建官号（tw=5、fwing=1）有独立官网，官号自己发预告将落地 @inkonchain 的 agent 协作工作图，按新门槛不因无 mint 钟点排除，予收录。）, @Zibitechfun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 12-24 新建官号（tw=5、fwing=2），官号自行发布“ZIBITECH is live”，并给出 Solana 链上地址；项目仍属极早期、仍可参与，按新门槛收录。）, @elyxdotsocial（官号 0 条推文、粉丝 5、仅靠简介自称 Ink 上首个 socialfi，官号自身未发布任何预告；按规则只列 watch 不建卡。）, @IndexlyFund（官号0推文，仅bio自称Ink上结构化产品层，无任何官号预告或可参与信息。）, @redactpad（官号0推文，仅bio称隐私发射台，无官号预告，暂列观察。）, @pressinknft（官号0推文，仅bio称Ink上链上压印游戏，无官号预告，暂列观察。）
- reject (17): @0xiodotxyz（该项目是 Octra 生态的成熟钱包基础设施，插件与 App 均已上线运行，不属于打新或发射台机会。）, @SolguruNFT（这是 NFT 分析博主/社区经理的个人 KOL 号，没有项目方官号属性，也没有任何可参与的打新信息。）, @GiggleLearning（该账号于 12-25 新建，0 条推文、无简介、无官网，没有任何可核验的项目或官号预告信息。）, @rira20233（该账号是 Soneium 大使/创作者类型的个人号，发布内容全为接商单、交易平台推广与日常生活，并非项目官号。）, @YumiC001（该账号粉丝很少，关注了 3326 人，发布内容为个人生活照片，并非项目官号，也没有任何打新或项目信号。）, @jonasciplickas（该账号是 Scale VP 投资人的个人号，发布内容围绕影视与投资见闻，并非项目官号，也没有任何打新机会。）, @jcspinell（该账号是 CollabFund GP 的个人推特，内容都是投资感悟式的评论，并非项目官号，也没有代币发行信息。）, @deadpouule（这是 @hookitfun 建设者的个人号，并非新项目官号；Hookit 平台早已上线运行，不具备收录条件。）, @MynerBtcMine（$MBTC 已在 Solana/Raydium 流通，官网自述“流动性故意做低”，并承诺 2027 年上所；这是已发币上线的推广号，不属极早期可参与的打新。）, @AnubisLayer1（Anubis Chain 主网已于 4 月上线，已交成 2.8 亿笔交易、200 万账户并接入 LayerZero/Stargate，不是极早期项目。）, @donordotcharity（项目已在 flap.sh 上线 12 小时并发行 $DONOR、进行回购和已对接 gmgn 标记，属已发币上线项目，无新的开盘窗口。）, @clanker_world（Clanker 是老牌发币平台，有 3.7 万粉丝、5.7 万条推文，自 2024-11 起就在 Base 运行且已到 v5，不属极早期。）, @Hannah_juzi（个人KOL/行情解读号，非项目官号，按规则不收。）, @franggun12（个人号，内容为测试网打卡与转推，非项目官号。）, @world_of_stark（链上交易卡牌游戏（Starknet 测试网免费开玩），按规则游戏类不收录。）, @dailydotxyz（2023 年起的线上艺术空间/作品展示与销售平台，非极早期打新项目，老项目不收。）, @J72MeDia（足球视频剪辑/集锦媒体号，与加密打新无关。）
- 404/失效 (1): @keyperlaunch
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3486)：ufNext=796, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
