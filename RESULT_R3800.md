# RESULT R3800

- 时间：2027-01-01 12:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 107.774 -> 107.768 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 911 -> 961 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=90 nonNft=85 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=3001979)

## 新收录 (2 张)

- fadepadfun｜FadePad｜@Fadepadfun｜台子/Meme｜focus:false｜links.x=https://x.com/Fadepadfun｜X Layer上极早期发射台，创建仅1天仍可参与发币，官号自宣新功能soon
- runedbnb｜Runed｜@RunedBNB｜台子/Meme｜focus:false｜links.x=https://x.com/RunedBNB｜BNB Chain上极早期Runes发射/交易平台，创建仅1天，官号自宣DROPS coming soon

## 观察 / 拒绝

- watch (3): @conesdotfun（新号共0推文，仅有Cones账号名与Discord alpha-1线索，无官号预告或项目信息，暂列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 Season 1 $LCI 空投进行中、封闭测试可报名、TGE 定 Q1 2027，极早期且仍可参与）, @InkBoundsNft（新号零推文、无任何官方预告或参与信息，先列观察）
- reject (29): @BearGrizzzy（个人base.eth KOL号，发布INKTERNS/OpenSea相关mint与空投推广链接，非项目官方账号，不收录。）, @GeneralWeigs（个人NFT/加密KOL号，内容为NFT社区互动与日常，无项目官方预告，不收录。）, @Digtownxyz（项目官号但为已发币上线的Solana浏览器挖矿游戏，已发CA并重启代币，不符合游戏与非已上线门槛。）, @collectible（个人交易员/KOL号，内容为Pumpfun喊单与返佣分享，非项目官方账号，不收录。）, @Phil_Holland（SpaceX员工个人开发者号，分享个人AI/网页应用，非加密项目官方账号，不收录。）, @coleJJ3（韩国AI创作者个人号，内容为AI视频制作与Newtake合作，与打新无关，不收录。）, @alexandrafted（个人加密KOL号，内容为个人日常与KOL合作，无项目官方发布或预售预告，不收录。）, @dougen_btc（Ordinals收藏者及OrdsBot创始人个人号，无新项目官方预告，不收录。）, @nft_brewer（个人KOL/持币者号，讨论RingsSOL与链上数据项目，非项目官方账号，不收录。）, @clanker_world（成熟 Base 发射台，已上线并大规模运行，非极早期项目，也无新开盘预告）, @Treggs6（个人 KOL 号，谈 Launch to Seed 等观点，非项目官方号和极早期首发）, @amiasmg（QED 投资人的个人号，发帖为旧内容且无任何项目首发）, @sonsofsatoshi0（Bitcoin Ordinals 老项目，最新帖为 6 月无近日 mint 预告，已过极早期）, @QEDInvestors（风投机构官方号，发金融科技研究报告，非打新项目）, @ZimbabweReview（津巴布韦经济新闻媒体号，政策法规解读，非加密打新项目）, @Bakxys（LayerZero 高管个人号，讨论 ATLAS 交易所等，非项目官方号和打新标的）, @TheAntAcademy（老牌 NFT 教育社区/学院，非极早期首发项目，无 mint 预告）, @feeldotcash（股票24/7交易App已上线iOS/Android/Web，非极早期打新机会）, @LayerZero_Labs（ZRO已发币上线，本号仅发增持公告，非极早期项目）, @BOCCHI_GDL（日本偶像团体官号，线下演出票务，与加密打新无关）, @jialol1（中文交易KOL个人号，分享行情与游戏体验，非项目官号）, @blakecduncan（Alchemy工程师个人号，讨论AI agent与账户，非打新项目）, @LoopScale（已上线订单簿DeFi借贷协议，运行成熟非极早期）, @cournotprotocol（已运行一年AI oracle基础设施，有成熟数据与融资，非极早期）, @HalseyHuth（PayBox/Moonpay个人builder号，非独立打新项目官号）, @PayBox（AI 智能体钱包与支付卡产品已上线多年，有 57 万用户和 120 万笔交易，属于成熟基础设施，既不是极早期项目，也没有 mint 或预售。）, @goldskyio（面向企业的区块链索引与数据基础设施，服务大型客户，无代币发行或 mint 计划，不是打新标的。）, @kleffew94（x402 联合作者的个人账号，发言多为转推与观点，没有项目官方账号，也没有 mint 或预售。）, @alliumlabs（机构级链上数据平台，客户包括 Visa、Bloomberg、Coinbase，内容以机构研究报告为主，无代币发行和 mint。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3801)：ufNext=961, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
