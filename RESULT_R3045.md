# RESULT R3045

- 时间：2026-12-16 13:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 151.825 -> 151.652 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 565 -> 615 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=32 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2860882)

## 新收录 (1 张)

- useultima｜Ultima｜@useultima｜台子/Meme｜focus:false｜links.x=https://x.com/useultima｜12-13 新建的 Solana 发射台官号，官网、发射与持币分红工具已可参与，属极早期可参与项目

## 观察 / 拒绝

- watch (2): @thisisan_dy（个人号仅转发第三方 Notties 免费 mint 白名单链接，官号自身未发声）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号极早期（tw=23、fwing=14、2026-11 建档），DogeOS 上可编程发射台仍在 Chikyū 测试网开放、未开盘，符合「官号+极早期可参与」两条门槛。）
- reject (31): @wifmasreturns（代币已发币上线并进入喊单拉盘阶段，非极早期可参与机会）, @SeanNotShorn（Derive 研究员个人号，非项目官方推特）, @deriverse_io（2022 年起运营、已上线交易与 SDK 的成熟 Solana 永续协议，非极早期）, @yizzle_ev（个人预测市场交易员号，发布招聘与日常，非项目官号）, @sigdonator（个人预测市场交易员号，无项目或可参与发行）, @1stprompt（个人 AI 开发者号，内容为大模型与开源话题，与打新无关）, @getmintmoney（支付/对账类金融科技官网号，无代币发行或打新动作，属基础设施）, @smolemaru（已有 $zaibatsu/$TACHI 的老牌艺术家号，仅泛泛提及想在 Ink 上做新东西，无具体公告）, @TheOfficialCICo（$CIES 已发币并登陆 DEX Screener 进入持币分红阶段，属存量代币营销，非极早期新盘。）, @perptools（DEXTools 官方永续合约 DEX，产品早已上线并有 5.5 万粉丝，不属极早期可参与项目。）, @realfi_co（RealFi 稳定币生息产品已上线多链、$sUSDrf 市值 320 万美元，属成熟 DeFi 而非新盘。）, @CallPutApp（期权交易产品已正式上线并频繁办 AMA，属成熟应用，无未开盘发行或参与窗口。）, @vesuxyz（Starknet 上成熟借贷协议，正处理预言机事故赔偿，无新盘或早期参与点。）, @crypto_ninjas（新闻与研究型媒体号，纯资讯科普输出，按规则不予收录。）, @EkuboProtocol（Starknet 上最大 DEX，2.3 万粉丝、产品成熟且多重功能已上线，非极早期。）, @trovesfi（Starknet 上 BTCFi 金库产品已运营并被攻击善后，属成熟 DeFi 且非新发行。）, @flarememecoins（Flare 生态链上数据核对/科普账号，只做数据解读与喊话，并非发行或发射台项目。）, @ereborbank（美国持牌商业银行，资产超80亿美元，属传统银行实体，无代币或打新活动，不属早期可参与项目。）, @Dog_Planet_ERC（2021年老项目，已在Base发行DP/DPC/DPS等多枚代币并有游戏挖矿，属已发币上线，不属极早期可参与打新。）, @nomorelabs（2023年成立的链上艺术团体，官方明确将征途系列推迟到明年，无现行白名单/预售可参与。）, @baltexio（privateswap产品已上线运营（个人账户、跨链200+链），属成熟基础设施，无代币发售或早期参与机会。）, @poidhxyz（已上线的社交悬赏平台，官方简介明确「we don't have a token」，无代币发行或极早期参与口。）, @GundariuMGame（机甲浏览器游戏/NFT项目，属游戏类不收；虽有pre-launch活动，但无代币发售，仅为NFT铸造与任务。）, @GIWA_by_Upbit（Upbit旗下公链基础设施本身（GIWA），主网未上线仅测试网，无代币/预售或可参与发新，属基础设施不收。）, @AnchorWatch（比特币托管与保险服务商，2022年起运营的企业级产品，无代币/预售或早期打新机会。）, @Re7Labs（DeFi金库策展团队，已在Morpho/Derive/Jupiter运营多只金库，属成熟基础设施/资管，无代币发行或极早期参与。）, @upshift_fi（稳定币收益基础设施，已于Uphold、Flare等30+链上线产品，属成熟有收益金融产品，无代币发行或打新窗口。）, @bittensor（Bittensor 是已发币上线多年的老项目（TAO 已流通），且官号 0 条原创、全为转推，无任何新打新或极早期参与窗口。）, @PyroZeroX（个人号（Josh Grubbs）推广自研 NFT 游戏 GundariuM，属个人号+游戏类，按规则不收；无公开 mint/预售钟点。）, @silentguyy66（个人号，内容为 Grok/GPT 使用技巧的模板化 AI 教程帖，无任何项目方官号属性、无代币发射或可参与窗口。）, @xing8047（个人号，推文为「烈日王城」游戏带充值返佣的拉新推广（含 referral 链接邀人充值），属个人号+游戏推广，且非 Tape/电路项目方官号。）
- 404/失效 (1): @eyearea
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3046)：ufNext=615, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
