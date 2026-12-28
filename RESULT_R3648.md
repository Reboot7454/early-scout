# RESULT R3648

- 时间：2026-12-29 06:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.727 -> 110.725 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2662 -> 2712 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3052389)

## 新收录 (4 张)

- xkey-labs｜xkeylabs｜@xkey_labs｜台子/Meme｜focus:false｜links.x=https://x.com/xkey_labs｜这是 X Layer 上极早期社区发射台官方号，无 bond、无 launch fee、LP 永久锁定，且仍可使用，属发射台收录。
- testhashrun｜TestHash｜@testhashrun｜挖矿｜focus:false｜links.x=https://x.com/testhashrun｜这是 Solana 测试网 PoW 浏览器挖矿项目的官方号，仍可参与挖矿，且项目极早期、粉丝与关注数都很低，因此归入挖矿类收录。
- woodadsink｜Woodads｜@woodadsink｜打新｜focus:false｜links.x=https://x.com/woodadsink｜这是 Ink 上 1,111 枚全链上 NFT 逐枚拍卖的官方号，Lot #1 正开放竞价，项目极早期且仍可参与，因此归入打新类。
- layer0xyz｜Layer0｜@Layer0xyz｜台子/Meme｜focus:false｜links.x=https://x.com/Layer0xyz｜X Layer 上的极早期发射台官方账号，已发布介绍推文并给出合约地址；虽然是新号，但项目仍可参与，因此可以收录。

## 观察 / 拒绝

- watch (4): @FuelTheFireRH（账号是零推文的新号，简介只提到 Free Mint，还没有任何官方预告或参与链接；先列入观察，等首条官方公告后再复核。）, @HumanBehindArt（有独立官网的极早期艺术类账号，但账号零推文，没有官方公告和 mint 入口；先观察，等首条公告后再复核。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态里的极早期发射台官方账号，测试网已经全面开放，现在可以创建代币参与，因此收录进发射台类别。）, @inkbitsv4（Ink 链上 onchain collectibles 官号刚建（12-27）、关注20、没有推文和官网，虽然超早期但还没有任何公告或可参与入口，所以先列入观察。）
- reject (26): @boosterobotics（这是一个实体人形机器人教育公司，并非加密打新项目，其校园大使活动也不属于代币或发射台。）, @SkrimpOnInk（这只是一个已发币的 meme 代币，CA 已公布并提示 trade now，属于已上线币，并非早期可参与的项目。）, @itMolka（这是个人研究者/KOL 号，只是转发和评论其他项目，并非项目官方账号。）, @Slime_Genesis（这是 Solana 上的放置 RPG 游戏，游戏与代币均已正式上线，因此属于游戏类，不收录。）, @playbreakwater（这是浏览器多人生存 FPS 游戏，项目已上线并公布 CA，因此属于游戏类，不收录。）, @CarrotOverload（这是浏览器胡萝卜种植游戏，玩法赚取代币，且发布时间已出，属游戏类不收录。）, @lilbro（这是个人 KOL 号，只做 meme 评论并带推荐链接，并非任何项目的官方账号。）, @EKG369PLS（已经上线并稳定运营的 PulseChain 行情、安全检查工具站，不是新发射台，也没有新打新机会。）, @Oringold_（个人 KOL 账号，只讲 CAS20 标准科普与梗图叙事，不属于项目官方号。）, @amiasmg（QED Investors 合伙人的个人账号，内容都是金融科技投资观点，没有加密打新机会。）, @QEDInvestors（这是老牌 fintech 风投机构官号，内容都是行业报告和 IPO 评论，不属于加密打新项目。）, @Sonevibe（DEX 已经上线，原生代币也已发行并流通；这属于已经发币上线的项目，因此不收录。）, @Bakxys（这是 LayerZero Labs 高管的个人账号，只转发和评论既有内容，既不是项目官号，也没有打新机会。）, @LayerZero_Labs（LayerZero 官方机构号，ZRO 已发币并上线，属于成熟项目，不是极早期打新。）, @blakecduncan（这是个人号（Alchemy 工程师，曾任 ZeroDev 和以太坊基金会），不是项目官方推特。）, @LoopScale（Solana 上已成熟的订单簿借贷协议，金库和抵押市场都已持续运营，不属于极早期打新。）, @HalseyHuth（这是个人号（Moonpay/PayBox 的构建者，前投资人），不是项目官方推特。）, @PayBox（这是 Moonpay 体系下已经成熟的 AI Agent 钱包产品，拥有完整客户端和多端支持，没有代币首发或早期打新线索。）, @kleffew94（这是个人号（x402 合著者，曾在 Coinbase 和 Replit 工作），不是项目官方推特。）, @HODLonAnubis（$HODL 是 Anubis 链上的 meme 代币，已经发币上线并上了 CoinGecko，属于成熟 meme 项目，不是极早期。）, @AstraCoreGlobal（这是 Anubis 生态中已经上线的钱包产品（关注 5900，拥有完整钱包和 DEX 入口），不是极早期打新项目；它提到的是别家项目的白名单销售。）, @Anubis_Labs（这是 Anubis 链的核心生态孵化器和资本机构，已经成熟运营，不是极早期打新项目。）, @caleb_banister（LayerZero 联合创始人 Caleb Banister 的个人生活号，并无新项目、新币或 mint 预告；LayerZero 已是成熟项目，所以不属于极早期打新。）, @Rocket_Swap_（RocketSwap 是已上线并持续运营的 DEX，推文全为产品功能与社区互动，没有新代币、mint 或预售钟点，不属于极早期打新。）, @arilitan（Ari Litan 是前 LayerZero COO 的个人账号，内容为生活与寒暄，无任何项目、token 或 mint 预告。）, @omniriskio（OmniRisk 是 AI 链上风险情报/数据分析工具，属基础设施类内容号，无代币发行、mint 或预售预告。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3649)：ufNext=2712, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
