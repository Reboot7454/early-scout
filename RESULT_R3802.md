# RESULT R3802

- 时间：2027-01-01 13:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 107.701 -> 107.676 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1011 -> 1061 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2996341)

## 新收录 (1 张)

- cocoroshibacoin｜CocoroShiba｜@CocoroShibaCoin｜台子/Meme｜focus:false｜links.x=https://x.com/CocoroShibaCoin｜BNB Chain新meme，官号称0%税公平发射、Swap页已上线并可经PancakeSwap参与，处极早期仍可参与。

## 观察 / 拒绝

- watch (5): @conesdotfun（极早期官号但0推文、无任何预告或官网，无法确认项目）, @lean（官号0推文、无简介无官网，仅KW_TierA标签，暂无任何开盘或项目线索，先列观察。）, @Treggs6（个人KOL号，推文讨论Launch to Seed发行模式并提及@Gableguardians，但非项目官号且无可参与入口。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号正在进行Pre-TGE空投Season 1与封闭测试报名，TGE计划2027 Q1，仍可参与且极早期。）, @InkBoundsNft（2026-12-29新建官号仅简介称1000枚Ink NFT，0推文无官号预告，仅第三方提及，先列观察。）
- reject (28): @kat_sach（个人号，仅转推无原创，无项目或打新线索）, @BearGrizzzy（个人号，转发OpenSea/Inkterns等第三方mint链接，非项目官号）, @GeneralWeigs（个人KOL号，转发他人NFT mint，非项目官号）, @Digtownxyz（浏览器挖矿游戏，已发币上线，属游戏类不收）, @collectible（个人交易KOL号，讨论Pumpfun callout奖励，非项目官号）, @Phil_Holland（个人号，SpaceX员工，讨论个人AI玩具项目，非加密打新）, @coleJJ3（AI创作者个人号，韩语内容，非加密打新项目）, @alexandrafted（个人KOL号，日常内容，无项目预告）, @dougen_btc（个人号，Ordinals收藏者，OrdsBot创始人，非新项目官号）, @amiasmg（QED风投合伙人个人号，只发fintech投资评论，无项目官号与代币/mint线索。）, @sonsofsatoshi0（2024年建的比特币Ordinals老项目，NFT已发行，近期无新mint或可参与活动。）, @Atlantis_USD（自称多链USD稳定币且$USDA已部署Base，宣称30亿美元注册奖励等夸张内容，风险极高。）, @QEDInvestors（全球fintech风投机构号，仅发行业报告与观点，无代币发行或可参与mint。）, @BOCCHI_GDL（日本偶像团体BOCCHI。官方号，推文全是巡演售票与演出日程，与加密打新无关。）, @Bakxys（LayerZero 高管个人号，发布内容仅观点与转推，ATLAS 已上线，无新卡或打新机会。）, @TheAntAcademy（2022 年成立的 NFT 教育社区，推文为新年祝福与 School of NFTs 招新，没有可参与的新 mint 或开盘。）, @jialol1（中文交易员 KOL 号，分享行情以及第三方 mint 信息，例如 Zapper x OpenSea，非项目官号。）, @LayerZero_Labs（LayerZero 官方号，ZRO 已发币且为成熟项目，本轮仅披露自购 ZRO，无打新参与空间。）, @ZimbabweReview（津巴布韦宏观经济和矿业、税收政策新闻号，与加密打新无关。）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊基础设施与 AI 代理观点，无项目发行。）, @LoopScale（Solana 链上借贷协议已上线运营，多个 vault 和 TVL，属于成熟项目，非极早期。）, @HalseyHuth（PayBox 创始人个人号，产品已大规模上线并获奖，属于个人观点类账号，非新卡。）, @PayBox（AI Agent 钱包已在 Claude、ChatGPT、Grok 等上线并有 57 万用户、120 万笔交易，属于成熟产品，非极早期打新。）, @kleffew94（前 Coinbase、Replit 成员个人号，转发与行业评论为主，无项目预告。）, @caleb_banister（LayerZero Labs 联合创始人个人号，只有玩梗和日常闲谈，无任何新项目或可参与的一级机会。）, @arilitan（LayerZero 前 COO 的个人号，属于个人号或投资人号，无新项目售票信息。）, @omniriskio（AI 链上风险情报工具，属于基础设施或数据类内容号，没有 mint 或预售，而且已停更约半年；官号也没有自己发出可参与的一级市场预告。）, @EudemoniaCC（OKX Web3 增长负责人的个人号或 KOL 号，推广 OKX DEX 与 XLayer 活动，不是新项目官号，也没有新发售。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3803)：ufNext=1061, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
