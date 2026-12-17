# RESULT R3110

- 时间：2026-12-17 22:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 139.369 -> 139.215 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 698 -> 748 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=85 nonNft=79 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2922871)

## 新收录 (2 张)

- cyberinusai｜Cyber Inus｜@CyberInusAI｜打新｜focus:false｜links.x=https://x.com/CyberInusAI｜项目官号极早期（官网预览视频刚发、首批 agent 未上线），NFT 持有者分成其 AI 业务收益，仍处可参与前夜。
- whalespaint｜Whales Huìhuà 鲸鱼绘画｜@whalespaint｜打新｜focus:false｜links.x=https://x.com/whalespaint｜BNB 链艺术 NFT 官号，12-17 白名单申请已开放且为 Free Mint，极早期仍可参与。

## 观察 / 拒绝

- watch (3): @proteustrade（仅 0 推文、12-17 新号与官网域名，简介一句话无任何官方发布或参与入口，暂列观察待其发声。）, @whalynxyz（Robinhood Chain 链上分析工具，官号零推文、无任何预告，仅第三方标签提及，暂列观察。）, @swarmiumio（Elysium 上 AI agent swarm 基础设施，仅 hackathon 项目，无代币/参与入口，属基础设施暂观察。）
- reject (29): @axusdao（社区 alpha/白名单聚合号，仅转发他人项目合作抽奖，无自身发行与参与入口，非项目官号。）, @DROPALPHAA（1499 推全部为转推、零原创，纯搬运型 alpha 号，无项目主体与参与入口。）, @RiolaAdri58499（个人生活号，内容为新年红包视频，无任何加密项目或发行信息。）, @vtoxyz（$VETO 已上线 Solana（有 CA、DEX Screener 10x 推广），属已发币+议题倡导号，非打新。）, @coinanalyst（2014 年老号、零推文、无官网无简介，僵尸/空壳账号，无项目主体。）, @PiterMOOON（SKYNET meme 币已上线 Jupiter 并带 CA，以转发为主，属已发币 meme 交易号。）, @babble_by_bryan（个人号（operator/investor/poet），零推文，无项目或发行信息。）, @perptools（DEXTools 官方永续 DEX，已上线运营且发币，属成熟项目非极早期。）, @arxoninfra（隐私 L1 链已发币($ARX)并运行挖矿，属成熟基础设施项目。）, @crypto_ninjas（加密新闻研究媒体号，纯资讯解读，非项目方。）, @snowmanmcap（BNB Chain 上已发币($SNOWMAN)并上线 PancakeSwap 的 meme，已开盘非极早期。）, @Hansaonelysium（空账号，无任何推文、简介与项目信息，无法判断。）, @extendedapp（成熟永续 DEX，已发币($XTEN)并运行回购，非极早期。）, @Poorboyai（Base 上已发币($PBAI/$PBLP)并运营 LaunchPad/Staking 的成熟 AI agent 项目。）, @Chidi_Onchain（个人 KOL 号，发布 TRON/DeFi 分析内容，非项目方。）, @pacifica_fi（这是已正式上线并大规模运营的 perp DEX，交易与积分活动长期开放，不属于极早期可参与的未开盘项目。）, @Dog_Planet_ERC（这是 2021 年创建的老 NFT/游戏项目，DP、DPC、DPS 已流通，属于老项目，并非极早期项目。）, @OndoPerps（这是 Ondo 旗下的 perp 产品，已开放 Season 1/2 交易与奖励，属于已上线项目，并非极早期项目。）, @dYdX（这是头部成熟永续协议 dYdX，链上治理与产品已运行多年，并非极早期项目。）, @edgeX_exchange（这是已大规模运营的 perp DEX，发过 $EDGE 空投并开展多期补贴活动，属于已上线项目，并非极早期项目。）, @tradeparagon（这是依托 Hyperliquid 的成熟 TradFi perps 市场运营号，产品已上线一年，并非极早期项目。）, @popdex_（这是已上线三个月、成交量超过 $1B 的成熟 perp DEX，正在开展交易竞赛，并非极早期项目。）, @risextrade（这是 RISE Chain 上已成熟运营的现货与永续交易平台，周积分与上新持续进行，并非极早期项目。）, @PhoenixTrade（这是 Solana 上成熟的 perp DEX，支持 100+ 资产交易，产品已上线运营，并非极早期项目。）, @bulktrade（这是已上线的多资产 perp 交易所，宏观交易与流动性挖矿已经跑通，并非极早期项目。）, @DecibelTrade（Aptos 上的全链上交易所已成熟，累计成交 100 亿美元、粉丝 2.68 万，且无 mint/预售，属于已上线老项目。）, @Poly_Perps（Polymarket 官方永续产品已在主站上线并持续播报行情，无 mint 或极早期参与名额。）, @QFEX（24/7 股票永续交易所已正式运营，粉丝 1.03 万、推文 752 条，仅有返亏抽奖活动，属于已上线项目。）, @Canborsa_DEX（2021 年建号的成熟 DEX，累计永续成交 1 亿美元，仅有交易竞赛和创作者活动，并非极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3111)：ufNext=748, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
