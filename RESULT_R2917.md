# RESULT R2917

- 时间：2026-12-13 21:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 35.388 -> 35.239 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 15, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 399 -> 449 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=395, bytes=2867310)

## 新收录 (3 张)

- try-folio｜Folio｜@try_folio｜台子/Meme｜focus:false｜links.x=https://x.com/try_folio｜项目官方号+独立站，私测waitlist开放仍可参与，属极早期项目
- hermes-agg｜Hermes｜@Hermes_agg｜台子/Meme｜focus:false｜links.x=https://x.com/Hermes_agg｜官号明确预告主网于 12-14 14:00 UTC 上线，项目极早期且现在即可准备参与。
- smug-hippos｜Smug Hippos｜@SMUG_HIPPOS｜打新｜focus:false｜links.x=https://x.com/SMUG_HIPPOS｜官号自行发布「Coming soon」预告像素 NFT 系列且官网已上线，处极早期仍可参与。

## 观察 / 拒绝

- watch (3): @JetJadeja（创始人个人号为 tiny.xyz 极早期 beta 造势、仍可 DM 加入，但非项目官号，列观察）, @RogueInfra（确有官号且 ZEC 矿池在运营、启动优惠仍在，但只是矿池服务，无代币或发行事件。）, @attesta_（极早期 GPU 计算验证基础设施官号，仍处于设计阶段，无代币或可参与的发行入口。）
- reject (26): @dquinton__（个人KOL闲聊晒图号，无项目方官号身份与任何打新/开盘动作）, @Hassan_NY（Coinbase新加坡员工个人号，无自有新项目与打新预告）, @0xTaker（个人做市/顾问号，所提Metric已公开上线，非早期可参与打新）, @deLeyritzluc（投资人/基金个人号，讨论为主，无早期项目官方预告）, @CocoraEth（Offchain/Arbitrum 员工个人号，站台评论为主，非独立早期项目官号）, @BackPropTrader（OpenGradient/DreamFort 团队个人号，产品已上线且属AI基础设施，个人号不收）, @HoodRichies（社区/KOL 转发抽奖号，为他人NFT站台，非项目官方账号）, @runmothai（隐私AI项目官号，$MOTH 代币合约已上线，属已发币基础设施项目）, @USDDecentralize（USDD 是已上线多年的成熟超额抵押稳定币，目前只在做收益活动，不属于极早期可参与的发行。）, @Tomooze_（官号没有任何一条原创推文，只转发；bio 指向链游 The Crypt，游戏类不收。）, @crypto_ninjas（纯新闻媒体号，CAS20 等只是新闻科普解读，按规则不收。）, @studwud（官号预告的是链游 The Crypt，属游戏类且无 mint、无时间、无入口，按规则不收。）, @Stillslats（Base 上的股票抵押借贷应用已上线运营、有真实用户，无代币发行或未开盘环节。）, @zolva（日语个人生活号，内容为游戏与日常，与加密打新无关。）, @newonpolsia（该账号是播报平台新应用的机器人账号，不属于极早期可参与的打新项目。）, @drjingle（个人 KOL 号，内容为 Ordinals/BTC 评论与怀旧闲聊，无项目发行。）, @zecnero_org（主网已于 12-13 上线并开始出块挖矿，属已发币上线，不再是极早期打新。）, @StaxFinance（$STAX 已上线 Bitget Wallet 并完成空投发放，属已发币上线项目。）, @AbsurdbunnyABSB（已发币 meme 号，主体为行情新闻搬运与 DBTC/ABSP-01 喊单，非极早期打新。）, @elyt（个人艺术家账号，内容为画展与创作，与加密打新无关。）, @NoosProtocol（NOOS 已发币并持续按周期排放，属已上线运行项目，非极早期打新。）, @ordinaleggs（2023 年起的 Ordinals 老项目，合集均已售罄，无新发行。）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，老项目且无新发行预告。）, @fantasyfunded（Prop firm 已公开上线并售卖账户，属已上线交易平台，非加密打新。）, @CapitalMintMkt（迪拜自营交易 prop firm，只宣传 Mint Direct 出资账户、扑克赛与招聘，无代币、无 mint、无预售，非极早期打新项目）, @PerpsElite（已上线运营的合约自营交易 prop firm，官号仅 1 条推文宣传买账户，无代币、无 mint、无预售，不属极早期打新）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2918)：ufNext=449, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
