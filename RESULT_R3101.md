# RESULT R3101

- 时间：2026-12-17 17:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 141.074 -> 140.895 | spendUsdEst≈0.1540
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 248 -> 298 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=59 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2927659)

## 新收录 (6 张)

- smolemaru｜Primordia｜@smolemaru｜打新｜focus:false｜links.x=https://x.com/smolemaru｜创作者官号自己预告新项目 Primordia：Token 和 NFT 独家在 Ink 上发行，发布全链上生命模拟视频；开盘日 TBA（待定），仍可参与。
- hiddenokapis｜Hidden Okapis｜@HiddenOkapis｜打新｜focus:false｜links.x=https://x.com/HiddenOkapis｜极早期 NFT 官方账号：5,555 只 Okapi，已开始收集 FCFS 前 200 个钱包，并称 mint 细节将在之后公布。
- epochmachine｜Epoch Machine｜@epochmachine｜打新｜focus:false｜links.x=https://x.com/epochmachine｜账号创建仅 2 天，$EPOCH 刚完成迁移，官方连续发布可逆计算与 Solana 回放演示，属于极早期且可链上参与。
- stratosdotcash｜STRATOS｜@stratosdotcash｜打新｜focus:false｜links.x=https://x.com/stratosdotcash｜$STRATOS 刚在 Robinhood Chain 上线，平台采用 waitlist 制并将在明天关闭，平台本身仍可参与。
- vantixagents｜VantixAgents｜@VantixAgents｜打新｜focus:false｜links.x=https://x.com/VantixAgents｜账号创建仅 2 天，$vantixAI 刚在 Robinhood Chain 上线，AI 交易代理产品仍在极早期，可参与。
- soterialabs2025｜Soteria Labs｜@SoteriaLabs2025｜挖矿｜focus:false｜links.x=https://x.com/SoteriaLabs2025｜官方账号仅 100 粉丝、37 条推文，12-15 刚开放 Public Beta，AutoVault 金库现在即可存入参与，属极早期仍可参与项目。

## 观察 / 拒绝

- watch (1): @MuseByMonday（艺术家个人号介绍 @projpharos SZN ONE 制作进展；目前仅展示视觉与设定图，尚未公布可参与的 mint 或白名单入口。）
- reject (26): @4rdiansyahh（印尼语 LP 与 DLMM 教学的内容创作者个人号，没有项目或代币发行线索。）, @EvilPanda（Meteora DLMM 流动性提供者个人交易员号，仅分享行情与个人机器人，并非项目官方号。）, @novariscrop（加密资产兑换法币的出金产品已在运行，累计 117 笔出金，$NOVA 代币也已在 pump 上线，不属于极早期打新。）, @olayiwolabuilds（个人开发者的日常生活账号，推文是聊天内容和零散视频，没有项目发行或可参与的线索。）, @near_intents（成熟跨链意图协议，已上线并持续集成钱包/聚合器，非极早期打新项目。）, @perptools（2024 年起已上线的 perp DEX，现运行 Season 2 积分，非极早期且无新发窗口。）, @crypto_ninjas（加密新闻研究媒体号，非项目官方发行方，不收。）, @ShieldedLabs（Zcash 独立开发机构/基础设施组织，非早期打新项目。）, @extendedapp（XTEN 已发币并在 Arc 迁移运营买回销毁，属已上线老项目。）, @pacifica_fi（已在 Arbitrum 主网上线运营并持续积分活动，非极早期。）, @OndoPerps（Ondo 旗下已上线 perp 产品且 Season 1/2 奖励发放中，非早期。）, @dYdX（头部成熟永续协议与公链，非极早期打新项目。）, @edgeX_exchange（已上线交易所并发放空投/复制交易活动，属老项目。）, @tradeparagon（Power Perps 已在 Hyperliquid 上线交易数月，非极早期。）, @popdex_（已上线运营三个月的成熟 Perp DEX，有 $1B 交易量与奖励活动，非极早期。）, @risextrade（2023 年成立、已上线多资产永续的成熟交易所，非极早期。）, @PhoenixTrade（2023 年成立的 Solana 永续交易所，已上线 100+ 资产，非极早期。）, @bulktrade（2024 年成立、已上线运营的永续交易所，非极早期。）, @DecibelTrade（2025 年成立、已上线并达 $10B 交易量的成熟交易所，非极早期。）, @Poly_Perps（Polymarket 旗下已上线产品，非极早期独立项目。）, @QFEX（2025 年成立、已上线运营的永续交易所，非极早期。）, @Canborsa_DEX（2021 年成立、已达 $100M 交易量的成熟 DEX，非极早期。）, @MonacoTrading（2025 年成立、已达 $100M 交易量的成熟平台，非极早期。）, @ekidenfi（2025 年成立、已上线 V2 并运营的 Canton 永续平台，非极早期。）, @Hertzflow_xyz（官方账号已上主网、三轮测试季结束，属已上线运营的 perp DEX 老项目，非极早期新发行，也无首次可参与机会。）, @floraforms（2024 年 Bitcoin Ordinals 艺术系列已在 Magic Eden 流通，属已上线老项目，且久无新发售或预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3102)：ufNext=298, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
