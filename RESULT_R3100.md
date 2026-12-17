# RESULT R3100

- 时间：2026-12-17 17:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 141.288 -> 141.119 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 198 -> 248 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=88 nonNft=84 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2920640)

## 新收录 (1 张)

- witontac｜Witnesszk｜@Witontac｜打新｜focus:false｜links.x=https://x.com/Witontac｜极早期官号（tw=3、fwing=1）已发布原生 meme 代币 WIT 合约与 swap 页面，仍处早期可参与阶段。

## 观察 / 拒绝

- watch (3): @smolemaru（个人艺术家号，虽预告 Primordia 全链上 NFT 但主体为个人创作号且开盘时间 TBA，暂列观察。）, @MuseByMonday（艺术家个人号，预告 Pharos 项目 SZN ONE 全链上化，但无明确参与入口，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程代币发射台官号，测试网运行中、社区刚开放，仍可参与，符合两条收录门槛。）
- reject (30): @4rdiansyahh（Web3 KOL/内容创作者，发布 LP 教学视频，非项目官号。）, @EvilPanda（个人交易/行情 KOL 号，讨论 DCA 与 LP 策略，非项目官号。）, @novariscrop（加密转法币出金服务，已上线运营并公布转账数据，属老项目/基础设施。）, @epochmachine（$EPOCH 已正式迁移上线，属已发币老项目，非极早期。）, @stratosdotcash（$STRATOS 已正式上线 Robinhood Chain 并开放交易，属已发币项目。）, @VantixAgents（$vantixAI 已上线 Robinhood App 并公布合约，属已发币项目。）, @olayiwolabuilds（软件工程师个人号，发布日常与技术内容，非项目官号。）, @near_intents（成熟跨链意图协议官号，17.5k 关注、1806 推，近期仅集成与活动公告，不符合极早期、仍可参与的打新门槛。）, @perptools（DEXTools 官方永续 DEX，已上线 LayerZero Atlas 并运营 Season 2 积分活动，成熟项目非极早期。）, @crypto_ninjas（加密新闻媒体号，仅日更行业新闻与研究，非项目官号或发射台，按规则不收。）, @ShieldedLabs（Zcash 生态独立研发组织，2022 年已存在并持续发布技术内容，非打新项目或发射台。）, @extendedapp（XTEN 已发币并有回购计划，永续 DEX 已有近 $9B 成交，成熟项目非极早期。）, @pacifica_fi（已上线 Arbitrum 主网并日常活跃运营的永续 DEX，成熟项目非极早期。）, @XRPDemons（XRPL NFT 合集已铸造完成，推文多为推广第三方项目，非早期打新机会。）, @OndoPerps（Ondo 旗下永续合约平台，已上线并累计成交超 $10B、进入 Season 2，成熟非极早期。）, @dYdX（老牌去中心化衍生品协议官方号，成熟项目，近期仅治理与规则公告，非早期打新。）, @edgeX_exchange（成熟perp DEX（5万粉，$EDGE空投已完成），非极早期新盘，不适用新收录门槛。）, @tradeparagon（Hyperliquid上的成品交易产品，已上线并交易，无早期打新机会。）, @popdex_（已运营3个月的perp DEX（$1B量级），非极早期，无打新机会。）, @risextrade（多链成熟perp/现货DEX（Galaxy背书），已上线，非极早期新盘。）, @PhoenixTrade（Solana成熟perp DEX，已上线大量资产，非极早期新盘。）, @bulktrade（已上线运营的perp DEX（4万粉），非极早期，无早期参与机会。）, @DecibelTrade（Aptos上成熟链上交易所（$10B量级），非极早期，无打新机会。）, @Poly_Perps（Polymarket旗下成熟产品，已上线交易，非极早期新项目。）, @QFEX（已上线运营的24/7 perp DEX，非极早期，无早期参与机会。）, @Canborsa_DEX（2021年起的成熟DEX（Canton生态），已上线运营，非极早期新盘。）, @MonacoTrading（已上线运行并累计1亿美元交易量的 frontier markets 平台，属已发币老项目而非极早期可参与打新。）, @ekidenfi（Canton 生态永续合约平台 Ekiden V2 已上线可交易，抵押品集成与媒体报道持续，不属极早期。）, @Hertzflow_xyz（测试网已收尾、主网 Arc 已上线并结束三季活动，属成熟运行中平台，非极早期仍可参与。）, @LayerZero_Labs（LayerZero 官方财务公告类账号，无任何新发行或可参与动作，属成熟项目不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3101)：ufNext=248, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
