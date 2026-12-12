# RESULT R2850

- 时间：2026-12-12 11:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 6.401 -> 6.241 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 166 -> 216 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=3043357)

## 新收录 (1 张)

- dogecoinpunks｜Dogecoin Punks｜@dogecoinpunks｜打新｜focus:false｜links.x=https://x.com/dogecoinpunks｜Doginals官方号宣布首个Doginal Crypto Punks合辑即将mint，配预告视频，仍属可参与早期阶段

## 观察 / 拒绝

- watch (1): @ZeroKnownHQ（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号处于极早期，官网已上线，且官号自己预告 $ZKN v2 将经自建工厂首发；虽然还没有公布 mint 具体时间，仍符合收录条件。）
- reject (32): @lunar_vc（欧洲DeepTech风投基金官号，只发投资组合祝贺，没有项目首发或可参与机会）, @openface_ai（开源AI模型镜像归档项目，官号明言无公司无代币无产品发售，属基础设施非打新）, @kaleb0147（个人KOL号，仅发一条Perle Labs项目介绍贴，非项目官方账号）, @Hector001X（个人 NFT 玩家号，仅晒自己申请Tosheez白名单，非项目官方）, @X0nderi（个人开发者分析号，粉丝极少，内容为项目研报与心得，非任何项目官方）, @BarmanPalak（个人号，转发Surplus等AI产品数据与段子，无项目官方身份）, @0xcastle_chain（Solana安全审计师个人号，内容为审计心得与行业评论，非项目发行）, @stagedhappen（Dot已有线上产品与$DOT质押收益，属已上线运营项目，非极早期可打新）, @bladethechamp（纯转推的互动型个人号，无任何原创与项目官方属性）, @BreathOfEstova（这是 Monad 上的像素 MMORPG，公测进行中、免费可玩，属于游戏类；没有新的代币或打新窗口，按规则不收。）, @crypto_ninjas（该账号是加密新闻与研究媒体，内容为新闻稿件和解读，并非项目官方打新号。）, @playcambria（Cambria 是浏览器 MMO，游戏和 $RSGP 代币已在 Base 上线，项目已过极早期，不收录。）, @MiningRabid（该账号是个人矿工 YouTuber 和博主，发布挖矿教程与行情，并非项目官方号。）, @Cryptobegin_ner（该账号是印度加密教育博客，内容为科普文章，并非项目官方号。）, @noahsafu（该账号是自称投资机构的 TapeOut 生态观察者，发布分析长文，没有官方项目或可参与的打新动作。）, @Dogepay_DRC20（ÐogePay 的 DRC-20 代币 $DPAY 上线多年，市场产品已运营；新 drop 由第三方发起，不是极早期打新。）, @GOJIPOWER（Solana meme 币 GOJIPOWER 已上线，账号当前主要发布宏观与行情长文，不符合极早期项目门槛。）, @brtfit（BRT.Fit 是运动挖矿 App，产品已上线并接入 Oura Ring，有 Space、抽奖等活动，但没有新的代币或打新窗口。）, @rwaperp（RWAPerp 是 RWA 永续合约平台，已经上线运营，并公告 12 月 11 日至 20 日进入只减仓模式、停止存款，因此不属于可参与的极早期打新。）, @LayerZero_Labs（LayerZero Labs 公司官方号，$ZRO 早已发币并上线流通，不属于极早期可参与项目。）, @caleb_banister（LayerZero 联合创始人个人账号，发的是日常闲聊内容，按个人号规则不收录。）, @arilitan（前 LayerZero COO 个人账号，内容为生活与旧事感慨，与打新无关。）, @amiasmg（QED 投资人个人号，讨论金融科技与 AI，属于个人 KOL 内容，不收录。）, @QEDInvestors（QED 风投机构官方号，发布行业报告与播客，并非可参与的打新项目。）, @Bakxys（LayerZero CBO 个人号，项目 ATLAS 已上线，属于已发布成品，不是极早期。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子签名与监管，属个人技术评论。）, @LoopScale（Solana 借贷协议已在运营，有历史攻击与暂停事件，属成熟 DeFi 而非早期打新。）, @HalseyHuth（PayBox 创始人个人号，内容是 AI Agent 工具点评，按个人号规则不收录。）, @PayBox（面向 AI Agent 的钱包产品已上线 iOS/Android/Web，属成熟基础设施，不是极早期项目。）, @flarememecoins（这是 Flare 生态的第三方数据与追踪类账号，只发布 FXRP 和 Uphold 链上解读，没有自家代币或开盘计划。）, @omniriskio（账号只发交易情绪和鲸鱼行为类短文，没有产品发布、也没有代币或 mint 预告，不属于极早期打新。）, @USDDecentralize（USDD 是已上线多链的老稳定币项目，TVL 超十亿，只做现有产品收益活动，不属于极早期项目。）
- 404/失效 (4): @Kaleb, @kingprodi, @1, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2851)：ufNext=216, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
