# RESULT R2903

- 时间：2026-12-13 14:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 37.204 -> 37.047 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2816 -> 2866 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=88 nonNft=83 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=443, bytes=2992112)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @e4_xyz（极低更、极低关注的早期账号，但无官网、无项目定位，也没有任何可参与的预告，暂列观察。）
- reject (33): @holdspacemoon（自称 SafeMoon 重启的 BNB meme 代币，代币已上线多日并持续派息、销毁，不属于极早期。）, @merklebtc（Solana 比特币流动性层，$MERKLE 已发币并有实盘引擎与开源程序，已过极早期。）, @flrande（个人号，发布生活、AI 与宏观观点，不是项目官方账号。）, @NullableX（个人宏观与行情分析号，讨论 FED、Basel 3，非项目官号。）, @Vincentqt03（个人交易观点号，做美元、S&P 点位推演，非项目官方账号。）, @byrohanphilip（个人 AI 研究号，分享用模型做数学与史料考证的实验，非项目官方账号。）, @DavidPlakon（个人号，Warp 产品经理的日常推文，非项目官方账号。）, @Gamearenahq（Celo 上的小游戏平台已正式上线运营，属于已上线的游戏，并非打新项目。）, @zhaidf_（个人 LP 策略分享号，讲 Meteora 双币挂单经验，非项目官方账号。）, @PLENUM_NETWORK（手机挖矿App已上线运营，非极早期打新，属挖矿类老项目。）, @longbowlend（Robinhood Chain借贷协议已上线多市场，非极早期打新。）, @0xHedgehood（期权协议已上线Web与iOS测试，非极早期打新。）, @BreathOfEstova（像素MMORPG游戏已公测上线，游戏类不收。）, @IxsFinance（RWA收益协议已上线运营，非极早期打新。）, @crypto_ninjas（新闻资讯媒体号，纯CAS20标准解读，按规则不收。）, @furtiveapp（隐私交易App已主网上线并已发币$FURTIVE，非极早期。）, @thenomadlabs（AI Agent平台已上线运营并已发币$NOMAD，非极早期。）, @rooqtrade（隐私永续DEX已上线测试并已发币$ROOQ，非极早期。）, @notesystems（结构化票据产品已主网上线，非极早期打新。）, @lumeotechnology（已有代币CA且产品已上线运营，非极早期打新）, @newonpolsia（平台用户公告聚合号，非项目官号打新）, @TopazDex（老牌ve(3,3) DEX已上线多链运营，非极早期）, @idlexnetwork（GPU算力网络已发币上线运营，非极早期打新）, @flarememecoins（Flare生态数据分析/科普媒体号，非项目官号）, @NoosProtocol（AI Agent生态已发币上线运营，非极早期）, @AbsurdbunnyABSB（已发币老项目，内容为新闻搬运+软文推广）, @BlockhashXYZ（区块链基础设施RPC服务商，基础设施类不收）, @pantheonvaults（创作者指数金库已上线运营，非极早期打新）, @Payward（Kraken母公司大型金融集团，非极早期项目）, @DeVinci__Bot（代币喊单机器人工具，本身非打新项目且已运行多月，非极早期可参与发行。）, @SyGra_AI（AI技能/提示词市场已上线运行，属基础设施平台，非极早期打新。）, @GldstnOnChain（链上投资基金已上线多款产品并持续运行，非极早期未开盘打新。）, @useautonomo（x402发射台已发币$AUTONOMO并运行约45天，非极早期未开盘项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2904)：ufNext=2866, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
