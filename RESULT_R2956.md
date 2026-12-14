# RESULT R2956

- 时间：2026-12-14 16:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 28.481 -> 28.326 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2349 -> 2399 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=85 nonNft=79 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=385, bytes=2847600)

## 新收录 (2 张)

- reezrizky1｜Chadmeleon｜@Reezrizky1｜打新｜focus:false｜links.x=https://x.com/Reezrizky1｜Chadmeleon NFT 官号发布今日开铸及 WL，极早期仍可参与
- flexofficialhq｜FLEX (Flex on the Block)｜@FlexOfficialHQ｜打新｜focus:false｜links.x=https://x.com/FlexOfficialHQ｜官号预告 12-21 在 Robinhood Chain 发 NFT，WL 抽签进行中，极早期可参与。

## 观察 / 拒绝

- watch (3): @HeronMarkets（Elysium 上极早期 DeFi，但产品已上线、无 mint/空投等可参与入口。）, @folio_market（代币化股票项目，waitlist 已关闭、产品已上线，非仍可参与的极早期。）, @KpowBIT（新小型 PoW 交易所，持续上架早期币，但自身非打新标的、无参与入口。）
- reject (29): @shaoruu（个人开发者账号，无发币或打新预告，非项目官号。）, @UpscaleTrade（已上线运营的Web3自营交易平台，非极早期打新项目。）, @Curiumai（AI营销SaaS公司，与加密打新无关。）, @jumpaheadai（无推文、无加密打新线索的小企业技术平台。）, @trytalp（AI意图模拟公司，无加密打新内容。）, @teton_ai（医疗AI硬件公司，与加密打新无关。）, @0xKreko（个人KOL/CM账号，非项目官号，仅转发他人mint信息。）, @artemis_intel（已上线运营的链上分析工具，需持币进入，非极早期打新。）, @Peenutslmao（个人交易者账号，无项目官号或打新预告。）, @NeetikaBansal（Stripe高管个人账号，与加密打新无关。）, @OrdiLinkTrade（Ordinals 交易产品已上线主网并带 $ORDILINK 代币，属已运营产品而非早期打新）, @exoticdotxyz（代币化股票/pre-IPO 交易平台已上线运营，属产品非早期打新）, @RONIN_GASHIRA（$RONIN 生态代币已发币运营多年，属老项目非早期）, @crypto_ninjas（加密新闻/研究媒体号，非项目官号，CAS20 仅科普解读）, @lakzonevn（每日 NFT mint 聚合/日历号，非单一项目官号）, @perptools（已上线的 perp DEX 产品，属基础设施非打新）, @blupryntco（合规区块链基础设施项目，成立已久非打新）, @LayerZero_Labs（LayerZero 官方成熟基础设施且已发币，非打新）, @Polyester（测试网 DEX 产品，属基础设施，无代币 mint/预售入口）, @caleb_banister（LayerZero Labs 联创个人号，非项目官号、无打新动作。）, @arilitan（前 LayerZero COO 个人号，仅转推，无项目打新内容。）, @Blazecoin__（2014 年老币转后量子签名，非极早期新项目。）, @amiasmg（QED 合伙人个人号，非项目官号、无打新内容。）, @QEDInvestors（老牌风投机构官号，非项目、无打新机会。）, @nonkyc_exchange（2020 年起运营的老牌无 KYC 交易所，非极早期项目。）, @Bakxys（LayerZero CBO 的个人账号，只发观点和转发，无 mint、预售或可参与的早期入口，属于个人号，不收录。）, @hydration_net（Hydration 是已发币上线的成熟 Polkadot DeFi 协议，当前正处理约 1421 ETH 被盗事件，没有早期打新机会。）, @blakecduncan（@alchemy 员工个人技术号，讨论后量子签名与监管政策，无任何项目发行或可参与的早期入口。）, @WecanGroupSwiss（瑞士老牌合规科技公司，$WECAN 已在 Bitstamp/SwissBorg/Raydium 流通多年，属已发币老项目，不收录。）
- 404/失效 (1): @SelfProtocol
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2957)：ufNext=2399, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
