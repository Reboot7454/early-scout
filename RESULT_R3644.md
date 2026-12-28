# RESULT R3644

- 时间：2026-12-29 04:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.851 -> 110.846 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2462 -> 2512 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=63 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=443, bytes=3044869)

## 新收录 (2 张)

- inkogniita｜INKOGNIITA｜@INKOGNIITA｜打新｜focus:false｜links.x=https://x.com/INKOGNIITA｜官号 2026-12-28 新建，仅 3 条推文、10 粉丝，被 Discord #alpha-1 捕获；Ink 链 5,000 枚星星 NFT，部分免费 mint 已上线并公布 CA，属极早期且仍可参与。
- crownbitnft｜Crownbit｜@crownbitnft｜打新｜focus:false｜links.x=https://x.com/crownbitnft｜极早期 Ink 链手绘像素 RPG NFT，官号名直接标注 Free Mint，仍可参与

## 观察 / 拒绝

- watch (5): @mimcoinbtc（Magic Internet Money 已有 $MIM 代币和 Ordinals 并上线多年，属老项目；官号只预告将在 Ink 扩展并放出 teaser，没有新的铸造或参与入口，先列观察。）, @Wrinkle_fun（Ink 链上 888 NFT+代币链游，官号已宣布 mint 与代币上线，属游戏且已发币，先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的模块化代币发射台官号，极早期且测试网已开放，仍可直接参与创建与交易。）, @HumanBehindArt（极早期艺术项目有官网，但官号 0 推文无 mint/参与信息，先观察）, @inkbitsv4（Ink 链极早期 collectibles v4，但官号无推文、无 mint 预告，先观察）
- reject (27): @const_reborn（这是 Bittensor 生态的个人传教士号，不是项目官方账号；推文讨论自研 auto-research loops，但没有官方打新入口，也非极早期项目号。）, @GloomFriend（这是非加密的世界模拟器原型，属于浏览器游戏和艺术项目，没有代币、mint 或打新入口；游戏类账号不收录。）, @KKirikov（这是 AI 数据分析创业公司 datrics.ai 创始人的个人号，属于 AI/基础设施领域，非加密打新项目。）, @DankoWeb3（这是加密 KOL 和交易员个人号，发布返佣码和农场教程，不属于项目官方账号，也不属于早期打新。）, @Aki_DesRois（这是 AI 动漫二创视频创作者，在 YouTube 连载动画，属于内容创作而非加密项目，没有打新要素。）, @Big_Wealthz（这是个人 KOL 和推广号，推文是免费试用清单与推广链接，非项目官方账号。）, @Odogwu（这是加密 KOL 和个人内容号，推文为推广 NOAH 研究工具，非项目官方账号。）, @gothicsavior（这是游戏项目 @play_arda 创始人的个人号，没有官方铸造或参与的预告，游戏类不收录。）, @CanaryFunds（加密ETF发行商（XRPC/LTCC/SOLC/INJC等已上市），机构资管非极早期打新项目。）, @Oringold_（中文 meme/CAS20 KOL 个人号，仅叙事搬运与喊单，非项目官号。）, @amiasmg（QED 合伙人个人号，内容为 VC 观点与 fintech 讨论，无项目发射信息。）, @ethnimbus（2019 年起的以太坊客户端团队，基础设施老项目，仅发版本更新。）, @ApexRisingio（多链DEX+永续平台已上线且$APEX已发币，属已发币项目。）, @QEDInvestors（老牌 fintech VC 机构号，仅行业报告与演讲预告，无打新机会。）, @hashdex（加密指数ETF资管机构，产品运营多年，非极早期打新项目。）, @WireNetwork（2017 年起的跨链基础设施老项目，4.2 万粉，仅品牌宣传，非极早期。）, @Bakxys（LayerZero CBO 个人号，项目早已上线，非极早期打新）, @LayerZero_Labs（LayerZero Labs 官方主体号，ZRO 早已上线，非极早期打新）, @KosovoWem（科索沃能源与矿业女性协会 NGO，非加密项目，关键词误命中）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊基础设施议题，非打新项目）, @LoopScale（Solana 已上线订单簿借贷协议，3.6 万粉成熟项目，非极早期打新）, @HalseyHuth（PayBox/Moonpay 成员个人号兼 Superteam 侦察员，非打新项目官号）, @PayBox（AI Agent 钱包产品已多端上线，4.5 万粉，非极早期且无代币打新）, @kleffew94（个人开发者账号（x402 联合作者），无自有项目发行或可参与打新入口，属个人号不收。）, @HODLonAnubis（$HODL 已在 oftfun 发币上线并登陆 CoinGecko，属已上线老项目，非极早期。）, @AstraCoreGlobal（成品钱包+DEX 已上线运营，推文为营销互动与代销他人白名单，非极早期自有发行。）, @Anubis_Labs（Anubis Chain 生态孵化器/资本机构，属基础设施与投资方，无打新发行与参与窗口。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3645)：ufNext=2512, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
