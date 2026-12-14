# RESULT R2958

- 时间：2026-12-14 17:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 28.116 -> 27.929 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2449 -> 2499 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=85 nonNft=78 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=385, bytes=2848926)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (6): @trytalp（极早期 AI 项目（tw=4、fwing=1）被聪明钱捕获且有官网，但仅发模型 benchmark，无代币/mint 或参与入口，先列观察。）, @nipuxx（极早期官方号（仅 2 条推）有官网+视频并称「Release soon」，YC 与 140 万美元 pre-seed，但预告的是 AI 模型发布、无代币/mint，先列观察。）, @OrdiLinkTrade（账号12-09新建、产品每日更新，但$ORDILINK已在EtchydotFun上线、非预售或打新对象，列观察。）, @lakzonevn（第三方每日mint汇总日历号，非项目官方号，仅作线索来源列观察。）, @Polyester（跨链DEX仍在测试网且未发币、可参与，但已运营约2年，非最早期，列观察。）, @folio_market（官号活跃且 F-Pools 钩子、MCP 已上线，但属代币化股票交易产品，非代币打新，等待名单已关闭，暂列观察。）
- reject (28): @stayliquidshow（加密访谈/播客节目官号，只做 AMA 直播与嘉宾剪辑，非项目方也无 mint/预售，属媒体号不收。）, @teton_ai（丹麦医疗 AI 公司（养老监护），2023 年成立并已拿 2000 万美元 A 轮，与加密打新无关。）, @0xKreko（个人 NFT KOL 号（1.6 万推），只搬运/点评别人的免费 mint 与白名单，非项目方官号，个人号不收。）, @artemis_intel（链上量化分析工具，$SPARTAN 代币已流通、产品已上线展示 8x 战报，仅预告新页面功能，非打新/铸造标的。）, @Peenutslmao（个人交易员生活/心态向账号，无项目方身份、无铸造或预售，个人号不收。）, @NeetikaBansal（Stripe 高管个人号，内容为支付基建与收购新闻，非加密打新项目。）, @alexmichael（个人号，刷同一条推文链接，仅提到自己在做 @slopranks，无项目官方发行信息。）, @OtherGamesXYZ（Otherside 上的社区活动/游戏运营方（2025 年已活跃，2586 推），圣诞打卡抽 MAYC 属游戏活动，非新发行，游戏类不收。）, @riyad_x1（个人Web3社区KOL号，非项目官方，只发TapeOut/BEM二创内容。）, @exoticdotxyz（股票敞口/Pre-IPO交易平台已上线运营，非极早期打新，不予收录。）, @crypto_ninjas（加密新闻媒体号，非项目官方，依规则媒体科普号不收录。）, @perptools（DEXTools官方永续DEX，成熟运营，非极早期；LayerZero关联未核验。）, @sohanbtc（个人加密网红/收藏账号，发布TapeOut/BEM二创内容，非项目官方。）, @blupryntco（合规区块链基础设施公司，非极早期发行或打新项目。）, @LayerZero_Labs（LayerZero Labs公司主体号，$ZRO已长期上线，非极早期项目号。）, @emcd_io（成熟比特币矿池官方号，多年运营、无代币发行或公开参与入口，不属极早期打新。）, @caleb_banister（LayerZero 联合创始人个人号，仅零散闲聊与转推，非项目官号也无预告。）, @arilitan（LayerZero 前 COO 个人号，几乎全为转推，无官方项目预告。）, @amiasmg（QED 合伙人个人号，内容为金融科技评论，无加密项目预告。）, @QEDInvestors（老牌 fintech 风投机构官号，内容为行业报告与播客，非项目发行方。）, @Bakxys（LayerZero 高管个人号，转推为主，ATLAS 已上线非公开打新。）, @hydration_net（2020 年成立的老 DeFi 协议，近期仍在处理被盗事件，非极早期新项目。）, @blakecduncan（Alchemy 员工个人号，讨论合规与量子安全议题，无项目发行信息。）, @WecanGroupSwiss（2014 年老牌合规科技公司，$WECAN 已在 Bitstamp/SwissBorg 流通，非极早期。）, @LoopScale（Solana 上已上线的订单簿借贷协议（含 Earn 金库），官网/产品成熟且近日在处置攻击事件，属老项目非极早期打新。）, @HalseyHuth（个人号（0xHalsey.eth，MoonPay/Paybox 员工），只发 AI 行业观察与日常，非项目官方号且无任何打新预售。）, @PayBox（PayBox 为已上线多端的 AI Agent 钱包/支付产品（iOS/Android/Desktop/Web），无 mint、无预售、无白名单，属成熟项目而非极早期。）, @KuCoinFutures（KuCoin 交易所合约业务官方号，只发成交量、涨幅榜与活动，无新项目发射或预售，属交易所基础设施。）
- 404/失效 (2): @SelfProtocol, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2959)：ufNext=2499, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
