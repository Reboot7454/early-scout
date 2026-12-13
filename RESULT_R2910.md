# RESULT R2910

- 时间：2026-12-13 17:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 36.621 -> 36.46 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 49 -> 99 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=98 nonNft=84 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2914841)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @JetJadeja（个人号，tiny.xyz 已上线交易产品，非打新）, @HoodRichies（NFT 收藏/转推号，无自有打新）, @TelcoinTAO（老项目协会运营号，无新打新）, @odetteonchain（期权交易产品已上线，非打新）, @sadbryce（Turnkey 联创个人号，基础设施非打新）, @swunicorn（个人号，AI 产品与打新无关）, @tj_littlejohn（个人号闲聊，无项目预告）, @ryanli（SurfAI/Logits 个人号，AI 非打新）, @shan3v（个人号，AI/模拟器项目非打新）, @LordWarship（个人号，无项目预告）, @pennywhaleio（已发币上线279天，属老项目，非极早期打新）, @longbowlend（Robinhood Chain借贷协议，已上线运营，非极早期打新）, @RogueInfra（Zcash矿池运营号，非打新项目）, @crypto_ninjas（新闻媒体号，纯CAS20标准科普解读，按规则不收）, @caleb_banister（LayerZero联创个人号，个人号不收）, @BitMask_App（RGB钱包已上线，GOAT mint已结束，非极早期可参与）, @DiscoveryAlert（股票矿业资讯订阅服务，非加密打新，股票类不收）, @0xHedgehood（已上线期权协议，非极早期打新）, @arilitan（个人号，前LayerZero高管，非项目官号）, @RGB_Bitcoin（RGB协议资讯聚合号，非具体打新项目发行）, @rooqtrade（官号已在 Pons 发行 $ROOQ 并开放交易，参与窗口已过，不属极早期可参与。）, @amiasmg（QED 投资合伙人个人号，非项目官号，无打新标的。）, @perps（关于 Solana 永续的内容/聚合号，非可参与早期项目官号。）, @QEDInvestors（老牌风投机构官号，非打新项目，不满足极早期可参与。）, @pantheonvaults（已运营约6个月的创作者金库协议，代币与收益已在运行，非极早期。）, @Bakxys（LayerZero Labs CBO 个人账号，非项目官号。）, @Payward（Kraken 母公司成熟金融集团官号，非极早期可参与打新。）, @BlowFlyHQ（已运营的 NFT/游戏社区，做联名而非代币首发，非早期打新。）, @LayerZero_Labs（LayerZero 官方成熟项目，$ZRO 已发行，非极早期可参与打新。）, @blakecduncan（Alchemy 工程师个人号，非项目官号，无打新标的。）, @AbsurdbunnyABSB（新闻搬运+代币喊单的媒体/KOL号，$ABSB已发合约上线，非极早期，不收。）, @cmnetwork112（运营中的移动云挖矿App，需0.5U付费KYC，'coming soon'仅为功能营销，非极早期打新，不收。）, @LoopScale（Solana成熟链上借贷协议，已上线运营并有安全事件，非极早期新项目，不收。）, @HalseyHuth（个人建造者账号，发布AI/agent观点为主，非项目官号且无打新预告，不收。）
- 404/失效 (2): @Authorize, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2911)：ufNext=99, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
