# RESULT R2887

- 时间：2026-12-13 06:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 39.995 -> 39.833 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 13, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2016 -> 2066 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=65 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=438, bytes=2997019)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (26): @sagrawal（这是创始人个人号，Exotic 交易产品已经上线，没有代币发行或打新预告。）, @curious_mind21（这是投资、思考类个人号，只发布观点推文，没有项目官号，也没有打新预告。）, @remi_gai（这是 Inco 创始人个人号，宣传隐私治理技术合作，没有代币打新预告。）, @Esk3nder（这是 Archetype VC 合伙人个人号，仅发观点推文，没有项目打新。）, @maxime_bucaille（这是 Draper VC 投资人个人号，只发市场观点和年度总结，没有打新预告。）, @LongShortMatt（这是交易员个人号，只发 BTC 行情吐槽，没有项目或打新信息。）, @justinalick（这是交易员兼顾问的个人号，发布生活化推文，没有项目官号和打新预告。）, @0xKATYA（这是 Tempo 团队成员个人号，宣传稳定币支付业务，没有打新预告。）, @eCalmAlpha（这是用 NFT 作为门槛的带单群账号，只推荐交易 bot 和喊单，不是项目官号。）, @wolfqing（这是记录个人 AI 副业的个人号，发布 AI 绘图 prompt 和融资新闻，没有项目官号和打新预告。）, @miningchamp（PoW 矿池聚合与数据平台，属基础设施类，非代币打新项目，无参与入口。）, @BreathOfEstova（像素 MMORPG 链游，Public Alpha 已上线，游戏类不收且非极早期。）, @GuanacoFi（BCH 原生 DEX 已发币运营，v1.4 新增 Launchpad，非极早期项目。）, @crypto_ninjas（加密资讯研究媒体号，非项目方，无可参与的打新行为。）, @DeVinci__Bot（Elysium、Robinhood Chain 等链上的喊单机器人，非打新项目本身。）, @playcambria（浏览器 MMO 链游，$RSGP 已于十月上线，游戏类不收且非极早期。）, @NoosProtocol（AI Agent 结算层，NOOS 已发币运行并持续出块通胀，非极早期。）, @PuffinHubx（ICP 上 meme 币项目，PUFFIN 代币、NFT、市场与游戏均已上线，非极早期。）, @rwaperp（RWA 永续 DEX 已进入 reduce-only 模式，暂停入金与新开仓，无法参与。）, @Payward（Kraken 母公司，成熟金融集团，非极早期打新项目。）, @unvault（成熟NFT平台，当前为合作方NFT预mint，非极早期代币打新，不建卡。）, @flarememecoins（Flare meme币数据/科普号，非项目官号发射，不收录。）, @qivaliseu（银行主导的欧元稳定币项目，面向选定伙伴，非公开极早期打新。）, @Anchorage（老牌合规托管平台，非极早期项目，不收录。）, @RWA_xyz（RWA数据仪表盘/研究平台，非发射项目，不收录。）, @Quinvium（PoW网络已上线可挖可买，已发币，不属于极早期未开盘。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2888)：ufNext=2066, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
