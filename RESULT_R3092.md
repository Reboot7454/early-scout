# RESULT R3092

- 时间：2026-12-17 13:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 142.8 -> 142.638 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2915 -> 2965 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=95 nonNft=92 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=2905461)

## 新收录 (4 张)

- jumpdotje｜JUMP.JE｜@JumpDotJE｜台子/Meme｜focus:false｜links.x=https://x.com/JumpDotJE｜SEI 生态极早期 launchpad，官号自述公开版尚未上线、主网扫描功能已可用，仍可提前参与。
- harnyx-ai｜Harnyx AI｜@harnyx_ai｜挖矿｜focus:false｜links.x=https://x.com/harnyx_ai｜Bittensor SN67 深度研究网络，12-17 刚开放 Blackbox mining 竞赛，无需等待名单即可参与，极早期加密挖矿向，收录。
- agentlpad｜Agent Launchpad｜@AgentLPAD｜台子/Meme｜focus:false｜links.x=https://x.com/AgentLPAD｜官号仅5粉7推、12-16 创建，宣布 AI agent 自助发币台已上线（Clanker 支持），极早期且立即可用，发射台收录。
- usesharedig｜Sharedig · $SDIG｜@usesharedig｜挖矿｜focus:false｜links.x=https://x.com/usesharedig｜Robinhood Chain 上浏览器挖出 NVDA 股票代币，官号151粉、代币刚上线数日且挖矿仍在进行，极早期可参与，挖矿收录。

## 观察 / 拒绝

- watch (4): @actualcompute（$COMPUTE 已在 Pons 上线，但 RL perp 首轮数小时后开启、可带数据参与并共权，代币已发故列 watch。）, @kalaminus（官号 0 推文、无官网无定位无预告，仅 Discord #alpha-1 捕获，无可行动信息，列 watch。）, @blockrailHQ（Robinhood Chain 的 RPC/行情/交易加速工具，官号36粉、产品刚上线，但无代币或发行动作，属工具基础设施，先列 watch。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的可编程代币发射台，官号48粉、背靠 @DogeOS，处于 Chikyū 测试网且社区已开放，极早期发射台予以收录。）
- reject (26): @TryNoahAI（$NOAH 已在 Solana 上线并公布锁仓，2.5万粉成熟体量，已过打新窗口。）, @tinkerapi（Thinking Machines 官方 post-training API，属基础设施且无任何代币/发行线索。）, @mecalor0x（土耳其个人 KOL/撸毛号（1.3k 粉、4653 推），非项目官号，按规则不收。）, @PlayDGreed（Solana 像素放置链游，免费 Summon 属游戏内测预约，按规则游戏类不收。）, @TryHoodArch（Robinhood Chain 链上情报工具已上线且 $HOODARCH 代币已存在，属工具/已发币，不收。）, @isotrace_L2（Solana 暗池执行层主网已上线，属基础设施且无代币/发售线索。）, @Degotoken（$DEGO 已在 degensafefun 上线，官号仅 1 条原创推，属已发币 meme，不收。）, @perptools（DEXTools 官方 perp DEX，已上线并有 Season 2、LayerZero Atlas 集成，属成熟老项目，无打新机会。）, @crypto_ninjas（5.7万粉新闻媒体号，只发行业新闻解读，非项目方、无打新或参与机会。）, @extendedapp（前 Revolut 团队 perp DEX，$XTEN 已发行并有回购销毁，属成熟上线项目，非极早期。）, @pacifica_fi（3.5万粉永续 DEX，已上线 Arbitrum 并运行 Print/Neptune 与积分活动，属成熟项目，非极早期。）, @OndoPerps（Ondo 旗下股票/商品永续，Season 1 奖励领取已开启、$100亿成交量，属成熟上线产品。）, @dYdX（dYdX v4 和代币已上线多年，属于成熟的老项目，既非极早期项目，也仍可参与，因此不收录。）, @edgeX_exchange（edgeX 已成熟运营，做的是 24/7 全球资产永续交易，并且已发放 $EDGE 空投，因此不属于极早期项目。）, @tradeparagon（Paragon 依托 Hyperliquid 运营宏观和股票永续市场，相关业务已上线并处于正常运营状态，因此不属于极早期项目。）, @popdex_（PopDEX 已运行三个月，峰值成交额达到 $1B+，并已发放大量 USDT 奖励，属于成熟项目，因此不收录。）, @risextrade（RISEx 已在 RISE Chain 上线，并提供现货与永续交易多市场，属于已经运营的成熟项目，因此不收录。）, @PhoenixTrade（Phoenix 是 Solana 上已运营的成熟永续交易所，支持 100+ 资产，不属于极早期项目。）, @bulktrade（BULK 已上线并运营多市场永续交易，拥有 4 万关注，属于成熟交易所，因此不收录。）, @DecibelTrade（Decibel 已在 Aptos 上运行并累计 $10B 成交，属于成熟的全链上交易所，因此不收录。）, @Poly_Perps（Polymarket Perps 是 Polymarket 已上线的永续产品，属于成熟平台的部分业务，因此不收录。）, @QFEX（QFEX 是已上线的 24/7 股票与指数永续交易所，拥有 1 万关注和常规活动，不属于极早期项目。）, @Canborsa_DEX（成立于2021年的老牌perp DEX，交易量已达$100M并推出创作者计划，属于已上线成熟项目，并非极早期，也没有打新或预售事件。）, @MonacoTrading（已经上线的 perp 平台，累计交易量 $100M，Telegram 群 999 人已满员，文档也可用，属于成熟运营，并非极早期，也没有新发行或预售。）, @ekidenfi（Canton 上的机构级 perp DEX，V2 已经上线，可以赚取 XP，除了移动端应用即将上线之外没有新发行事件，因此并非极早期，也没有打新或预售。）, @Hertzflow_xyz（已经上线的杠杆交易平台，粉丝 4.4 万，前三个赛季已经结束，股票代币可以交易，属于成熟项目，并非极早期，也没有新发行或预售活动。）
- 404/失效 (1): @OnzoreAI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3093)：ufNext=2965, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
