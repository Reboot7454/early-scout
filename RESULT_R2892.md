# RESULT R2892

- 时间：2026-12-13 08:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 39.12 -> 38.956 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2266 -> 2316 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=96 nonNft=88 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=439, bytes=2996957)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @hertzlinechart（官号 4 天新、有官网和 pump.fun 地址，但 $HERTZLINE 已在 Solana 主网运行，属做市基础设施，不满足「仍可参与」的极早期门槛。）, @ProjectShiesty（该项目的 NFT 已经 mint 完成；官号只发布了「更大更强」的产品预告，没有列出可参与的发行细节。）
- reject (30): @eCalmAlpha（社区型交易喊单群：NFT 门禁已经上线，推文全是返佣链接和晒单，不是极早期可参与的打新项目。）, @WhatMathMeans（理论物理学家的个人号：在讨论论文和光的几何属性，和加密项目发行完全无关。）, @sagrawal（创始人个人号：内容是他自家 exotic 平台的宣传，不是项目官方账号。）, @curious_mind21（个人评论号：只在发表投资观点和转推，没有任何项目发行或早期参与线索。）, @remi_gai（inconetwork 创始人个人号：在讲隐私公链的技术叙事，且项目已运行多年，不是新发行。）, @Esk3nder（Archetype VC 投资人个人号：发的是随笔和图片，没有项目发行线索。）, @maxime_bucaille（Draper VC 投资人个人号：内容是投资随笔和年度总结，不涉及新项目发行。）, @justinalick（交易员个人号：内容为生活碎碎念和行情吐槽，没有项目或发行信息。）, @0xKATYA（tempo 员工个人号：讲稳定币和支付叙事，并非项目官号也没有新发行预告。）, @RogueInfra（这是已上线的 Zcash 矿池服务，仅提供费率折扣和行情科普，不属于极早期可参与的打新项目。）, @DeVinci__Bot（这是已运行的链上喊单和筛选机器人，本身不提供可参与的发行机会，属于工具号。）, @BreathOfEstova（这是 Monad 上已公测的免费像素 MMORPG，属于已上线游戏，无法参与打新。）, @crypto_ninjas（这是新闻媒体与研究资讯站，只做行情和合规解读，不属于项目官方发新。）, @LayerZero_Labs（这是 LayerZero 已发币的成熟官方号，ZRO 早已上线，因此不是极早期项目。）, @pandorfsol（这是个人开发者账号，发布 GIWA 测试网游戏中的邀请返利链接，非项目官方。）, @VampsOnChain（Robinhood Chain 免费 mint 的预告发布于 9 月，NFT 已 mint 完成，官号随后没有新动作。）, @CCFF00club（这是已建立的 ERC-6551 会员 NFT 集合，当前帖子只是在为合作方分发免费 mint 白名单，并没有自身的早期发行。）, @caleb_banister（这是 LayerZero 联创的个人账号，发布日常闲聊内容，不是项目官方发行号。）, @TGRC_RH（已被铸造完成的NFT合集，靠抽奖和合作维持热度，并非官号预告的新mint。）, @arilitan（个人账号，前LayerZero高管，非项目官号也不发新打新。）, @amiasmg（QED投资人个人号，仅发评论转发，非项目官号。）, @Payward（Kraken母公司，成熟金融集团，非极早期项目。）, @QEDInvestors（风投机构官号，发行业报告与活动，不参与打新。）, @Bakxys（LayerZero高管个人号，发观点转发，非可参与项目。）, @blakecduncan（Alchemy工程师个人号，发技术评论，非项目官号。）, @PuffinHubx（ICP上已发币上线的meme加游戏生态，非极早期新mint。）, @LoopScale（Solana已上线的借贷协议，属DeFi基础设施非极早期。）, @qivaliseu（欧洲银行联盟发起的欧元稳定币，受监管成熟机构非极早期打新。）, @HalseyHuth（项目创始人个人号，非项目官号，本人无任何打新或预售预告，仅为日常发帖与行业点评）, @PayBox（AI agent 钱包与支付产品已全端上线（iOS/Android/Desktop/Web），属已上线基础设施，没有代币首发、mint 或白名单等仍可参与的极早期动作）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2893)：ufNext=2316, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
