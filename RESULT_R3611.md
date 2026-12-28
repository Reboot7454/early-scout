# RESULT R3611

- 时间：2026-12-28 12:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.947 -> 111.946 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 812 -> 862 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3013509)

## 新收录 (1 张)

- satoshi-sloth｜Blockhead Frogs｜@Satoshi_Sloth｜打新｜focus:false｜links.x=https://x.com/Satoshi_Sloth｜官号自己的推文持续发布 Blockhead Frogs 免费 mint（一个比特币区块对应一只青蛙，总量 2027），已铸约 39% 仍在进行，符合「官方推特、极早期、可参与」两条件。

## 观察 / 拒绝

- watch (4): @accruelive（Solana 收益层，$ACCRUE 今日已 live 并公开 CA、vault 不可变，属已发币上线，暂不建卡只继续观察。）, @Pelagicfyi（Elysium 链上免费的代币安全检查工具，极早期（官方 Twitter 2 条推文）但无打新/mint，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的极早期发射台，测试网已全面开放可发币并用 $DOGE 交易，官方 Twitter 活跃、仍可参与。）, @BidNFT（TapeOut NFT 工具原创作者个人号，宣布回归自建工具并发日报，属个人工具号而非项目/发射，列观察。）
- reject (29): @thesangwookwon（AI 约会应用，非加密打新项目，无代币或 mint 线索）, @panik_eth（个人号，内容为个人项目与段子，非项目官号打新）, @vellbright（游戏项目，按规则游戏类不收）, @aerholdgame（游戏项目，按规则游戏类不收）, @colonythegame（游戏项目，按规则游戏类不收）, @1206Devisjim（个人生活号，与加密打新无关）, @orc_id_hq（WebGPU MMORPG 游戏/基础设施，游戏类不收）, @RushMineStonk（虚拟世界挖矿游戏，游戏类不收且已发币）, @jbear_crypto12（KOL 个人号，内容为 meme 币评论，非项目官号）, @liitosai（无原创内容，仅转推，无项目信息）, @satflow（2023 年起运营的 Ordinals 交易与借贷市场，产品已成熟上线，非极早期。）, @perceptroncloud（2023 年起运营的 AI 推理云服务与积分/代币活动，属基础设施且非极早期打新。）, @extendedapp（2024 年起运营的 Perp DEX，$XTEN 已发币并有回购销毁与空投，非极早期。）, @ord_net（2026 年 3 月起运营的 Ordinals 市场（荷兰拍、链上藏品库已上线），非极早期打新。）, @Ordinal_io（2023 年创建的 Ordinals 市场，最新推文停在 8 月，老项目且无新动作。）, @trygamma（2021 年起的 Gamma.io（BTC/Stacks NFT 平台），已成熟老项目，最新推文 9 月。）, @612ceros（交易所联盟KOL行情资讯号，非项目官号，无任何一级打新预告。）, @Hyperliq（无官网、无简介、0条推文，疑为撞名/仿冒Hyperliquid的空号，无任何项目信号。）, @lifofifo（ord.net（◉RD）团队成员个人号，项目已成熟运营并上线交易所功能，非极早期可参与项目。）, @CreatorBitcoin（个人Ordinals收藏/工具号，以DM发访问权限，无早期项目发行或可公开参与入口。）, @Qgg1688（独立开发者个人号，内容为AI工具与TapeOut开发随笔，非项目官号也无任何发行/白名单预告。）, @yungkaaii（Web3内容创作者个人号，做小工具和推广，非项目官号且无任何发行或可参与入口。）, @_itzsammy（时政吐槽个人号，内容与加密一级打新完全无关。）, @EMPEROR158519（TapeOut社区成员个人提议号，内容为自拟创意提案，非项目官号也无实际发行。）, @maksimmoon（个人开发者号，其DOGE MOON游戏已上线DogeOS测试网，属已上线游戏且为个人号，不收。）, @xing8047（个人情绪化观点号，内容为TapeOut/BEM争论吐槽，无任何项目发行或可参与信息。）, @JITUI_Bnb（BNB Chain 上的个人 KOL 交易号，只发推点评他人 meme 币（量子狗、$donor 等），不是项目官方推特，无法参与铸造。）, @0x_in4nn（TapeOut/$BEM 社区成员个人号，以转推为主（21 条中 18 条转推），只是宣传生态，不是独立项目官方推特。）, @VaticanReportIt（梵蒂冈新闻意大利语媒体号，与加密打新完全无关，仅因关键词误入候选。）
- 404/失效 (2): @Lift, @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3612)：ufNext=862, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
