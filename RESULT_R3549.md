# RESULT R3549

- 时间：2026-12-27 05:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 126（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 113.362 -> 113.357 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 829 -> 879 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=16 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=33)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2984479)

## 新收录 (1 张)

- pyopyopyo410｜PYO (pyopyopyopyo)｜@pyopyopyo410｜台子/Meme｜focus:false｜links.x=https://x.com/pyopyopyo410｜极早期自有 PYO meme NFT 品牌官号，正办免费 NFT 赠送，仍可参与。

## 观察 / 拒绝

- watch (3): @phasmdotfun（12-26 新建、定位清楚但 0 条推文，无任何官号预告或参与入口，先观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS(DogeEVM) 官方背书生态的极早期发射台官号，testnet 已全面开放可创建并交易代币，仍可参与）, @0xOmnia（Kinetiq/Elysium 团队成员个人号，非项目官号，无自有 mint/预售节点，仅提供测试网生态信号）
- reject (23): @0xLurpis（个人 KOL 观点号，无自有项目官号预告或 mint 参与入口。）, @NFTNovaHQ（抽奖/CM 个人号，仅为他人项目做 GTD 抽奖，非项目官号。）, @DipaWeb3（KOL/CM 抽奖号，内容为他人项目 GTD 抽奖，非项目官号。）, @KayonNew19（NFT 研究员个人号，内容为参与/转发他人 mint，无自有项目官号预告。）, @Hey_Nahid_（内容创作者/KOL 个人号，软文推广为主，无项目官号预告。）, @celar_cc（极早期但属机密计算基础设施，且无代币/mint/参与入口，按规则不收。）, @salekper（创始人个人号，0 条原创推文，无任何预告或参与入口。）, @mas_0xx（个人社区成员/meme 交易号，无项目官号预告或参与入口。）, @lakzonevn（第三方每日 mint 日历/聚合号，内容是替别的项目排 mint 时间，自身非项目官号且为 2024 年老号，不建卡）, @CrawlScan_（已上线并已发币的持币分级扫描工具（40 万+ 扫描、Token Tiers live），属成熟工具/基础设施，非极早期可参与打新）, @Debot_Official（2021 年成立的成熟 DEX 交易工具官号，内容为钱包/跟单功能迭代与线下活动，老项目非极早期）, @fibonacki（个人 KOL 号（3 万粉、5.6 万推），内容为 meme 吐槽与喊单，非项目官号）, @spockwoz（创始人个人号，$CORPUS 代币已存在且 agent 产品已上线运行（14k 次运行），非极早期仍可参与阶段）, @EMPEROR158519（个人分析师/社区成员号（bio 写 Crypto Analysts），只是评论 TapeOut 上的 Chipet，非项目官号）, @SolguruNFT（NFT 分析师个人号（1.5 万粉、2022 年老号），内容为观点与抽奖推广，非极早期项目官号）, @JITUI_Bnb（BNB 链个人交易 KOL（1.4 万推），内容为行情解读与喊单，非项目官号）, @UltraHardMoney（比特币/货币经济学内容科普号，无任何打新或实体 PoW 挖矿可参与项目）, @xing8047（个人观点号，仅转推为主、原创 1 条外链，无项目官网与任何可参与动作）, @guduchaobi1015（个人交易员感悟与行情吐槽，无项目身份、无 mint/预售信息）, @MonikaWiesak（历史/政治作者个人号，内容全为 JFK 史料与播客，与加密无关）, @DefinitiveFi（既有跨链交易终端官号，产品已上线运营，无早期 mint/预售可参与）, @0xCat_Crypto（Debot 团队成员/宣发号，推广已上线产品与抽奖，非新项目官号）, @Deestar（个人视角的行情/空投点评 KOL，非任何项目官号，无自有 mint 预告）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3550)：ufNext=879, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
