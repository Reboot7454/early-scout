# RESULT R3046

- 时间：2026-12-16 14:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 151.634 -> 151.473 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 615 -> 665 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2861072)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @CallPutApp（该账号是 GIWA/Robinhood Chain 生态中已上线的期权交易应用，目前只有 AMA 与产品推广，没有代币或 mint 预告，暂不建卡。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号是 DogeOS 生态中极早期的可编程代币发射台官号，粉丝仅 33、推文 23 条；它发布了多条视频和图片预热，并说明正在 Chikyū 测试网运行，属于仍可参与的早期项目。）
- reject (32): @tungdinosty（这是个人 meme 交易员账号，tweets 只谈 pump.fun 喊单和 1 SOL 挑战，没有项目官号预告，也没有 mint。）, @yizzle_ev（这是个人或私募性质的预测市场交易团队，内容是招聘交易员和业绩自述，不是代币项目官号。）, @sigdonator（这是预测市场交易员个人号，只有播客和生活随感，没有任何项目或 mint 预告。）, @1stprompt（这是 AI 开发者的个人号，内容为开源模型越狱与政策评论，不是打新项目官号。）, @thisisan_dy（这是个人号，以转推为主，原创帖只是带推广链接分享他人 Notties 白名单，不是项目官号。）, @getmintmoney（这是支付公司 Mint 的内容营销号，只发商户结算科普，没有代币或 mint。）, @smolemaru（这是已发 $ZAIBATSU/$TACHI 的老项目艺术家个人号，只是模糊说想在新链做东西，没有官号 mint 或预售预告。）, @ueisol（$UEI 已在 pump.fun 上线且 CA 写入 bio，属于已发币，不在极早期打新范围。）, @halfandhalfart（产品已上线，$HALF 的 CA 也已写入 bio，属于已发币；本轮只是预告 24 小时内公布 tokenomics，不是可参与的预售或 mint。）, @HamonPaulm（这是 AI/基础设施创业者个人号，发营销实验与随笔，没有代币或 mint 预告。）, @perptools（由 DEXTools 支持的官方永续合约 DEX 已正式上线，并在 LayerZero ATLAS 上线运行；它属于成熟老项目，既没有打新或预售，也没有可参与的早期机会。）, @crypto_ninjas（该账号是加密新闻媒体与研究资讯号，属于纯新闻科普，按规则不收录。）, @LayerZero_Labs（这是 LayerZero 官方机构号，ZRO 早已上线，账号只有两条且涉及国库增持公告，不属于极早期打新。）, @caleb_banister（该账号是 LayerZero 联创的个人号，以闲聊内容为主，不是项目官方号。）, @baltexio（这是隐私跨链兑换服务 Baltex 的官号，产品和个人账户均已上线运营，属于成熟老项目，没有早期打新机会。）, @arilitan（该账号是 Ari Litan 的个人号，他曾在 LayerZero 任职，目前没有项目官方预告。）, @amiasmg（该账号是 QED Investors 合伙人的个人账号，主要讨论金融科技投资，已经发币或面向打新的内容不涉及。）, @QEDInvestors（该账号是 QED Investors 这样一家风险投资机构号的账号，内容都是投资报告或播客，没有项目打新。）, @Bakxys（LayerZero CBO个人号，ATLAS已上线，非极早期可参与打新）, @blakecduncan（Alchemy开发者个人号，无新项目或打新事件）, @LoopScale（老牌链上借贷协议，曾遭攻击，非极早期打新）, @HalseyHuth（个人号，聚焦PayBox/JoinGulfstream，无早期打新）, @PayBox（已上线AI Agent钱包产品，非极早期可参与打新）, @flarememecoins（Flare meme币分析工具号，非发射或打新项目）, @omniriskio（风险情报分析号，无发行或打新事件）, @poidhxyz（2023年老项目，无代币，非极早期打新）, @GundariuMGame（机甲游戏项目，按规则游戏类不收）, @ryanzarick（LayerZero CTO个人号，ATLAS/Zero已上线，无早期打新）, @OrdDropz（账号非极早期，且仅转推第三方 Ordinals 拍卖，无自有正式开盘或薄荷预告，不满足收录条件。）, @bittensor（Bittensor 为已上线老项目，且该号原创内容为0，不满足极早期新项目收录条件。）, @SteakhouseFi（Steakhouse Financial 为成熟 DeFi 金库/资管项目，已上线运营，非极早期新项目。）, @reservoir_xyz（Reservoir 为已上线 DeFi 金库协议，Agua 金库运行数月且 TVL 较高，非极早期项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3047)：ufNext=665, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
