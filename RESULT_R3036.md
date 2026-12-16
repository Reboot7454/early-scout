# RESULT R3036

- 时间：2026-12-16 09:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 153.446 -> 153.3 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 115 -> 165 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2857952)

## 新收录 (1 张)

- aporia-trade｜Aporia｜@Aporia_Trade｜打新｜focus:false｜links.x=https://x.com/Aporia_Trade｜项目官方推特，Kaspa 上首个 CLOB 订单簿 DEX，已有官网和白皮书，官号曾开放 150 个测试网名额（applications live），属极早期可参与。

## 观察 / 拒绝

- watch (3): @smolemaru（个人 NFT 艺术家号（已发行 $zaibatsu 等上线代币），仅模糊预告想在 @inkonchain 做新东西，没有项目官号或机制细节，因此列入观察。）, @outrun_market（官号仅转推、无任何原创预告，先列观察不建卡）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期且仍可参与，自称 PAWUP 发射台即将上线并发布视频预告，满足两条收录门槛）
- reject (30): @khouuba（创始人个人号执行推广，odall 市场已上线（try it now）且已关联 Solana 代币，不是项目官方号，也不在打新期。）, @getmintmoney（这是支付公司官方号（getmint.money），推文是年终结算营销内容，没有代币、mint 或预售预告，不是打新项目。）, @yizzle_ev（这是预测市场体育交易员的个人号，正在招聘交易员，不是项目官方号，也不涉及代币发行。）, @sigdonator（这是预测市场交易员个人号，推文只涉及线上活动和播客，没有项目官方号或发行信息。）, @1stprompt（这是 AI 开发者个人号，内容为开源模型、越狱和监管话题讨论，既不是项目官方号，也不涉及打新。）, @thisisan_dy（这是 19 个粉丝的个人号，只转发并申请第三方 Notties free mint，不是项目方，也不是早期项目官号。）, @CyberRektruck（这是韩国加密 KOL 号，内容为 Four.meme 活动、交易所上币清单和二级行情转述，非项目官号，也不是打新。）, @CryptoNataNata（这是 Kraken 增长相关 KOL 个人号，内容为 AI 创作和日常分享，没有项目官方号，也没有发行信号。）, @plether_fi（主网已上线运营、测试网竞赛已结束并开放手续费分成，非仍可参与的极早期打新）, @animemakersol（$ANIMAKER 已发币上线并给出合约地址，打新窗口已过）, @LayerZero_Labs（LayerZero 已发币 ZRO 的成熟项目主体号，非极早期打新）, @realfi_co（稳定币产品已在以太坊主网上线运营，距 ICO/预售阶段已久，非极早期）, @crypto_ninjas（加密新闻媒体号，纯资讯解读，非项目官号打新）, @hellotradeapp（券商类 App 已上线运营并进入私有 alpha，非代币发行类极早期打新）, @caleb_banister（LayerZero 联创个人号，非项目官号，不收录）, @arilitan（Ari Litan 个人号，多为转推，非项目官方打新渠道）, @ereborbank（美国国家特许银行，资产逾80亿美元，非加密极早期打新项目。）, @baltexio（隐私跨链swap已全量上线运营，功能成熟，非极早期仍可参与的打新。）, @OrecastNews（ASX矿业公司AI研报账号，与加密打新完全无关。）, @amiasmg（QED合伙人个人账号，只谈金融科技观点，非项目官号。）, @QEDInvestors（全球金融科技风投机构账号，发布研报观点，非打新项目官号。）, @Dog_Planet_ERC（多链NFT+Colony游戏+Base挖矿项目已运行多年，非极早期打新。）, @Bakxys（LayerZero首席商务官个人号，发布公司动态，无新发行机会。）, @nomorelabs（链上艺术集体已运营多年，新系列发行延期至明年，非极早期打新。）, @blakecduncan（Alchemy工程师个人号，技术讨论为主，非项目官号。）, @LoopScale（Solana借贷协议已上线多季并经历安全事件，非极早期打新。）, @HalseyHuth（个人号（MoonPay 员工/前投资人），近期只推 @JoinGulfstream 申请与 AI 话题，无自有项目发行或可参与窗口）, @PayBox（已上线的 AI 代理钱包/支付产品（iOS/Android/桌面/网页均有），属基础设施且非极早期，无 mint 或代币预告）, @flarememecoins（第三方 Flare 数据分析播报号，只追踪 FXRP 流向与 Meme 核查，无自有项目发行，也无参与入口）, @omniriskio（风险情报分析号，推文为风险叙事科普且自 6 月起停更，无官网链接、无代币/mint 或早期参与机制）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3037)：ufNext=165, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
