# RESULT R3601

- 时间：2026-12-28 07:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 112.163 -> 112.157 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 16, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 312 -> 362 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=36 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=5 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=414, bytes=3001641)

## 新收录 (2 张)

- krakkoonink｜Krakko｜@KrakkoOnInk｜台子/Meme｜focus:false｜links.x=https://x.com/KrakkoOnInk｜极早期官号（30 粉、2 推、2026-12 建号）刚宣布 Ink 链免费代币扫描器与 $KRAKKO，官号自发布预告，仍可参与。
- xlaunchsol｜XLaunch｜@XLaunchSOL｜台子/Meme｜focus:false｜links.x=https://x.com/XLaunchSOL｜官号创号仅5天、粉丝56且活跃，属一键在pump.fun和X Layer双平台发币的极早期发射台，仍可参与，收录「台子/Meme」。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台（63 粉），官号自公布测试网全开、可创建发行代币，由 @DogeOS 支持，仍可参与。）
- reject (26): @TimpersHD（知名像素艺术家、Chimpers 联合创始人个人号（2015 年老号，58k 粉），并非新项目发行，仅发布作品，不属于极早期。）, @kobrakao（个人闲聊账号（2009 年老号，37k 粉），推文是电影、段子和 CryptoPunks 八卦，非项目官方号。）, @ethlabs_org（Ethlabs 是以太坊非营利研究机构，属基础设施；周报和预测帖没有代币或发行信号，因此不收录。）, @deepfilip（个人呼吸、音乐类账号（SoundCloud 链接，2k 粉），没有项目、产品，也没有 mint 信息。）, @DawnglassOnline（浏览器战术 RPG 游戏，$DAWN 代币已于 12-28 正式上线，DEX 已支付；游戏品类且已发币上线，均不收录。）, @satflow（2023 年成立的比特币 Ordinals 交易/借贷平台（26k 粉），产品与代币激励已上线，属老项目，不收录。）, @extendedapp（Extended 是 2024 年成立的 perp DEX（34k 粉），$XTEN 空投与回购销毁计划已运行，属成熟项目，不收录。）, @ord_net（Ordinals 收藏交易平台 ◉RD（4.4k 粉、1742 推），市场与拍卖功能已上线，属成熟项目，非极早期。）, @LibertySwapFi（PulseChain 跨链 DEX+发射台，已运行两年、$PCOCK 已上线并披露近一年回购销毁数据，非极早期且无新参与点。）, @Ordinal_io（2023 年成立的 Ordinals 交易平台，早已上线且自 8 月起近乎停更，不属于极早期可参与项目。）, @MeteoraEco（Solana 头部发射基础设施 Meteora 的官方生态号，规模化运营已久，非极早期项目。）, @trygamma（2021 年创立的 Gamma.io（Trust Machines 旗下比特币 Ordinals 平台），已上线且近半年无新动作。）, @612ceros（交易所联盟 KOL 与行情新闻搬运账号，不是项目官号，没有一级参与机会。）, @Keji_Giwa（个人账号，内容为其在拉各斯的 Giwa Gardens 水上乐园及法律纠纷，与加密发行无关。）, @lifofifo（个人账号，仅为已上线的 Ordinals 市场 ◉RD 站台推广，属成熟项目生态非新盘。）, @CreatorBitcoin（2023 年个人账号，仅为需私信申请才能访问的 Ordinal 应用引流量，非极早期新发行。）, @D2_Finance（on-chain 运行三年的多策略衍生品基金，Epoch 结算属常规运营，非新盘或可参与首发。）, @BitcoinStrat（付费研报/媒体型个人账号，推文为 Bittensor 等币种分析导流订阅，非项目官号。）, @ShadooowOnX（加密访谈切片搬运号，仅转载@counterpartytv内容，非项目官号，无打新或发射动作。）, @Daddyzee02（个人网红/KOL号，推文为生活反应与八卦内容，与打新无关。）, @EMPEROR158519（个人社区成员/粉丝号，仅发关于TapeOut的想法帖，非官方项目账号，无开盘或预售。）, @maksimmoon（个人builder号，DOGE MOON游戏已在DogeOS测试网上线，相对当前属已上线游戏，且非官方项目号，不收。）, @adil_xbt（加密访谈切片搬运号，仅转发CZ采访片段，非项目官号，无打新动作。）, @xing8047（个人中文KOL号，推文为闲聊，无项目官号或任何打新动作。）, @0x_in4nn（TapeOut社区大使个人号，所推TapeGame已由UStar上线，非官方发射官号，无新开盘。）, @SkewTrade（交易平台已上线运营并推推荐双倍积分，属已发币上线的老项目，非极早期打新，无mint或预售。）
- 404/失效 (1): @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3602)：ufNext=362, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
