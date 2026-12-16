# RESULT R3051

- 时间：2026-12-16 17:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 150.704 -> 150.53 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 865 -> 915 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2862162)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @metastreamsio（官号0推文、无任何预告，仅bio称链上金融可编程层，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号只有 5 条推文、33 个粉丝，是极早期项目；DogeOS 官方背书的可编程代币发射台已在 Chikyū 测试网开放创建和交易，仍可参与。）, @outrun_market（该账号创建于 2026-11-28，有 6 条推文、53 个粉丝，属于极早期，但 6 条动态全部是转推、没有官号原创预告，因此按规则暂列观察，不建立新卡。）
- reject (31): @1stprompt（个人AI开发者，推文只讨论开源模型与越狱，无任何发币/mint预告。）, @thisisan_dy（个人号，仅转推他人 Notties 免费mint链接，非项目官号且未首发预告。）, @getmintmoney（支付公司官号，推文是商户结算内容营销，无代币/mint计划。）, @smolemaru（艺术家/KOL个人号，ZaibatsuWagies为老项目，仅在推文提「想在ink上做点新东西」无mint信息。）, @riverbci（脑机接口公司官号，0原创推文仅转发，非加密打新项目。）, @mostrobotic（YC S26 机器人公司，推文为晚餐直播邀请，非加密发行项目。）, @sososazesh（VC 创始人个人号，宣布成立15M早期基金，无代币/mint。）, @TobyLevy1014（VC投资人个人号，推文为创业与投资观点，无任何发行/参与入口。）, @taoroalin（AI安全研究者个人号，推文为模型与政策讨论，无链上发行信息。）, @perptools（DEXTools 官方永续 DEX，已上线 LayerZero Atlas 并有多链现货，粉丝 5.5 万，不属于极早期且已开盘，因此不收录。）, @vesuxyz（Starknet 老牌借贷协议，已上线两年并经历预言机事故与恢复，已不是极早期项目。）, @plether_fi（美元指数永续合约 DEX 已完成多轮审计，主网与费用分享均已上线，不是极早期项目，也没有可参与的首发。）, @crypto_ninjas（这是新闻资讯和链上分析类媒体号，没有项目方身份，因此不收录。）, @Dog_Planet_ERC（2021 年起运行的老 NFT/游戏项目，已在 Base 发币（DPC/DPS），当前 mint 属于长期存量运营，不是极早期首发。）, @EkuboProtocol（项目从 2023 年起就在 Starknet 上线，已成为较大 DEX；隐私换币与 Shadow Accounts 均已在主网运行，因此不属于极早期项目。）, @EvoLinkAi（该账号是已上线运营的 AI 模型 API 聚合平台，只发布模型降价和上新通知，没有代币或首发参与线索，不属于打新。）, @nomorelabs（该账号是自 2023 年起运营的 Ordinals 艺术社群，销售已排到明年，新合集「Comrades of the Hood」官宣推迟至明年，当前不可参与。）, @trovesfi（2024 年已上线的 Starknet BTC 收益策略项目，10 月底遭漏洞攻击暂停金库，非极早期不可打新。）, @hellotradeapp（链上券商 App 已私募 alpha 实盘交易 1200+ 股票，无代币/铸造事件，不属打新标的。）, @baltexio（跨链隐私兑换与个人账户已上线运营，成熟产品非极早期项目。）, @Re7Labs（2021 年成立的 DeFi 金库策略商，多个金库已上线，不属极早期。）, @bittensor（成熟主网 AI 项目，官号仅转推无原创，非极早期。）, @silentguyy66（个人 AI 技巧分享账号，非项目官方推特。）, @stanleywu84（Ankr 联合创始人个人号，非新项目官号。）, @MaxGuruAI（喊单/信号 KOL 号，推文为推荐已上线 Solana meme 币，非项目官号。）, @giwadoteco（GIWA 生态资讯聚合媒体号（giwa.eco），非项目官方推特。）, @SazidOnX（空投推广 KOL 号，附 DM 推广，非项目官方推特。）, @Fatomd33（个人持仓/情绪号，非项目官号，全篇为对 TapeOut/$BEM 的个人观点与生活杂谈，无任何可参与的 mint/预售或早期额度。）, @KckiMk（中文时政/社会议题视频搬运评论号，与加密打新无关，无项目、无代币、无参与入口。）, @HandlesLink（支付类产品已正式上线（Eden/Ethereum/Arbitrum/Base/BNB），属已上线基础设施，无代币、mint、预售或白名单等可参与的早期打新动作。）, @TheDAOLabs（2021 年成立的老牌 Social Mining 平台，官号在推博客与 AI 话题内容营销，无新链、无 mint、无早期额度，不属新收录。）
- 404/失效 (1): @TapeOutWorl
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3052)：ufNext=915, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
