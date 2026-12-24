# RESULT R3426

- 时间：2026-12-24 12:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 115.463 -> 115.463 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 913 -> 963 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=69 nonNft=68 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2938341)

## 新收录 (1 张)

- brokonbitcoin｜BROK｜@brokonbitcoin｜打新｜focus:false｜links.x=https://x.com/brokonbitcoin｜BROK 官方推特，自称「首个存于比特币的超级智能」，有 /alpha 入口且正值启动极早期，符合官号＋仍可参与门槛。

## 观察 / 拒绝

- watch (0): 无
- reject (31): @merscovsol（MERS 疫情新闻资讯账号，无项目、代币或官网，非打新官号。）, @dogcowCLARUS（Solana 已上线 memecoin（CA 已公布、DexScreener 有页），按规则已发币上线不收录。）, @0xZhuya（BSC 中文叙事 KOL/个人号，内容为行情观点与推广，非项目官号。）, @Mazrul8（个人 degen 账号，发帖为个人交易与情绪内容，非项目官号。）, @lastlightink（Ink 链上免费浏览器游戏官号，规则明确游戏类不收录。）, @MinoicAI（工业 AI 公司官号（矿厂/水泥等），无加密或代币玩法，属基础设施且非打新。）, @krrishd（个人号（@naturalpay 成员），发帖为 AI/代理观点，非项目官方推特。）, @PalashKusumwal（个人号（Cash App 产品），仅转推，无自身项目发售信息。）, @DennehyNiall（个人 CEO 账号，发帖为爱尔兰监管与支付评论，非单一项目官方推特。）, @DragonXchain（已上线PoW隐私币，有矿池与钱包，属老项目非极早期打新）, @votesa（KOL/交易者个人号，非项目官号，无新发射）, @maestrobots（成熟交易机器人平台，已多链上线，非极早期）, @amiasmg（QED投资人个人号，非项目官号）, @Testnetly（测试网聚合媒体/工具号，非项目官号，非发射台）, @unseendotmoney（已发币$UNSEEN并上线产品，属老项目非极早期）, @QEDInvestors（VC机构号，非项目官号）, @pocketcoded（吉祥物/个人号，非项目官号，无发射）, @Bakxys（LayerZero高管个人号，非项目官号）, @LayerZero_Labs（LayerZero Labs机构号，已发币ZRO，非极早期）, @blakecduncan（Alchemy 工程师个人号，内容为智能账户与以太坊升级讨论，无项目发行或早期参与入口。）, @LoopScale（Loopscale 为已上线借贷协议（Solana/Base，SMB 金库等），成熟产品非极早期发行。）, @HalseyHuth（个人号，Moonpay/Paybox 从业者，发帖为 x402 与 AI 工具讨论，无项目发行入口。）, @PayBox（PayBox 产品已在 iOS/Android/Desktop/Web 多端上线，45K 粉，属成熟产品而非极早期发行。）, @kleffew94（x402 论文作者个人号，帖文为 agent 接口与 OpenAI 工具体验，无项目发行。）, @caleb_banister（LayerZero 联创个人号，推文为零星互动与短链，无新项目发行。）, @arilitan（LayerZero 前 COO 个人号，官号原创极少，无任何发行或早期参与线索。）, @SOCKETProtocol（Socket 已上线跨链路由基础设施并接入 Arc、Sui、Solana 等，47K 粉，属成熟协议。）, @mayan（Mayan 跨链兑换已在10链上线并与 Enso 合作，35K 粉，属成熟协议非极早期发行。）, @TacBuild（TAC 主网与 $TAC 均已上线，近期处理跨链桥安全事件，属成熟链项目非极早期。）, @omniriskio（AI 加密风险情报产品号，仅有市场解读推文，无官方代币、开盘或可参与的预告，不属于极早期打新对象。）, @misaENFP（这是 OKX 品牌经理的个人 KOL 号，不是项目官方账号，主要宣传 OKX 产品与活动，不属于极早期打新对象。）
- 404/失效 (2): @marygooneratne, @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3427)：ufNext=963, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
