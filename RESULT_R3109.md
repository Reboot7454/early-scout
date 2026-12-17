# RESULT R3109

- 时间：2026-12-17 22:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 139.562 -> 139.402 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 648 -> 698 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2923131)

## 新收录 (3 张)

- signodefi｜Signo｜@signodefi｜打新｜focus:false｜links.x=https://x.com/signodefi｜这是极早期 crypto agents 项目的官方账号，仅 2 条推文、21 个粉丝，自己报告获得 Colosseum 冠军，并预告 Big news coming #soon；目前仍处于早期，仍可参与
- tabularun｜Tabula｜@tabularun｜打新｜focus:false｜links.x=https://x.com/tabularun｜官号极早期且已发预告视频，$TBLA 刚上线仍可参与，属 Robinhood Chain 生态打新。
- tryvalos｜Valos｜@Tryvalos｜Elysium 生态｜focus:false｜links.x=https://x.com/Tryvalos｜官号 12-17 新建仅 14 粉，Elysium 钱包 Android 版已上线且 $VLS 刚发射、仍处极早期可参与。

## 观察 / 拒绝

- watch (3): @whalynxyz（官号零推文，仅 bio 描述 Robinhood Chain 链上分析，无任何预告或可参与动作。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号，Elysium 测试网部署并参加 Precompiles Hackathon，仍可参与。）, @Hansaonelysium（账号新建但零推文、零简介、零官网，官号自己尚未发声也无任何预告，按规则列观察暂不建卡。）
- reject (28): @DmiCota_（这是 AI 赚钱内容类 KOL 的个人号，仅担任 @Kogentic_AI 的营销负责人，并非任何打新项目自己的官方 Twitter 账号）, @axusdao（这是 2022 年成立的社区或 alpha 群，仅转发合作项目的白名单与抽奖活动，并非该账号自身的新项目）, @DROPALPHAA（该账号的原创推文数为 0，全部内容是转推，没有由官方账号自己发布的预告，属于搬运转发的聚合账号，并不是项目官方账号）, @RiolaAdri58499（这是中文个人账号，内容为生活动态与红包视频，并非项目官方账号）, @StaxenAI（这虽然是一个极新的官方账号（2026-12-14 创建），但 $STXN 已经发币上线，并按小时轮次向持币者发放 NVDA，属于已经发币上线的项目）, @vtoxyz（$VETO 已经在 Solana 上线流通，并被 DEX Screener 推广，属于已经发币上线的项目，不予收录）, @coinanalyst（这是 2014 年的老账号，0 条推文且没有简介，没有任何项目信息）, @PiterMOOON（这是 SKYNET meme 代币的持币者个人账号，代币早已上线，并已在 Jupiter 验证，不是新项目）, @babble_by_bryan（这是个人创作者或投资人账号，0 条推文，不属于加密打新项目）, @perptools（已上线运行的 perp DEX，非极早期项目。）, @pandorfsol（个人开发者号，内容为 GIWA 测试网交互记录，非项目官号。）, @arxoninfra（隐私 L1 链已运行并挖矿，属已上线老项目。）, @Poorboyai（已发币并运营 LaunchPad/质押的成熟 AI meme 项目。）, @crypto_ninjas（新闻研究媒体号，非项目官号。）, @Heft_official（已发币 $HEFT 并开放 mint 与流动性募集，非极早期。）, @Chidi_Onchain（KOL 分析号，内容为 TRON 生态科普，非项目官号。）, @extendedapp（已上线成熟永续 DEX，$XTEN 早已流通并执行回购销毁，属老项目非极早期。）, @pacifica_fi（已在 Arbitrum 上线成熟永续平台，35K 粉并持续做活动，非极早期。）, @OndoPerps（Ondo 体系下已上线的股票/商品永续产品，Season 已进行至第二季，非极早期。）, @dYdX（老牌成熟协议，早已发币并治理运行，不在极早期打新范围。）, @edgeX_exchange（成熟永续交易所，已完成 $EDGE 空投并持续办活动，非极早期。）, @tradeparagon（Hyperliquid 上 RWA/利率永续已多市场上线并运行，非极早期。）, @popdex_（已运行三个月的永续 DEX，持仓量超 1.2 亿美元，非极早期。）, @risextrade（RISEx 已上线多市场并持续空投积分，背后 Galaxy 支持，非极早期。）, @PhoenixTrade（Solana 上已上线的成熟永续合约 DEX，非极早期新项目，不符合新收录门槛。）, @bulktrade（BULK 为已上线的成熟永续合约交易所，非极早期仍可参与项目。）, @DecibelTrade（Decibel 为 Aptos 上已上线的成熟全链交易所，交易量已达百亿美元，非极早期。）, @Poly_Perps（Polymarket Perps 为已上线的成熟产品线，非极早期仍可参与项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3110)：ufNext=698, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
