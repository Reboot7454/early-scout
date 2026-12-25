# RESULT R3462

- 时间：2026-12-25 09:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.82 -> 114.814 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2713 -> 2763 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=2987385)

## 新收录 (1 张)

- knotpaddev｜KNOTPAD｜@KNOTPADdev｜台子/Meme｜focus:false｜links.x=https://x.com/KNOTPADdev｜极早期发射台官号（12-23 建号、38 推），产品已上线、任何人仍可发币参与，符合官方推特+极早期仍可参与两条门槛。

## 观察 / 拒绝

- watch (3): @SUPERQURVE（昨日新建账号零推文、零关注、无官网与简介，仅出现在 Discord #alpha-1，官号未发任何预告，无法确认项目。）, @loganallc（Hyperfirm 概念发布帖热度高（12万浏览/719赞）并有官网，但仅 AI 经济宣言式 PDF，未见代币、mint 或白名单入口。）, @Qavvixyz（官号极早期但属基础设施且疑已发币，无 mint/预售入口，列观察。）
- reject (30): @deepenfi（项目已发币上线且产品运行中（$DEEPEN 46小时成交100万美元、LP/桥/金库已上线），非极早期可参与打新。）, @glu_sol（个人 LP 日志型 KOL 号，只记录 Meteora DLMM 盈亏与段子，非项目方发行。）, @Kurtaku21（NFT 艺术家个人号，旧作 mint 已结束且自述结构出问题，无新发行或可参与窗口。）, @sco8tio（个人开发者涨粉自述号，内容为 follower 增长、蓝标与提示词技巧，无代币发行或打新入口。）, @open_intel_fdn（非营利 AI 政策基金会，官号明确声明无发币计划并提示 Solana 上有冒名 meme 币，非打新标的。）, @lesnjakmartin（个人内容营销/教练账号，售卖获客系统培训，与加密打新无关。）, @whitfill_parker（AI 评测研究者个人号（METR），内容为 swarm 与 benchmark 讨论，无项目发行。）, @codyreim247（亚利桑那州众议员个人号，内容为 AI 立法与隐私议案，与加密打新无关。）, @launch（传统创业加速器，无代币与任何 mint/预售，不属极早期加密打新。）, @amiasmg（VC 合伙人个人号，非项目方且无任何可参与发行。）, @EtchytheAlpaca（代币 10 月已发行上线，属已发币的吉祥物 meme 号，非仍可参与的极早期。）, @streetethics_（音乐厂牌/播客号，无任何加密发行或参与入口。）, @QEDInvestors（投资机构官号，只发行业观点，无任何打新或发行活动。）, @zodl_app（成熟 Zcash 钱包产品官号，无新发行或可参与额度。）, @Bakxys（机构高管个人账号，所提产品已上线，无任何可参与的早期发行。）, @ninja_dev3（个人开发者号且产品已上线成熟，不属极早期可参与的打新项目。）, @LayerZero_Labs（这是 LayerZero 官方号的备用账号，项目早已发币上线（ZRO 已流通且官方在增持），属于老项目，不符合「极早期、仍可参与」的条件。）, @blakecduncan（这是 Alchemy 工程师的个人账号，只发表技术观点和行业评论，没有自己的项目发行或打新活动。）, @ApexRisingio（APEX Rising 的 $APEX 已经上线流通，Lend、NFT Hub、Launchpad 等多项产品也早已运行，属于已发币的老项目，不是极早期可参与的打新。）, @kaepora（这是密码学家 Nadim Kobeissi 的个人账号，只发表学术评论和密码学观点，属于个人 KOL 号，不符合收录条件。）, @LoopScale（Loopscale 是 Solana 上已经成熟运行的借贷协议，合作和金库都在正常运行，属于老项目，不符合「极早期、仍可参与」的条件。）, @HalseyHuth（这是 Halsey Huth 的个人账号，属于 Moonpay 和 PayBox 员工的个人号，只发布观点和转推，不是项目官号。）, @commonwarexyz（commonware 是区块链底层密码学、共识基础设施的库项目，不是打新、发射台或代币发行项目，按规则基础设施类不收录。）, @PayBox（PayBox 是 AI agent 钱包产品，iOS、Android 和 Web 多端早已上线，是 45K 关注量的成熟产品，没有仍在进行的打新或早期发行。）, @kleffew94（这是 Kevin 的个人账号，x402 协作者，主要发布对 AI agent 和评测的观点，属于个人号，不是项目官号。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，以日常闲谈为主，LayerZero 项目早已成熟上线，个人号不收录。）, @Dialectic_Group（成立多年的加密基金/机构号，推广自家 DeFi Bench 与代币化股票合作，无任何早期代币发售或可参与 mint，属于老项目/机构。）, @arilitan（个人号，粉丝数不多、原创推文仅 2 条，内容为对某项目公开上线的表态，无官号预售、mint 或可参与窗口。）, @hryhorii77（个人号，内容为在 Base 上做代币化股票产品 afterbook 的讨论，无官方发售、预售或可参与 mint 的时间。）, @PairSync（美股、印股与 HL 永续合约的配对交易统计数据服务账号，无代币、无 mint 或预售，也不属于加密打新项目。）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3463)：ufNext=2763, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
