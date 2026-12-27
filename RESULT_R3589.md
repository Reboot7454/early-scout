# RESULT R3589

- 时间：2026-12-28 01:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.455 -> 112.454 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2829 -> 2879 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=400, bytes=2979470)

## 新收录 (2 张)

- dynolang｜Dyno｜@dynolang｜打新｜focus:false｜links.x=https://x.com/dynolang｜官号 2 条推文、3 天前新建、fwing 仅 2，独立官网明确项目定位并附演示图文，极早期仍在开源阶段
- emberlaunchbot｜Emberlaunchpad｜@Emberlaunchbot｜台子/Meme｜focus:false｜links.x=https://x.com/Emberlaunchbot｜XRPL 上 Telegram 内一键发币的极早期发射台（2026-12-19 建号、14 粉），仍可参与。

## 观察 / 拒绝

- watch (2): @Ember_CRO（项目 2024 年已发 EMBR，但 12-25 新开 EmberChain 公开测试网可挖 ASH（至 2027-01-01），暂列观察看是否出主网/空投规则）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态模块化代币发射台官号，关注 62 极早期，测试网已全开可用 DOGE 建币交易，仍可参与）
- reject (30): @limelight_alp（Web3 教育/贡献者社区号，近期仅节日问候与产品测试合作，无自有发行或打新动作）, @Beebs1S（个人艺术/meme 创作者账号，非项目官方号，无任何发行或打新信息）, @yalamega（个人 collab 经理/KOL，转发他人项目抽奖白名单，非项目官方号）, @merijncrypto（个人交易者 KOL，只在喊已存在的 $instar，无官方项目或极早期发行）, @0xArkane（X 增长/内容运营 KOL，11.6 万推文，与加密打新无关）, @Lies88888（中文长文研究/评论型 KOL，6.7 万推文，评论他人项目而非自方发行）, @ordrtrade（Solana 订单簿协议官方号，但 $ORDR 已上线流通、产品在 Titan 运行，属已发币上线项目）, @kemkhoa（个人创始人账号而非项目官号，bio 直接挂 pump 代币，不在收录范围）, @Rhoneus（个人娱乐/时评刷推账号，2.3 万推文，无任何项目或发行信息）, @QuotronStr（$QWO 已在 Ink 上线并持续回购销毁，属已发币上线，非早期打新）, @hypurrworld（免费 3D 社交世界游戏，无代币首发，按规则游戏不收）, @satflow（老牌 Ordinals 交易市场，借贷与 $QBT 分发均已上线，非早期）, @Hyperliquid_ES（西班牙语 Hyperliquid 社区资讯号，非项目官方推特）, @extendedapp（perp DEX 已上线且 XTEN 已分发并持续销毁，属已发币成熟项目）, @ord_net（Ordinals 聚合与拍卖平台已上线运营，非极早期首发项目）, @PlayMintXYZ（$PLAY 已发币上线并持续销毁，属游戏平台，按规则不收录）, @entropyIO（Hyperliquid 上 pre-IPO/预测市场已上线并有巨额融资与成交量，非早期）, @Ordinal_io（Ordinals 老牌交易市场，官号自 8 月起停更，非极早期可参与项目。）, @trygamma（Gamma 是比特币 Ordinals 老牌发行与交易平台，9 月后停更，非极早期。）, @Outcomexyz（Hyperliquid 上的成熟预测市场产品，用户与交易量庞大，非极早期。）, @612ceros（币安等交易所返佣 KOL，内容为 BTC 新闻科普，非项目官号。）, @Borsa_HL（Hyperliquid 前端终端已运行 24 周积分分发，属成熟产品而非早期打新。）, @asxn_r（ASXN 为 Hyperliquid 研究/验证机构媒体号，仅发数据报告，非项目官号。）, @HLglobal_（Hyperliquid 生态媒体/播客与活动号，非任何项目官方发行账号。）, @B33Fbanks（个人播客 HYPERMEAT 主持账号，内容为赞助与聊天，非项目官号。）, @NMTD8（个人 KOL 账号，为 Borsa 前端做宣传，非新项目官方推特。）, @lifofifo（个人号，长期推广已上线并持续运营的 Ordinals 平台 ◉RD/ord.net（dutch auction、合辑等既有功能），并非极早期可参与的新打新机会。）, @HyperliquidNews（Hyperliquid 生态资讯聚合新闻号，只播报数据与新闻，并非可参与的极早期项目。）, @CreatorBitcoin（Planets 老项目创作者的个人号，推广已有 Ordinal app 的 DM 内测访问，并非极早期新打新机会。）, @xulian_hl（Hyperliquid 核心贡献者个人号，只发生态新闻、IPO 与线下活动通知，不是可参与的新打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3590)：ufNext=2879, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
