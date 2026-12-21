# RESULT R3280

- 时间：2026-12-21 11:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 110（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 2、Mentions 1 + 候选复核 68）
- GetXAPI: balance_total 122.863 -> 122.743 | spendUsdEst≈0.1080
- smartFollow: {"calls": 17, "newHits": 5, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2964 -> 3014 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=38 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2909344)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @instarbuilds（极新（2026-12-20）有官网与图文进展，但为硬件机器人项目、无代币或参与入口，先观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化发射台官号（52 粉），官号自述 smooth start，已开放创建与交易，仍可参与。）, @omniriskio（AI 加密风控账号较新，但仅发风控观点长文，未见代币、mint 或任何可参与预告，暂列观察）
- reject (31): @airseller0（KOL/交易员号，内容为行情评论与meme喊单，非项目官号。）, @michelMX65（Degen交易员KOL，喊单已上线meme币，非极早期项目官号。）, @spizia_mdd（个人degen投资者号，仅转发与评论他人meme币，非项目官号。）, @PainBnb（BNB生态内容/科普KOL，非极早期项目官号。）, @charge_（Prest（已上线金融基础设施/neobank）创始人个人号，非极早期打新项目。）, @L0GURT（个人号，内容为随机图片/视频与闲聊，无项目定位或预告。）, @migo5468（个人号，仅转发/参与Pixelateids等他人项目，非项目官号。）, @CypherPunksArt（已运行143天的NFT拍卖项目，非极早期、非打新。）, @DamianoNotes（AI内容/教程KOL个人号，非加密打新项目官号。）, @sightxyz（$SIGHT已发币上线（Dex Paid 15k），非极早期未开盘项目。）, @perptools（DEXTools 官方永续 DEX 已成熟运营并进入 Season 2，非极早期、无新发行。）, @tudum（0 推文、8 粉、无官网无 bio 的空壳个人号，无法确认任何项目。）, @Forma_Robotics（机器人 RaaS 项目，官号自 05-13 后长期停更并自述内部整顿，非加密发行、已不可参与。）, @LayerZero_Labs（LayerZero 母公司官方机构号，ZRO 已发币、项目成熟，非极早期。）, @caleb_banister（LayerZero 联创的个人账号，以闲聊与转推为主，个人号不收。）, @arilitan（前 LayerZero COO 的个人账号，18 条中 16 条为转推，非项目官号。）, @amiasmg（QED 投资合伙人个人号，聚焦 fintech 投资观点，与加密打新无关。）, @QEDInvestors（老牌传统 fintech VC 机构号，非加密项目方、无任何发行或参与入口。）, @Bakxys（LayerZero Labs 首席商务官个人号，以转推为主，仅宣传已上线的 ATLAS/ZRO，非新项目打新）, @blakecduncan（Alchemy 工程师（前 ZeroDev/EF）个人号，讨论以太坊与后量子钱包开发，非项目官号）, @LoopScale（Solana 订单簿借贷协议已上线运营并经历攻击复盘，3.6 万关注，属成熟项目）, @HalseyHuth（个人号（MoonPay/PayBox 员工、前投资人），以被投与生态项目推荐为主，非项目官号）, @PayBox（AI Agent 钱包/支付产品 2024 年即上线多端、4.5 万关注，属成熟基础设施非极早期打新）, @a_g_e_n_c（Solana 代理劳务市场已上线并有真实付费交易，属已运营产品，非极早期打新）, @ryanzarick（LayerZero Labs 联合创始人兼 CTO 个人号，内容为 ATLAS/Zero 已上线技术路线）, @SteakhouseFi（机构级金库策展方，2022 年运营至今、1.3 万关注，属成熟 DeFi 机构非极早期）, @reservoir_xyz（收益金库协议 2022 年运营，Agua 金库已上线 4 个月、TVL 超 2000 万美元，属成熟项目）, @cryptomedics01（这是个人 KOL、推广博主账号，内容为 Web3 求职与喊单；没有项目官方身份，也没有可参与的事件。）, @briandibriz（这是肯尼亚个人生活号，只有一条非加密内容的转推视频；没有项目官方身份。）, @VibeCoinOnAnon（$VIBECOIN 已上线流通，官号只做日常 meme 与社区空喊；没有 mint、预售或新增参与入口。）, @OFTCAT_（$OFT 已有合约地址并在 @AnubisLayer1 上线流通；官号只连载故事与喊单，无新增可参与环节。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3281)：ufNext=3014, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
