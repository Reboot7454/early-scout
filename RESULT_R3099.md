# RESULT R3099

- 时间：2026-12-17 16:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 141.47 -> 141.305 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 148 -> 198 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2920254)

## 新收录 (1 张)

- megacorpfun｜Megacorp｜@megacorpfun｜台子/Meme｜focus:false｜links.x=https://x.com/megacorpfun｜极早期发射台官号（tw=6、fwing=0），已发预告视频并上线 megacorp.fun，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (33): @Xara_fun（发射台已发币 $XARA 并毕业至 Meteora，属已上线项目，非极早期可参与。）, @vtoxyz（$VETO 已上线 Solana 并已做 DEX 推广，属已发币项目，非极早期。）, @smolemaru（个人艺术家/KOL号，非项目官号，且已有成熟代币与粉丝基础。）, @4rdiansyahh（Web3 KOL/内容创作者个人号，非项目官号。）, @EvilPanda（个人交易者/KOL号，分享LP与DCA观点，非项目官号。）, @MuseByMonday（艺术家个人号，Pharos 为艺术/叙事项目，非打新发射类。）, @MrYozou（个人KOL号，仅转发/看多他人代币，非项目官号。）, @TactordAgents（AI agent 资源协调基础设施，属基础设施类，按规则不收。）, @novariscrop（加密兑现法币的支付/兑换工具，属基础设施类，且已运营有交易量。）, @near_intents（NEAR官方跨链意图协议，已成熟集成多钱包，非极早期可参与项目。）, @perptools（PERPTools已正式上线且处于Season 2积分运营，非极早期项目。）, @crypto_ninjas（加密新闻与研究媒体，非项目官号且无早期参与入口。）, @ShieldedLabs（独立Zcash研发组织，非代币发射或可参与的极早期项目。）, @extendedapp（Extended已发XTEN代币并运行回购与质押，属成熟项目。）, @XRPDemons（XRPL NFT合集且账号多为推广其他项目，非极早期发射项目。）, @pacifica_fi（Pacifica已在Arbitrum正式上线永续交易，非极早期。）, @OndoPerps（Ondo Perps已运行至Season 2并累计大额交易，非极早期。）, @dYdX（dYdX为成熟去中心化衍生品协议治理号，无早期参与窗口。）, @edgeX_exchange（edgeX已正式运营并有代币空投与跟单功能，非极早期。）, @tradeparagon（Paragon 已在 Hyperliquid 上线多个行情市场并halt结算，属成熟perp平台而非极早期可参与打新。）, @popdex_（PopDEX 已运行三个月、$120M 持仓量与 $2M 分红，属成熟 perp DEX，不满足极早期条件。）, @risextrade（RISEx 由 Galaxy 投资、2023 年成立，已上线上百个股指与股票合成 perp，属成熟平台。）, @PhoenixTrade（Phoenix 自 2023 年起在 Solana 运营 perp 交易所，已上线 100+ 标的，属成熟项目。）, @bulktrade（BULK 自 2024 年起运营多市场 perp 交易所，已有 OLP 流动性计划，属成熟平台。）, @DecibelTrade（Decibel 在 Aptos 上累计成交 $10B 且支持多抵押借贷，属成熟 perp 平台。）, @Poly_Perps（Polymarket Perps 已实盘上线多类资产 perp，属 Polymarket 成熟产品线，非极早期。）, @QFEX（QFEX 自 2025 年起提供 24/7 股票与大宗 perp 交易并已发放返利，属成熟平台。）, @Canborsa_DEX（Canborsa 2021 年成立、Canton 生态 perp DEX，累计 $100M 成交，属成熟老项目。）, @MonacoTrading（Monaco 已累计 $100M 交易量并开放文档与社群，属已上线平台的新功能介绍，非早期。）, @ekidenfi（Ekiden 已在 Canton 上线运营的机构级永续 DEX，V2 已开始交易、体量与官号成熟，非极早期可参与项目。）, @Hertzflow_xyz（HertzFlow 主网已上线、测试网正在关停、三季活动结束，属成熟项目而非极早期可参与打新。）, @basedjhay（个人 KOL/交易员账号（Jethro Lormarks），以买币喊单和返佣链接为主，非项目官方号。）, @MeMeMan_okx（OKX 达人个人号，内容为 XLayer/TapeOut 生态评论与合规长文，无自有项目发行或极早期参与入口。）
- 404/失效 (1): @GIWA_by_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3100)：ufNext=198, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
