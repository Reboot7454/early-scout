# RESULT R3065

- 时间：2026-12-16 23:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 148.011 -> 147.845 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1565 -> 1615 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2881823)

## 新收录 (3 张)

- meecoin-io｜Mee ($MEE)｜@MeeCoin_io｜打新｜focus:false｜links.x=https://x.com/MeeCoin_io｜极新官号（12-02 创建），发行 BSC 迷因币 MEE；首轮空投名单已公布，开盘前还有最后一轮空投机会，MeeNFT、MeeSwap 待发，仍可参与
- ouragency｜Agency｜@ouragency｜打新｜focus:false｜links.x=https://x.com/ouragency｜极早期官号（6 条推文，bio 明写 agency is coming soon，推文称 setting the scene），官方已自行预告，尚无开盘，按新门槛收录
- squadsfun｜squads.fun｜@squadsfun｜台子/Meme｜focus:false｜links.x=https://x.com/squadsfun｜极早期 Solana 项目官号，并有独立官网 squads.fun，定位为‘和朋友一起赚钱’的社交发币或玩法，尚未开盘

## 观察 / 拒绝

- watch (5): @smolemaru（账号本人是成熟 NFT 艺术家和 $TACHI 代理运营者，仅含糊表示要在 @inkonchain 上做新东西，没有具体项目预告）, @grayai（极早期 AI 推理自由市场（gray.ai）官号已发视频并宣布 live，但属于 AI 基础设施，且已上线，未见代币或打新动作，列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期代币发射台，官号发布预告视频并开放社区，仍可参与）, @fox_goblin（官号名显示 Second Session Mint Live，说明仍可参与，但项目自 2025 年已运行、非极早期，且官号未发布带时间的新 mint 公告。）, @RainBridge_X（该项目是仍在测试网运行阶段的早期 BTC-RGB 跨链桥，有官网定位和多条媒体预告，但没有公布任何公开参与方式或打新入口，因此先列观察。）
- reject (26): @jensenalterego（它只是发布 AI 叙事的个人/人格账号，无官网、无产品预告，也无参与入口，因此不是项目官号）, @aakj_g（NFT 打新 KOL 个人号，只发他人 mint 清单、抽奖与持仓感想，不是项目官号）, @TheEzperiment（这是拉各斯线下音乐派对和 DJ 活动账号，与加密、mint 无关）, @SpoiledBySpoily（交易吐槽和行情观点类 KOL 个人号（谈 $ANT、Robinhood 链、memecoin），不是项目官号）, @CarinaLHong（这是 Axiom Math 创始人的个人号，仅 3 条图片链接式推文，属于 AI 数学研究，并非加密打新）, @selay_wallet（Canton 生态钱包已上线运营，属基础设施非打新项目）, @SpiderPool_com（老牌矿池（2014年创建），已与上市公司合并，非极早期）, @Cuverseofficial（比特币矿机托管销售服务，属挖矿基础设施，非打新）, @crypto_ninjas（加密新闻媒体号，纯新闻解读，非项目官号）, @MetaDAOProject（Solana 老牌募资平台，已上线多轮 ICO，非极早期）, @UnityLabs_Tech（区块链开发/SaaS 公司，老账号，非打新项目）, @MynerBtcMining（代币已在 Solana/Raydium 上线，属已发币项目）, @OctoPeepsNFTs（2022年老 NFT 项目，已发币并运营工具产品，非极早期）, @NftNoss（2022年老 NFT 账号，近期无预告，非极早期）, @bannister01（这是影视概念设计师的个人作品账号，简介还明确排斥 NFT 与加密内容，并非项目官方账号。）, @ZombabieZ_nft（这是 2022 年成立的 NFT 老项目，mint 长期在线，近期只推周边商品和免费小游戏，并非极早期、仍可参与的新发行。）, @Companeons（该项目始于 2024 年，已进入 Phase 2 预售，最新推文停在 9 月底，已不算极早期。）, @repponet（该项目已发行 REPPO 代币，inference 产品已上线并有真实收入与回购，不属于极早期打新。）, @solskypilots（这是 2024 年成立的老 NFT 系列，目前仍能看到旧的 mint 页面，近期推文多是早安、晚安互动，并非极早期。）, @OnchainBridges（这是 2022 年的互操作老项目，近期只做 X Space 和行业文章，没有 mint 或预售等可参与入口。）, @UniFy_io（这是 2023 年成立的电商建站与 launchpad 老项目，近期几乎全是转推，最新原创停在 8 月抽奖。）, @perptools（这是 DEXTools 官方永续合约 DEX，已经上线运营并开展 Season 2 积分活动，属于基础设施而非极早期打新。）, @GoatzNFT_（项目已满四周年，属于老 NFT 项目；近期只有周年抽奖和 VeChain 迁移。）, @ShiniRealms（这是 2023 年成立的 NFT 老项目，近期内容全为联动抽奖和互推，没有新的发行窗口。）, @TheChillBugs（NFT 已上线，已进行过多轮持有人奖励分发；最新帖子仅为帮 Dust Bunnies 抽奖拉粉，不是自身极早期新 mint。）, @The_Life_Bomb（Bot 的 Solana Move2Earn 游戏已上线运营，属于游戏，不是发新或打新项目。）
- 404/失效 (1): @javapowercoffee
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3066)：ufNext=1615, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
