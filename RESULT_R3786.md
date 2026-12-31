# RESULT R3786

- 时间：2027-01-01 05:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.082 -> 108.077 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 211 -> 261 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=396, bytes=3004224)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方推特，Pre-TGE 阶段：Season 1 空投仍可参与、封闭 beta 开放报名，符合极早期可参与两条门槛。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的极早期代币发射台，官方账号持续更新 GitHub 和交易对，仍在扩展，仍可参与）
- reject (32): @yalamega（社区经理/KOL 号，只做 GTD 抽奖与社区合作，非项目官号）, @xiaosu998（中文信息分享 KOL，非项目官号，无自有打新项目）, @0xMiuChu（$MICU 已发币上线 X Layer，属已上线 meme，非极早期未开盘项目）, @chaddu（实体高尔夫球场创业项目，非加密打新项目）, @L0STE_（Solana 生态个人开发者/研究者号，非项目官号，无打新预告）, @VivekOnChain（Web3 研究内容 KOL，非项目官号，无打新项目）, @Leanboysol（$LEANBOY 已在 Solana 上线并有 CA，属已发币项目，非极早期未开盘）, @getmoonstone（Pokémon 卡牌扫描工具，非加密打新项目，无代币/ mint）, @ashleywolf（开源社区个人号，非加密项目官号）, @collectible（天使投资人个人号，内容为 Pumpfun 喊单返佣，非项目官号）, @leftclickbuynft（成熟 NFT 艺术项目已运行到第 12 期免费领取并持续做二级销售，非极早期新盘。）, @Quotrons404（项目已在 Ink 上线并有 OpenSea 二级成交与 xStocks 奖励分发，早已发币上线。）, @Treggs6（个人号（Seedplex 团队成员），非项目官方推特。）, @amiasmg（QED 投资人个人号，非项目官方推特。）, @StarknetBro（Starknet 社群/表情号，非具体项目官号，也无新发行可参与。）, @cuboplus（萨尔瓦多比特币/Lightning 教育机构官号，非打新或发射类项目。）, @QEDInvestors（老牌 fintech 风投机构官号，非打新/发射项目。）, @bestinslotxyz（BRC20/BRC2.0 基建与 BISDEX 早已上线运营，属成熟基础设施老项目。）, @StarkMoustache（$STACHE 已于 10 月上线交易（合约已公布、175 持币、82 天），非极早期未开盘项目。）, @cubo_ai（这是萨尔瓦多 AI 教育/培训项目，没有代币发行或可参与的打新动作，因此不是打新标的）, @Kivotrade（$KIVO 已完成 bonding curve 毕业并上线交易，属于已发币上线项目）, @Bakxys（这是 LayerZero CBO 的个人号，不是项目官方号）, @Ducatstable（Ducat 主网已于 12-16 上线，并开放了存取，属于已经上线的成熟项目）, @LayerZero_Labs（这是 LayerZero 官方的财库信息账号，属于成熟项目，没有新发行或打新动作）, @MynerBtcMine（项目已发币上线 Raydium，宣传由交易所上线承诺和回购叙事组成，属于高风险资金盘式推广）, @blakecduncan（这是 Alchemy 工程师的个人号，不是项目官方号）, @sonsofsatoshi0（比特币 Ordinals 项目已经沉寂，最后一条推文在 06-02，不是当前的极早期项目）, @LoopScale（Loopscale 已上线并持续集成多个协议，属于成熟借贷协议，不是极早期打新项目）, @HalseyHuth（PayBox 创始人个人号，所做项目已上线半年、57 万用户，属已成熟产品，非极早期可参与打新。）, @PayBox（官号自报已上线 100 天、57.5 万用户，多端可下载，属已发布产品而非极早期未开盘项目。）, @kleffew94（个人号（x402 合著者、前 Coinbase），内容为观点与转发，无任何项目官号预告或可参与机会。）, @caleb_banister（LayerZero Labs 联合创始人个人号，仅零星发言与转推，无任何新项目官号预告或参与入口。）
- 404/失效 (2): @Santa999, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3787)：ufNext=261, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
