# RESULT R3613

- 时间：2026-12-28 13:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.919 -> 111.917 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 912 -> 962 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3018400)

## 新收录 (2 张)

- thesiworld｜SIWORLD｜@thesiworld｜挖矿｜focus:false｜links.x=https://x.com/thesiworld｜2026 年 10 月新建的极早期抗量子隐私链，主网 $SIP、矿机、SIVault 刚上线，仍在早期可参与挖矿。
- solborn-xyz｜SolBorn｜@SolBorn_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/SolBorn_xyz｜Solana 极早期 memecoin 发射台，beta 期间免费发币且仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 由 DogeOS 背书的模块化代币发射台，官方号极早期（63 粉、89 推、2026-11 建号），Chikyū 测试网已经全面开放，可自主创建并交易代币，仍可参与。）
- reject (31): @nicolechirps（AI 技术叙事从业者的个人号，与加密打新无关，没有代币或发射计划。）, @rootbitlang（这是 Solana 上开源的编程语言等基础设施，社区代币已经存在并申请交易所收录，不属于打新。）, @GORECATS（这是 2021 年的老游戏 IP，Roblox 游戏已经上线且 $GCATS 已经发币，不属于极早期项目。）, @AndreaCoravos（这是风险投资和天使投资人的个人账号，不是项目官方账号。）, @inkonchain_cn（这是 Ink（Kraken L2）的官方中文翻译账号，Ink 链早已上线，因此不属于打新。）, @vellbright（这是 Solana 上的弹射 RPG 游戏，已经正式开服且免费可玩，属于游戏类，因此不收录。）, @aerholdgame（这是 Solana 或浏览器上的 3D 岛屿建造游戏，并带有 USDT 竞猜池，属于游戏类，因此不收录。）, @colonythegame（这是 Solana 上的闲置资源交易策略游戏，已进入 Season 4，不属于极早期打新。）, @1206Devisjim（这是个人生活和足球相关的账号，与加密打新无关。）, @orc_id_hq（这是基于 WebGPU 的 MMORPG 游戏基础设施，虽然官号很新，但属于游戏类，因此不收录。）, @satflow（Bitcoin Ordinals 老牌借贷与交易市场，主产品已上线运营，不属于极早期可参与的打新或发射台机会。）, @perceptroncloud（AI 推理云服务已正式商业化运营（付费积分、免费模型额度），属于已上线的基础设施，非早期打新。）, @interlinklabsas（InterLink 印度社区运营号，$ITL/$oITLG 早已分发并流通，推文主要是行情与路线图转述，没有新的可参与早期机会。）, @extendedapp（永续合约 DEX 已上线，XTEN 空投与回购销毁进行中；自称 LayerZero 相关但未核验，因此属于已发币的老项目。）, @ord_net（◉RD 是已经上线运营的 Ordinals 收藏聚合与交易中枢（荷兰拍卖、画廊等），上线数月且交易量较大，不是新发打新。）, @Ordinal_io（2023 年成立的 Ordinals 市场与收藏平台，最新动态停留在 8 月，属于老项目且已不活跃，没有早期打新机会。）, @trygamma（Gamma.io 是成熟运营的 Bitcoin 创作者发射台和市场（由 Trust Machines 出品），有 4.4 万粉丝，属于老项目，没有早期窗口。）, @612ceros（币安和 OKX 的返佣 KOL 账号，内容全是 BTC/ETH 行情新闻搬运与价格评论，没有项目主体，按规则不收录媒体或 KOL 号。）, @spongemochi（TapeOut 生态的个人建设者账号（tapeTape SDK 作者），发布的是个人观点和开源贡献，按规则不收录个人号。）, @lifofifo（ord.net 创始人个人号，ord.net 为已成熟上线的 Ordinals 市场，非极早期待发新项目。）, @FelixWu88888（TapeOut 社区线下活动主理人个人号，非项目官号，无打新或挖矿机会。）, @bitcoin2themars（TapeOut KOL 个人号，仅发理念与社区内容，非极早期新项目官号。）, @JackieWu（近乎空号，仅几条西班牙语随机视频链接，无任何项目内容。）, @CreatorBitcoin（ordinal.io 老项目（2023 年起）个人号，应用为 DM 邀约制，非极早期打新。）, @Jehan_X_07（TapeOut/TapeLiquid 社区 KOL 个人号，宣传内容，非项目官号也无新打新。）, @D2_Finance（2023 年已上线的链上衍生品基金，epoch 金库产品，非打新或极早期项目。）, @_itzsammy（个人号，仅发政治社会时评，与打新/挖矿无关。）, @YikunChen1983（TapeOut 社区个人 KOL/建设者号，只写早报与 AI 工具教程，非项目官号，也无任何新发行或参与窗口。）, @maksimmoon（个人号 + 已上线的 DogeOS 小游戏 DOGE MOON，属游戏且已 live，非极早期可参与打新标的。）, @ana_mile2016（日本航空里程/机票优惠资讯号，与加密完全无关，属撞名/误入候选。）, @ShadooowOnX（加密访谈切片/内容剪辑 KOL 号，附 pump.fun 邀请链接，非极早期项目官号。）
- 404/失效 (3): @https, @paperstrateg, @XLayerOffici
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3614)：ufNext=962, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
