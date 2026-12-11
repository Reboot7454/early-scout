# RESULT R2838

- 时间：2026-12-12 05:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 4、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 8.567 -> 8.425 | spendUsdEst≈0.1320
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2683 -> 2733 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=3097496)

## 新收录 (1 张)

- useguise｜Guise｜@useguise｜台子/Meme｜focus:false｜links.x=https://x.com/useguise｜官号极新（12-07 建号、22 推），已发 Coming soon 预告，$GUISE 代币待发、仍可参与

## 观察 / 拒绝

- watch (3): @foryoustd（艺术家号转发他方 Amadeus 免费 mint，非该项目官方号，先观察）, @Rzndao（抽奖/合作聚合号，多为转述他人 Robinhood Chain 免费 mint，非项目官方）, @ZeroKnownHQ（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 Robinhood Chain 上的极早期官方账号，自助 API 已经开放，而且自建代币工厂即将推出首个代币 $ZKN v2，仍可参与）
- reject (30): @X0nderi（个人研究者号，点评他人 AI 项目，非项目官方号）, @BarmanPalak（个人吐槽/评论号，无自营极早期项目）, @0xcastle_chain（安全审计个人号，属基础设施/服务，非打新项目）, @kaleb0147（个人 Space 主持号，几乎全转推，无自营项目）, @S0nny_CrOckett（Ordinals 收藏家个人号，晒单点评，非项目方）, @BagelJean7（个人社区运营号，现职 Variational，非极早期打新）, @0xDannyHype（营销机构个人号，讨论行情与大新闻，非极早期项目）, @BreathOfEstova（Monad 上像素 MMORPG 游戏，公开 Alpha 已上线，属游戏非打新，规则不收。）, @RogueInfra（Zcash 矿池基础设施已运营，非极早期代币发行，不收。）, @trnchfun（Robinhood Chain/Elysium 交易终端产品，已上线工具，非代币打新，不收。）, @QMSNetwork（抗量子 L1 公链，测试网已上线，属基础设施非代币打新，不收。）, @KlieoAgent（代币安全检测 Agent 工具，属基础设施/工具非代币打新，不收。）, @TheMiningGuySA（南非实体采矿业个人从业者账号，与加密打新无关，不收。）, @RONIN_GASHIRA（$RONIN 代币及生态已上线运营，有燃烧与审计，属老项目，不收。）, @caleb_banister（LayerZero 联创个人账号，个人号不收。）, @arilitan（个人账号，前 LayerZero COO，非项目发行，不收。）, @Dogepay_DRC20（$DPAY 为 Doge 上 DRC-20 老代币，已上线交易，属老项目不收。）, @amiasmg（这是 QED 合伙人的个人账号，并非项目官方账号，也没有任何可参与的打新入口）, @QEDInvestors（老牌 fintech 风投机构官方账号，讨论行业报告，没有加密打新项目）, @Bakxys（LayerZero 的 CBO 个人账号，仅转发推文和发布 ATLAS 新闻；该项目已成熟并发行过代币，不属于打新范围）, @LayerZero_Labs（LayerZero 属于已发行 ZRO 的成熟项目，官方账号仅发布增持公告，不属于极早期项目）, @blakecduncan（Alchemy 工程师的个人账号，讨论后量子签名和监管，并非项目官方进行的打新）, @LoopScale（Solana 上的借贷协议已经运营多年并发行过代币，不属于极早期，也没有打新窗口）, @HalseyHuth（PayBox 团队成员的个人账号，发布 AI Agent 观点，并非项目官方进行的打新）, @PayBox（面向 AI Agent 的钱包产品已经上架 iOS、安卓和桌面端并正常运营，不属于极早期项目，也没有打新入口）, @flarememecoins（这是 Flare 生态 meme 币的查询与资讯解读账号，性质接近媒体，并不是项目官方发起的打新）, @newonpolsia（平台账号，仅播报用户在Polsia上创建的多语种小生意，非加密项目官号也无任何mint/发币预告。）, @omniriskio（AI加密风险情报工具，推文全是市场哲学观点，无代币发行/mint/预售信号，属基础设施。）, @USDDecentralize（USDD成熟超额抵押稳定币，TVL数十亿且已上线运营多年，属老项目上线后，非极早期。）, @ryanzarick（LayerZero CTO个人账号，谈Zero/ATLAS/后量子路线，属个人号而非项目独立官号，且项目已上线。）
- 404/失效 (2): @Kaleb, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2839)：ufNext=2733, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
