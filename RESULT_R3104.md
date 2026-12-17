# RESULT R3104

- 时间：2026-12-17 19:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 140.488 -> 140.34 | spendUsdEst≈0.1370
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 398 -> 448 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=88 nonNft=86 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=433, bytes=2925030)

## 新收录 (3 张)

- slugdotcash｜SLUG｜@Slugdotcash｜打新｜focus:false｜links.x=https://x.com/Slugdotcash｜官号明确预告 $SLUG 即将在 feeldotcash 上线（Base），仍有转发抽奖可参与。
- evraworld｜EVRA｜@evraworld｜打新｜focus:false｜links.x=https://x.com/evraworld｜官方账号为 EVRA，当前仍在 waitlist 阶段，持续输出产品预告；项目处在极早期，且仍可参与。
- taelprotocol｜Tael｜@taelprotocol｜打新｜focus:false｜links.x=https://x.com/taelprotocol｜Stellar 上由官方账号发布的极早期项目，官号已开放 early access，仍可参与。

## 观察 / 拒绝

- watch (9): @MuseByMonday（创始人个人艺术号提到Phäros SZN ONE拟全链上化，但尚无铸造时间或参与入口。）, @ladyzeraone（艺术家号宣传实体画作与周边网店，仅一句“ZERA On-Chain 🔜”无具体链上发售安排。）, @Wen_Wallet（钱包产品已上线运营，粉丝 3000+；目前只有圣诞活动预告，尚未确认是否发币或开放新链接，因此先观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期可编程代币发射台，官方账号预热中，社区已开放，仍可参与。）, @_ghostfi（官号0推文、仅1关注，只有一个 app 链接，无任何官号预告或参与方式，无法确认仍可参与。）, @Kin_stellar（新建号（12-16）0推文、1关注，仅 bio 宣称 Stellar 上 passkey 钱包，无官号预告或参与入口。）, @velocitypay_hq（12-16 新建号、0推文、1关注，仅 bio 描述 Stellar 上 ZK 批量发薪，无任何官号动态。）, @sweemfinance（官号仅1推文、19关注且时间线为空，bio 只有口号，无法确认项目阶段与是否仍可参与。）, @Mass_stellar（0关注0推文（12-16 新建），仅 bio 描述 Stellar 现货/永续/中性策略金库，无任何官号发声。）
- reject (22): @EvilPanda（个人交易员KOL号，只发Meteora LP行情与心态帖，无任何项目发行预告。）, @HashlessZero（个人号（自称NFT创作者/CM），推文以GM、自拍为主，无项目发行预告。）, @olayiwolabuilds（个人软件工程师号，推文为日常与转推，无项目募集或上线预告。）, @rumptycloud（云基础设施公司号（CLI、MCP、合规备案），无代币或铸造计划，属基础设施不收。）, @StaxenAI（$STXN 已发币上线并连续6轮向持币者分派NVDA，属已上线项目不收。）, @vtoxyz（$VETO 已在Solana上线交易并做DEX推广与锁仓，属已发币项目不收。）, @coinanalyst（2014年注册的空号，0推文、无官网无bio，无任何可用信息。）, @perptools（DEXTools 旗下 perp DEX 已上线并进入 Season 2 活动期，属成熟项目，并非极早期。）, @epic_sec（这是智能合约安全分析工具，属于开发者基础设施，无代币与可参与入口。）, @crypto_ninjas（这是新闻资讯类媒体账号，持续搬运新闻，并非打新项目。）, @VitalPulse_（项目 $VITAL 已发币并开展交易大赛，当前进入 Phase 3 路线，非极早期打新。）, @Zexvr0（这是 Stellar 上的开发者基础设施，提供 API 与 402 支付，当前没有代币或开放参与的入口。）, @extendedapp（这是成熟 perp DEX，$XTEN 已发币，并有回购销毁，因此不是极早期项目。）, @pacifica_fi（已在 Arbitrum 上线并持续运营的成熟 perp DEX（3.5万关注、2588推文），非极早期打新。）, @OndoPerps（背靠 Ondo 的已上线美股永续平台，Season 2 进行中，属成熟项目非极早期。）, @dYdX（老牌去中心化永续协议，已完成发币与多轮升级，明确不属于极早期。）, @edgeX_exchange（已上线且已发 $EDGE 的成熟 perp DEX（5万关注），正在做补贴与空投，非极早期。）, @tradeparagon（已在 Hyperliquid 上线多市场交易的成熟项目（291推文），无早期打新要素。）, @popdex_（已上线成熟的 Perp DEX，非极早期项目，无新打新机会。）, @risextrade（已上线成熟 Perp DEX，有巨额交易量与积分体系，非极早期。）, @PhoenixTrade（Solana 上成熟 Perp DEX，已上线运营，非极早期。）, @bulktrade（已上线成熟交易平台，当前仅宏观行情与新品预告，非极早期项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3105)：ufNext=448, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
