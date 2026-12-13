# RESULT R2902

- 时间：2026-12-13 13:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 37.373 -> 37.218 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2766 -> 2816 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=104 nonNft=95 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=443, bytes=2991945)

## 新收录 (2 张)

- methmarkets｜mETH｜@mETHmarkets｜台子/Meme｜focus:false｜links.x=https://x.com/mETHmarkets｜Solana 上以 ETH 计价的 meme 发射台，官号 8 天新，First to Bond 活动进行中，极早期可参与，入台子/Meme
- scarabmeme｜屎壳郎 Scarab｜@ScarabMeme｜台子/Meme｜focus:false｜links.x=https://x.com/ScarabMeme｜BSC meme 发射台+每秒做市回购通缩，官号 8 天新，Flap 审计，113 币在台，极早期可参与，并有搬家预告

## 观察 / 拒绝

- watch (0): 无
- reject (32): @DavidPlakon（个人号，warpdotdev 产品经理，非打新项目）, @unlostmoney（资金找回托管服务，非打新/发射项目）, @Nico1_Fn（个人宏观/AI 评论 KOL 号，非打新项目）, @flrande（成分复杂个人号，生活/AI/宏观，非打新项目）, @NullableX（个人宏观/美联储评论 KOL 号，非打新项目）, @Vincentqt03（个人 FX/宏观交易博主，非打新项目）, @byrohanphilip（个人号，历史/数学研究演示，非打新项目）, @Gamearenahq（Celo 上的小游戏平台，已上线运营，游戏类不收）, @longbowlend（Robinhood Chain 借贷协议已上线运营，非极早期打新，且属基础设施类）, @0xHedgehood（Robinhood Chain 期权协议已上线并有iOS测试版，非极早期打新）, @BreathOfEstova（像素MMORPG游戏已公测上线，游戏类不收）, @RogueInfra（Zcash矿池已运营，挖矿基础设施类不收）, @IxsFinance（IXS已发币上线多年，RWA收益协议非极早期）, @crypto_ninjas（加密新闻媒体号，纯资讯解读不收）, @furtiveapp（Furtive已发币($FURTIVE)且主网beta已上线，非极早期）, @LayerZero_Labs（LayerZero Labs官方号，已成熟项目非打新）, @thenomadlabs（Nomad已发币($NOMAD)且产品已上线运营，非极早期）, @rooqtrade（Rooq已发币($ROOQ)且perp DEX已上线测试，非极早期）, @notesystems（Notes 结构化产品已在 Robinhood Chain 主网上线，非极早期打新，属已上线 DeFi 产品。）, @lumeotechnology（$LUMEO 合约已存在、功能持续迭代，代币已发行，非仍可参与的极早期打新。）, @caleb_banister（LayerZero 联创个人账号，无项目打新信息，属个人号。）, @TopazDex（2021 年老牌 ve(3,3) DEX，已长期运营，非极早期打新。）, @idlexnetwork（已披露 CA、GPU 算力网络属基础设施且代币已存在，非仍可参与的极早期打新。）, @arilitan（前 LayerZero COO 个人账号，几乎全为转推，无项目打新。）, @amiasmg（QED 投资人个人号，属 VC 个人，无项目打新信息。）, @BlockhashXYZ（RPC/开发者基础设施提供商，已运营服务，非极早期打新。）, @pantheonvaults（金库产品已运营约 6 个月并有质押收益，属已上线项目，非极早期打新。）, @QEDInvestors（QED 风险投资机构官号，属 VC 机构，无项目打新。）, @AbsurdbunnyABSB（已上线代币ABSB的新闻搬运+DBTC软文喊单号，非极早期可参与项目。）, @Payward（Kraken母公司成熟合规金融集团，非早期打新标的。）, @Bakxys（LayerZero CBO的个人账号，非项目发行官号。）, @DeVinci__Bot（已上线运行的规则化交易信号Bot，非极早期可参与打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2903)：ufNext=2816, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
