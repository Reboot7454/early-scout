# RESULT R2888

- 时间：2026-12-13 06:33 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 39.818 -> 39.652 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2066 -> 2116 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=91 nonNft=82 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=438, bytes=2997244)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (30): @danintheory（OpenAI 科学家个人号，只发数学/科研动态，非项目官号也无任何发行。）, @eCalmAlpha（2023 年创建的老 NFT 门控交易群，无新发行或可参与的新资产。）, @sfxnz（个人 AI 爱好者账号，只聊本地 AI/开源，非项目官号。）, @WhatMathMeans（理论物理学家个人号，纯科普讨论，非项目官号。）, @hertzlinechart（项目官号但 $HERTZLINE 已上 Solana 主网并运行做市与回购销毁，属已发币上线。）, @sagrawal（个人号，其 exotic 资产交易平台已上线，非新发行且非官号。）, @curious_mind21（个人 VC/评论号，只发行业观点，无项目发行。）, @remi_gai（Inco 创始人个人号，讨论隐私与治理，非可参与的新发行官号。）, @Esk3nder（Archetype VC 投资人个人号，只发观点，无项目发行。）, @maxime_bucaille（Draper 风投投资人个人号，无项目发行或可参与入口。）, @miningchamp（PoW矿池聚合分析平台，非打新项目，属基础设施。）, @DeVinci__Bot（Elysium上的规则化喊单机器人，非项目方，属工具号。）, @BreathOfEstova（已上线公测的像素MMORPG游戏，非打新。）, @crypto_ninjas（新闻资讯媒体号，仅科普CAS20标准，非发射台。）, @playcambria（$RSGP已发币上线，老项目，非极早期。）, @PuffinHubx（ICP上已发币的meme+游戏生态，非极早期打新。）, @rwaperp（RWA永续合约交易平台，已进入reduce-only模式，非打新。）, @Payward（Kraken母公司，成熟金融基础设施，非打新。）, @unvault（NFT市场及First Class Frenchies预铸已上线，非极早期新项目。）, @LayerZero_Labs（LayerZero官方号，成熟基础设施，非打新。）, @caleb_banister（LayerZero 联合创始人个人号，非新项目官号，无打新可参与动作）, @arilitan（前 LayerZero COO 个人号，闲聊为主，无官号预告）, @amiasmg（QED 投资人个人号，Fintech 评论，非项目官号预告）, @qivaliseu（欧洲银行背景欧元稳定币，已发白皮书且成熟，非极早期可参与打新）, @QEDInvestors（QED 风投机构官号，Fintech 行业内容，无打新）, @Bakxys（LayerZero CBO 个人号，宣传 ATLAS 已上线，非新项目打新）, @blakecduncan（Alchemy 工程师个人号，技术/政策讨论，无项目预告）, @LoopScale（成熟链上借贷协议，已有产品与空投，非极早期新项目）, @HalseyHuth（Moonpay/Paybox 从业者个人号，AI 评论为主，非项目官号预告）, @PayBox（面向 AI Agent 的钱包产品已上线多端，成熟产品非极早期打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2889)：ufNext=2116, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
