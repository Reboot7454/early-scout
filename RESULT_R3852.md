# RESULT R3852

- 时间：2027-01-02 14:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 103.627 -> 103.604 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 394 -> 444 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2989400)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自宣 PRE-TGE 空投与 Season 1（120 万 $LCI）进行中、closed beta 可直接加入、TGE 定于 2027 Q1，代币未上线且仍在参与窗口，符合「官号自己的预告 + 极早期、仍可参与」两条。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期发射台，官号持续发布 token 创建/交易税/流动性锁定功能，仍可参与）, @Brokers_on_Ink（Ink 上 NFT 账户型 perps 项目，已上线 beta 且 NFT 已铸造，非新开盘，仅列观察）, @crypmatrx（自称 Builder 推广 A Network/NFT，官号多为印地语谜语式预热，无明确 mint 或可参与入口，列观察）
- reject (30): @RONIN_MASTERLES（官号已发行 $RONIN 并运行 Season 1/2 积分与 SOL 奖励兑换，属已上线运营的多链 Swap，非极早期可参与新盘。）, @KazzYuzaNFT（系 @Lurk_Labs 创始人个人 KOL 账号，内容为点评他人新盘的二手 alpha，不是项目官方号。）, @RebelAnts（Sherwood Rebels 已 6 秒 mint out，项目本身 2022 年即存在，无任何可参与额度。）, @XEvrenAksel（个人生活/科技评论账号，无项目、无代币、无打新信息。）, @KanghailinA（个人「用 AI 做电商」日常记录号，完全不含加密或打新内容。）, @0xOuyk（个人抽象/撸毛 KOL 号，发跑付与日常吐槽，非项目官方号。）, @louisregis（ProprXYZ 创始人个人号，产品已长期运营且已发币/有营收，非极早期打新。）, @PlayStonkville（$VILLE 已发币上线并公布 CA，且项目为 P2E 浏览器游戏，按规则游戏类不收。）, @tryPumpWalk（$PUMPWALK 代币已上线并公布 CA，机制为现实街道开胶囊的游戏化分发，非未开盘可参与新盘。）, @awgins（个人药剂师/药房高管生活号，与加密及打新完全无关。）, @nadoHQ（Nado 为 Kraken 团队在 Ink 上的现货/永续/借贷一体化交易所，自报 2026 年成交 1200 亿美元、13 万钱包，已成熟上线，不属于极早期未开盘项目。）, @Treggs6（Treggs 为个人号（Seedplex 相关），只发观点类推文，非项目官方账号，也没有任何可参与的早期发行。）, @sonsofsatoshi0（Sons of Satoshi 为比特币 ordinals 老项目，官号最近动态停在 2025 年中，无 mint/白名单/预售等任何可参与通道，不属极早期。）, @DogiDrc20（DOGI 是 2023 年 3 月铸造的 DRC20 老代币（1.1 万+ 持有人），早已发币上线，仅预告新 marketplace，不属于极早期未开盘项目。）, @tydrohq（Tydro 是基于 Aave 的 Ink 链借贷协议，已上线 Tydro v2 并接入 Kraken Pro、市场规模超 10 亿美元，属成熟基础设施，非早期打新。）, @amiasmg（Amias Moore Gerety 是 QED Investors 合伙人的个人号，仅转推行业内容，非项目官方推特，无任何可参与发行。）, @Ducatstable（Ducat 已于 2026-12-16 主网上线并运行奖励挖矿（存 BTC 借 UNIT 赚 DUCAT），代币与产品均已上线，属已发行运营项目而非未开盘早期。）, @QEDInvestors（QED Investors 是金融科技风投机构官号，只发行业报告与投资观点，不属任何项目的早期发行或可参与机会。）, @SuperSwapINK（SuperSwap 是 Ink 上的代币化股票/RWA 交易平台，官号近半年只转宏观新闻、产品已上线运营，无任何早期发行或仍可参与的预告。）, @Bakxys（LayerZero Labs 高管个人号，非项目官号，无打新预告）, @LayerZero_Labs（LayerZero 官方机构号，已发币老项目，非打新）, @blakecduncan（Alchemy 工程师个人号，谈基础设施与 AI agent，非项目官号）, @LoopScale（已上线借贷协议，老项目，非极早期打新）, @LibertySwapFi（PulseChain 上已发币 DEX，老项目且大量 meme 推广，非极早期）, @HalseyHuth（PayBox 团队成员个人号，非项目官号）, @PayBox（AI agent 钱包产品已上线多平台，成熟项目非极早期打新）, @kleffew94（在 bio 中自称 x402 共同作者及前 Coinbase AI GTM，属个人研究与从业者号，无项目官号，也无任何 mint、预售或代币发布动作，非打新标的。）, @caleb_banister（简介为 LayerZero Labs 联合创始人，属其个人账号，推文多为回帖与零散短句，无任何新项目预告或可参与的打新入口。）, @arilitan（bio 显示为前 LayerZero COO、前 The Athletic CPO 的个人号，原创推文仅 2 条，无项目官号公告与参与入口。）, @omniriskio（定位为 AI 加密风险情报工具（基础设施/数据类），推文均为断句式市场教学文案，2026-06 后已停更，无 mint、预售、白名单或官号预告，按基础设施条款不收。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3853)：ufNext=444, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
