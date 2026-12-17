# RESULT R3115

- 时间：2026-12-18 00:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 138.418 -> 138.261 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 948 -> 998 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=107 nonNft=94 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2921178)

## 新收录 (3 张)

- supadex｜Supadex｜@supadex_｜打新｜focus:false｜links.x=https://x.com/supadex_｜项目官号自述产品预发布（多市场统一私密账户），12-17 官号发预告「what's coming next, stay tuned」，属极早期且未开盘。
- swanomalyhq｜Swanomaly｜@SwanomalyHQ｜挖矿｜focus:false｜links.x=https://x.com/SwanomalyHQ｜极早期 PoW L1 官号，测试网开放挖矿且明确测试网奖励将映射至主网，仍可参与。
- usearcherapp｜Archer｜@usearcherAPP｜打新｜focus:false｜links.x=https://x.com/usearcherAPP｜Robinhood Chain 链上情报终端 Archer 官号，账号极早期（创建数日），$ARCHER 尚未发行，免费预览已开放、仍可参与。

## 观察 / 拒绝

- watch (2): @whalynxyz（Robinhood Chain 数据看板新号，官网已有但零推文，无任何 mint/白名单线索，仅列观察。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 首个后量子 NFT 市场，官号明确 Genesis 免费 mint 时间且白名单仍开放。）
- reject (29): @StatlyHQ（行情喊单KOL号，推文均为推广他人meme币（$VELOUR、$Miipuvuchi），并非项目官号。）, @arianaelisee（个人生活/社交账号（旧金山派对、可穿戴内容），无任何加密项目或打新预告。）, @amyxlu（个人科研/职业账号（AI 生物、数学），仅为个人观点分享，无项目发行或打新预告。）, @DROPALPHAA（官号原创为 0，纯转推聚合/alpha 号，无项目自述、无官网、无可参与入口。）, @RiolaAdri58499（个人账号，仅 3 条推文（红包视频/表情包），无项目信息与打新预告。）, @ReemarhRee（个人 NFT 爱好者/社区 mod 账号，内容为转述第三方 NFT mint 列表，非项目官号亦无自有发行。）, @moonsonglabs_（成熟区块链工程服务商（机构客户案例、Canton/Taurus 交付），非极早期可参与打新项目。）, @miracleinvxker（创始人对个人账号，内容为观点吐槽与 Stripe 客服抱怨，无项目官号预告与可参与入口。）, @staycloakedxyz（隐私收付款工具（app 与扩展）已上线运营，属基础设施且无 mint/代币/白名单可参与。）, @perptools（DEXTools 官方永续 DEX，Season 2 与 LayerZero ATLAS 已上线运营，属已发行成熟项目。）, @firstholder_eth（捐 gas 替人领免费 NFT 的机器人型账号，铸币日志近千万条，非新项目亦无可参与首发。）, @crypto_ninjas（加密新闻媒体站，日更行业快讯，非项目官号亦无打新动作。）, @swarmiumio（Elysium 黑客松 AI Agent 编排基础设施，仅 dry run 演示，无代币/白名单/mint 可参与。）, @robtmb1（个人主播/KOL 号，已在 Pumpfun 推多个 meme 币，属个人号且已发币。）, @mintmeproject（2018 年起运营的交易所与发币平台，已上线多年，属老项目。）, @Hansaonelysium（零推文、空简介、无官网，无任何项目定位或预告可验证，不构成可收录线索。）, @extendedapp（perp DEX 已上线迁移 Arc，$XTEN 已发行并有回购，非极早期轮次。）, @Bcrypto00（个人 KOL 号推 pump.fun 土狗币与喊单，非项目官方、无早期打新线索。）, @faceofsol（个人 KOL 号，推圈内互动与 $bun 等，非项目官方极早期官号。）, @0rxbt（个人开发者号（aixbt 相关），无原创推、无新项目官方预告。）, @Dog_Planet_ERC（2021 年老项目，多链代币与 NFT 已发行运营，非极早期。）, @pacifica_fi（perp DEX 已上线 Arbitrum 并长期运营，非早期打新。）, @OndoPerps（Ondo 旗下股票永续产品已上线运营，Season 运行中，非极早期。）, @dYdX（知名成熟去中心化交易协议，非早期新项目。）, @dumbnamenumbers（Facet 联合创始人个人号（EIP-8182 作者），非极早期新项目官方官号。）, @edgeX_exchange（已发行 $EDGE 并公布空投与百万级补贴活动，主网 Perp DEX 已成熟运营，非极早期、不可早期参与。）, @fiveoutofnine（个人开发者日常号，推文为生活/技术闲聊，无项目官号预告或可参与早期发行。）, @tradeparagon（Hyperliquid 上的 Power Perp 产品，多市场已上线运行数月，仅为行情与产品更新，非极早期发行。）, @punk4464（个人 NFT 收藏者/KOL 号，推文为 Punk 与行业闲谈，无任何项目官号预告或早期发行。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3116)：ufNext=998, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
