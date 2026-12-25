# RESULT R3464

- 时间：2026-12-25 10:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.804 -> 114.804 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2813 -> 2863 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=2987487)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @SUPERQURVE（零推文零关注空号，无任何项目信息或预告，暂列观察。）, @arbarbhype（Elysium 上套利基础设施极早期号，但推文仅表情/短链无明确预告，暂列观察。）, @dokivaxyz（极早期 Telegram 合约评分工具（覆盖 ponsdotfamily/MontraXYZ），但仅工具形态、无自有代币或任何发行预告。）
- reject (31): @t3dotcodes（AI 编程工具产品号，非加密打新项目，无代币或发射计划。）, @glu_sol（个人 LP 交易日志号，非项目官号，无发行或参与入口。）, @Kurtaku21（老牌 NFT 艺术家个人号，mint 已结束且结构混乱，非极早期。）, @sco8tio（个人开发者涨粉/生活内容号，非项目官号，无代币发行。）, @itsgleninnit（个人 KOL/交易员号，非项目官号，无发行入口。）, @whitfill_parker（AI 研究员个人号，非加密项目，无发行线索。）, @codyreim247（美国州议员个人号，政治内容，与加密打新无关。）, @chiefgrug（个人创始人号，讨论 Nockchain/计算基础设施，非极早期打新项目官号。）, @MaestroBots（2021 年以来的成熟多链 Telegram 交易机器人，Maestro One 已上线 Elysium/Avalanche，非早期打新。）, @amiasmg（QED Investors 合伙人个人号，内容为金融科技评论与投资观点，非项目官号。）, @EtchytheAlpaca（Etchy 发射台吉祥物号，其代币 10 月已上线并持续喊单，属已发币项目而非早期可参与。）, @streetethics_（音乐厂牌与播客媒体账号，无任何加密发行或早期参与内容。）, @RiptideMarket（Elysium 上高杠杆 perp 平台，官网已挂 CA 且产品功能已上线，属 perp 类排除且非早期。）, @QEDInvestors（全球风投机构官号，内容为金融科技投资研究与报告，与打新无关。）, @unseendotmoney（$UNSEEN 已发币并有销毁与交易市场运营，属已上线项目，非早期可参与。）, @Bakxys（LayerZero Labs CBO 个人号，内容为 ATLAS 上线宣传与转推，非独立新项目。）, @LayerZero_Labs（LayerZero Labs 官方号，$ZRO 早已上线，推文仅披露回购动向，属老项目公告。）, @ApexRisingio（已发币 $APEX 且借贷/NFT/质押多产品主网上线，属成熟项目非极早期打新。）, @ninja_dev3（个人号，主推已上线的 Quick Intel / Tator 工具，非极早期新项目官号。）, @blakecduncan（Alchemy 工程师个人号，内容为智能账户/以太坊技术讨论，非项目官号。）, @LoopScale（Solana 借贷协议已长期主网运行、多金库上线，非极早期项目。）, @HalseyHuth（个人号（Moonpay/PayBox 成员），内容多为行业观察，非极早期项目官号。）, @PayBox（AI 钱包产品已多端上线、45k 粉丝，2024 年成立，非极早期。）, @kleffew94（个人号（x402 联合作者），内容为技术与行业观点，非项目官号。）, @caleb_banister（LayerZero Labs 联创个人号，推文极少且为闲谈，非新项目官号。）, @arilitan（前 LayerZero COO 个人号，几乎不发文，非项目官号。）, @omniriskio（AI 加密风险分析工具/资讯号，属基础设施与内容型，无任何发行或早期参与入口。）, @Etch（英国网页设计/软件开发工作室（etch.co），推文为 CSS 会议、办公桌灯等，与加密打新无关。）, @futurestar（2006 年成立的娱乐品牌老号，20 条推文全为转推、零原创，无项目或预告信息。）, @tator_trader（Tator 已是完整上线的 conviction trading 与 caller 战绩检测产品（30 链），属成熟工具而非极早期可参与项目。）, @ryanzarick（LayerZero Labs 联创兼 CTO 个人号，LayerZero Atlas/Zero 已官宣上线，属老项目与个人号，不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3465)：ufNext=2863, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
