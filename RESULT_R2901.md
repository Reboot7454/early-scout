# RESULT R2901

- 时间：2026-12-13 13:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 37.544 -> 37.385 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2716 -> 2766 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=86 nonNft=78 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=442, bytes=2991757)

## 新收录 (1 张)

- bitcultseason｜BC Core｜@bitcultseason｜挖矿｜focus:false｜links.x=https://x.com/bitcultseason｜官号极早期(11-30建)且持续发布$BC挖矿合约与免费faucet预告，仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (33): @byrohanphilip（个人研究号，非加密打新项目）, @claudeligula（AI调侃个人号，无真实项目与代币）, @DarkAgent4584（Agent工具/注册表项目，非打新发射，无代币预售）, @unlostmoney（资金找回服务，非打新项目）, @Nico1_Fn（宏观交易个人号，非项目）, @flrande（个人生活/宏观号，非项目）, @NullableX（宏观金融分析个人号，非打新）, @Vincentqt03（FX/宏观个人号，非项目）, @ScarabMeme（已发币上线并有成交的meme发射台，非极早期未开盘）, @longbowlend（已上线 Robinhood Chain 借贷协议，非极早期打新，按规则不收。）, @0xHedgehood（代币化股票借贷与期权协议已上线，老项目且非极早期打新。）, @BreathOfEstova（像素 MMORPG 游戏，Public Alpha 已上线，按规则游戏不收。）, @IxsFinance（RWA 收益与代币化基金协议已上线，老项目非极早期打新。）, @crypto_ninjas（加密新闻研究媒体，仅解读 CAS20 等标准，按规则媒体号不收。）, @furtiveapp（$FURTIVE 已发币并上线主网 beta，属已上线项目，按规则不收。）, @RogueInfra（Zcash 矿池基础设施，按规则基础设施与挖矿服务号不收。）, @thenomadlabs（AI agent 跨应用基础设施，产品已上线且非打新，按规则不收。）, @rooqtrade（$ROOQ 已发币且处于测试网与测试者阶段，非未开盘极早期打新。）, @notesystems（结构化 notes 产品已上线 Robinhood Chain 主网，非极早期打新。）, @lumeotechnology（已有 $LUMEO 代币并上线产品，属于已发币上线项目，非极早期仍可参与的打新标的）, @TopazDex（2021 年创建的老牌 ve(3,3) 多链 DEX，已长期运营，非极早期打新项目）, @idlexnetwork（GPU 供应网络基础设施，已发币上线，属于基础设施类，非极早期打新标的）, @newonpolsia（平台自动播报新用户上线的信息流账号，并非具体极早期打新项目官号）, @AbsurdbunnyABSB（2019 年老 meme 币项目，已有 $ABSB 合约，内容多为新闻搬运并夹带其他币种喊单）, @NoosProtocol（已上线主网与代币排放的 AI Agent 结算层，项目成熟且已发币，非极早期）, @flarememecoins（Flare 生态 meme 币数据核查/资讯工具，属于分析型基础设施，非打新项目）, @BlockhashXYZ（区块链开发者平台/RPC 基础设施服务商，属基础设施类，非打新标的）, @pantheonvaults（已运营约 6 个月的代币化创作者指数金库，产品与代币均上线，非极早期）, @Payward（Kraken 母公司，2013 年即成立的老牌金融集团，非早期打新项目）, @DeVinci__Bot（交易信号机器人已上线并持续运行，无新项目铸造或预售参与窗口。）, @SyGra_AI（AI技能市场已上线并有合作与挑战活动，属已运行基础设施，无新铸造窗口。）, @GldstnOnChain（链上投资公司已有gHOOD3x/gUSDG等产品与代币上线，seat mint属已运行体系，非极早期新发行。）, @useautonomo（x402发射台及目录已上线，$AUTONOMO已发币且奖励线性解锁，非极早期参与窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2902)：ufNext=2766, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
