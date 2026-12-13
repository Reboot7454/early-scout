# RESULT R2904

- 时间：2026-12-13 14:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 37.644 -> 37.492 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2866 -> 2916 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=99 nonNft=88 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=34 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=412, bytes=2932500)

## 新收录 (3 张)

- statoneth｜STATUS｜@statoneth｜打新｜focus:false｜links.x=https://x.com/statoneth｜极早期官号（tw=2）已发币上线并公布CA，属可参与打新
- merklebtc｜Merkle｜@merklebtc｜打新｜focus:false｜links.x=https://x.com/merklebtc｜极早期官号，Solana上BTC流动性层，mint程序已上线可参与
- ringzdotfun｜RingZ｜@ringzdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/ringzdotfun｜官号明确预告明日开放发射，极早期发射台仍可参与。

## 观察 / 拒绝

- watch (2): @e4_xyz（极早期官号但仅泛泛预热，无明确项目定位与可参与动作）, @e4_xyz（官号仅发情绪贴无明确项目预告，暂列观察。）
- reject (50): @NullableX（宏观财经KOL个人号，非项目官号）, @Vincentqt03（外汇宏观个人KOL，非项目官号）, @byrohanphilip（个人研究号，非加密打新项目）, @DavidPlakon（个人产品经理号，非项目官号）, @holdspacemoon（已发币上线并运行多日，非极早期可参与）, @Gamearenahq（游戏项目已上线运营，游戏类不收）, @zhaidf_（个人LP交易分享号，非项目官号）, @NullableX（个人宏观分析KOL号，非项目官号。）, @Vincentqt03（个人交易分析KOL，非项目官号。）, @byrohanphilip（个人研究者号，非加密项目官号。）, @DavidPlakon（个人产品经理号，非加密打新项目。）, @holdspacemoon（$SPACEMOON已发币上线并运行48小时以上，非极早期。）, @Gamearenahq（游戏项目已上线运营，游戏类不收。）, @zhaidf_（个人LP交易分享号，非项目官号。）, @PLENUM_NETWORK（手机挖矿App已上线运营，非打新项目。）, @longbowlend（借贷协议已上线运营，非极早期打新。）, @BreathOfEstova（MMORPG游戏已公测上线，游戏类不收。）, @BitMask_App（钱包基础设施已成熟运营，GOAT mint已结束，非极早期。）, @crypto_ninjas（新闻媒体号，非项目官号。）, @LayerZero_Labs（LayerZero官方机构号，非极早期打新项目。）, @PPRGBthereal（$PPRGB自2023年已存在并在Signet运行，非极早期。）, @FlickFeedFun（产品已上线并已发币，非极早期打新。）, @0xHedgehood（期权协议已上线运营，非极早期打新。）, @RGB_Bitcoin（RGB协议官方信息号，非打新项目。）, @furtiveapp（$FURTIVE已发币并主网beta运行，非极早期。）, @caleb_banister（LayerZero联创个人号，非项目官号。）, @GldstnOnChain（基金产品已发币并运行，非极早期打新。）, @arilitan（个人号，非项目官号。）, @rooqtrade（$ROOQ已发币并测试运行，非极早期。）, @amiasmg（投资人个人号，非项目官号。）, @Payward（Kraken母公司成熟机构号，非极早期打新。）, @lumeotechnology（$LUMEO已发币并产品上线，非极早期。）, @QEDInvestors（风投机构号，非项目官号。）, @idlexnetwork（$IDLEX已发币并GPU网络运行，非极早期。）, @Bakxys（LayerZero高管个人号，非项目官号。）, @AbsurdbunnyABSB（$ABSB已发币，且内容为新闻搬运+软文推广，非极早期官号预告。）, @blakecduncan（Alchemy工程师个人号，非项目官号。）, @furtiveapp（Robinhood Chain 隐私交易应用，$FURTIVE 已发币且主网 beta 上线。）, @caleb_banister（LayerZero 联创个人账号，非项目官号。）, @GldstnOnChain（Robinhood Chain 链上基金，gHOOD3x 等多代币已发行交易。）, @arilitan（前 LayerZero COO 个人账号，无项目信息。）, @rooqtrade（Robinhood Chain 隐私永续 DEX，$ROOQ 已发币上线。）, @amiasmg（QED Investors 合伙人个人账号，非项目官号。）, @Payward（Kraken 母公司，成熟金融基础设施企业，非极早期。）, @lumeotechnology（Robinhood Chain 品牌工具，$LUMEO 已发币上线。）, @QEDInvestors（QED 风投机构官号，非项目方。）, @idlexnetwork（GPU DePIN 基础设施且代币已上线运行，属已发币项目非早期打新）, @Bakxys（LayerZero CBO 个人号，非项目官方发行号）, @AbsurdbunnyABSB（代币已发行并以快讯软文带单引流，属已上线老项目）, @blakecduncan（Alchemy 开发者个人号，讨论技术话题非项目发行）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2905)：ufNext=2916, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
