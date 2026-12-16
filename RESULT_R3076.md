# RESULT R3076

- 时间：2026-12-17 05:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 145.916 -> 145.744 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2115 -> 2165 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=103 nonNft=98 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2891629)

## 新收录 (3 张)

- mrmarketeth｜MRMARKET ($MRMKT)｜@MRMARKETETH｜打新｜focus:false｜links.x=https://x.com/MRMARKETETH｜账号昨日新建、仅2条推文，官号已公布 $MRMKT 合约并说明 Uniswap v4 限价单+持仓生息机制，属极早期仍可参与的新币，按新门槛收录。
- rocx-official｜RocX｜@rocx_official｜Tape/电路｜focus:false｜links.x=https://x.com/rocx_official｜官号自述 PoA 测试网已运行，Yapping 活动（5,000 USDT，截止 1/8）仍可参与，属极早期可参与项目。
- flinttrade｜Flint｜@flinttrade｜台子/Meme｜focus:false｜links.x=https://x.com/flinttrade｜12/17刚以Mainnet Closed Alpha上线并开放waitlist，Solana全链上订单簿perp DEX，极早期且仍可申请参与。

## 观察 / 拒绝

- watch (4): @fair_vc（多智能体风投基金，产品已运行、代币已发出、账号近1年半历史，仅称网页版待上线，不属于极早期可参与打新窗口。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态可编程代币发射台，官号宣布 Chikyū 测试网阶段并已开放 Telegram 社区，极早期可参与。）, @papertrade_xyz（LP预存期已结束且做市创建keeper在timelock内，交易尚未完全开放，首个SP500日到期市场待上线，先观察开盘。）, @plether_fi（主网12/14刚上线、Immunefi审计完成，属早期但仅有手续费分成无明确打新/积分入口，先观察。）
- reject (27): @AgentRack_work（AI 私有推理基础设施项目，代币已在 Robinhood Chain 上线并被 DexScreener 收录，属已发币的基础设施，非打新窗口。）, @swissjack888（个人 KOL 号，20条时间线全为转推、无任何官号原创与项目发布，非项目方账号。）, @KambingBasih（个人 Meteora DLMM 流动性机器人晒单号，只有 PnL 截图与策略心得，无项目发布、无 mint/预售。）, @thehollywood_1（影视情感短片内容号，与加密打新无关，无项目、合约或参与入口。）, @mnt_rushmore（高中生个人账号，内容为 Hackathon、Founders School 与日常感想，无加密项目。）, @kelsey_pedersen（OpenAI 员工个人号，内容为工作与生活分享，无任何项目发布行为。）, @mynameislunaar（个人创意导演/摄影账号，仅婚礼跟拍等照片，与加密项目无关。）, @pavelprata（Murph Capital 创始人个人号，内容为 VC 募资/投资研究，与打新无关。）, @SpiderPool_com（老牌比特币矿池（2014 年建号、约全网 8% 算力），正推进美股 SPAC 合并，属基础设施且无打新动作。）, @crypto_ninjas（加密新闻媒体号（7.7 万推文），只做行情与链上资讯解读，无自营项目或发射动作。）, @extendedapp（XTEN 已发币并运行回购销毁、质押与验证者计划，主网交易照常，非极早期打新。）, @pacifica_fi（永续 DEX 已上线 Arbitrum 主网并大规模运营（35k 关注、积分与活动常态），属已上线台子非极早期。）, @OndoPerps（Ondo 旗下永续平台已上线运营，黄金合约累计成交破百亿、Season 2 已开始，非极早期。）, @dYdX（dYdX 为成熟老牌去中心化衍生品协议，近期仅治理与运营说明，无打新动作。）, @edgeX_exchange（已上线并有 $EDGE 代币与空投发放、Copy Trading 等活动，属成熟台子非极早期。）, @tradeparagon（在 Hyperliquid 上发行 24/7 宏观与股票类永续（para:2Y、Power Perps），交易已上线运营，无新发币或铸造动作。）, @popdex_（已主网上线约3个月、日成交曾破$1B并已有200+大使与周奖池，属成熟平台而非极早期新盘。）, @risextrade（已稳定运营且四周活动成交$2.71B、由Galaxy背书，属成熟perp DEX。）, @PhoenixTrade（Solana上已成熟的永续交易所，持续上线新标的与年度回顾活动，非极早期。）, @bulktrade（已运营并有4万+关注、OLP流动性池与商品永续上新，属成熟交易所而非极早期。）, @DecibelTrade（Aptos上已运行10个月、累计成交$10B，属成熟交易所，非极早期。）, @Poly_Perps（Polymarket Perps已上线运行并高频发布行情帖，属成熟平台延伸产品。）, @QFEX（已上线运营、多市场24/7交易与返现抽奖活动齐备，属成熟平台。）, @perptools（已上线运营的永续DEX（DEXTools官方合作），Season 2 积分活动进行中，属已上线老项目，非极早期、无新发行可参与。）, @Canborsa_DEX（2021年建号、已在Canton上运营并达成$100M永续交易量，属已上线老项目，不满足极早期门槛。）, @MonacoTrading（已上线交易各类前沿资产永续合约并公布$100M交易量，属在运营项目，非极早期、无新发行可参与。）, @ekidenfi（已主网上线V2机构级永续（Canton），手机端coming soon仅属现有产品更新，非极早期新发行项目。）
- 404/失效 (1): @YessahBlessahC
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3077)：ufNext=2165, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
