# RESULT R3134

- 时间：2026-12-18 10:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 135.055 -> 134.908 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1898 -> 1948 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2928082)

## 新收录 (3 张)

- voxelbuns｜Voxel Buns｜@VoxelBuns｜打新｜focus:false｜links.x=https://x.com/VoxelBuns｜官方账号发布于 2026-12-18，推文句子「Free Mint Tomoroow. First 111 wallet.」明确提到免费 mint，属于极早期、仍可参与的项目，且已在 Robinhood Chain 上发布。
- wooblz-rh｜Wooblz｜@Wooblz_rh｜打新｜focus:false｜links.x=https://x.com/Wooblz_rh｜官方账号于 2026-12-16 新创建，连续发图片预热并写「Coming soon on Robinhood Chain」，有明确项目定位和官网级叙事，符合极早期官方账号预告的收录条件。
- pensfamilyfun｜Pens Family｜@Pensfamilyfun｜打新｜focus:false｜links.x=https://x.com/Pensfamilyfun｜Ink 上发行平台的官方账号处于上线前阶段，$PENS 创世 ERC-404 尚未开卖，文档已公开，并有 30 枚 NFT 空投活动，仍可参与。

## 观察 / 拒绝

- watch (3): @flatbits_qbit（项目为 Qbit 上 PINS/P2MR 的 10K 全链上 PFP，但铸写（10K 全部完成于 block 161,949~161,971）已结束，一级市场不再可参与，仅留二级观察。）, @nftsupply（账号 0 推文、0 关注、10 粉丝，无官网、无定位、无任何预告媒体内容，无法证实项目存在，暂列观察。）, @variance_xyz（官方账号自称「全球首个 Gambling 2.0 区块链」且有独立官网，但 0 条推文、无任何开盘或参与方式，赌博类高风险，暂列观察。）
- reject (28): @pins_qbit（PINS 是开源铭文标准与参考工具（Spec/Inscriber/Indexer/Explorer），已上主网且无代币或 mint 参与入口，属于基础设施而非可参与的打新项目。）, @RiolaAdri58499（个人中文账号，简介为鸡汤文案、推文为红包/换号抱怨与动图，无项目、无官网、无代币或 mint 线索。）, @kboysen（个人账号（2959 推、2009 年创建），主要做科技公司沟通顾问与播客，内容为生活/职场随想，非加密项目官方账号。）, @griffinjack（个人账号，内容为 AI agent 与社会观察评论（投资人视角），并非项目官方账号，无币种、无 mint 或预售线索。）, @RamsesExchange（成熟多链DEX，已上线运营多年，非极早期项目。）, @perptools（DEXTools官方永续DEX，已上线成熟产品，非极早期。）, @Tokenized99（个人挖矿推广/KOL号，非项目官号。）, @crypto_ninjas（新闻媒体号，非项目官号，不收录。）, @LayerZero_Labs（LayerZero Labs官方实体，已发币ZRO，老项目。）, @MynerBtcMining（已发币MBTC并在Raydium上线，非极早期。）, @caleb_banister（LayerZero联合创始人个人号，非项目官号。）, @DogiDrc20（2023年已发币的DRC20老项目，非极早期。）, @DEFADE_（已上线运营的Solana信号/扫描工具，非极早期打新项目。）, @arilitan（个人号，非项目官号。）, @elyview_（Elysium 区块浏览器/看板工具，最近发文已公布代币 CA 并称 live，属已发币上线的基础设施类，不是仍可参与的打新阶段。）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech/风投观点，无项目方官号或打新发售信息。）, @QEDInvestors（老牌 fintech 风投机构号，内容为行业研报与播客，无任何打新、发射或早期可参与事项。）, @Bakxys（LayerZero Labs CBO 个人号，以转推和观点为主，不是新项目官号，LayerZero/ATLAS 已上线且属成熟项目。）, @blakecduncan（Alchemy 工程师个人号，内容为后量子签名、EVM infra 讨论，属个人/基础设施，无打新事项。）, @LoopScale（Solana 订单簿借贷协议官号，产品与金库已大规模上线运营，属成熟 DeFi 基础设施，非极早期打新。）, @HalseyHuth（个人账号（MoonPay/超级团队游骑兵），内容为项目点评与招聘推荐，非任一发行方官号。）, @PayBox（AI Agent 钱包产品已正式上架 iOS/Android/Desktop/Web，45k 粉丝、1348 条推文，属成熟运营项目，非极早期打新。）, @ApyPulsePro（DeFi 收益率数据分析/媒体号，发布 APY、TVL 与稳定币结构解读，非项目方官号也无打新发售。）, @omniriskio（加密风险情报内容号，3565 条推文持续发分析串，产品已上线，非极早期发射项目。）, @OrdDropz（2025-11 已上线的 Ordinals 发射台/聚合平台，近 10 万推且几乎全为转发他人拍卖，属老项目+基础设施，非极早期，当前无官号自宣的自家新 mint 预告。）, @conduitxyz（31.5k 粉的企业级区块链部署基础设施，2022 年至今已服务 Plume/Polygon/Ronin 等主网，属成长期基础设施，不满足极早期与仍可参与。）, @envio_indexer（4.4k 粉的成熟索引/数据基础设施（HyperIndex、HyperRPC、Envio Cloud 付费方案），已上线运营两年以上，无新代币或 mint 预告。）, @ryanzarick（LayerZero Labs CTO 个人号，内容为 Zero/ATLAS 后量子路线观点，个人号按规则不收；相关项目主体 @LayerZero_Labs 亦为成熟项目而非极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3135)：ufNext=1948, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
