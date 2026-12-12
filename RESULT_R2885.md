# RESULT R2885

- 时间：2026-12-13 05:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 40.341 -> 40.186 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1916 -> 1966 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=66 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=437, bytes=2999744)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @greatpeteX（个人 builder 号自述将在 Robinhood 链做免费 mint 并开 GTD 白名单，但项目官号是 @RobinMoomis，需该官号自己发预告才建卡。）
- reject (24): @WhatMathMeans（理论物理学家个人号，只发物理论文与科普，非加密项目、无任何发行或参与入口。）, @RonMiasnik（个人号，仅“early days”“just getting started”等空话，无项目名、官网或任何可参与动作。）, @Debot_Official（已上线成熟的链上交易终端（5036 推、Web/App/Telegram 全量运营），“Something new”属常规产品迭代，非极早期打新。）, @eCalmAlpha（NFT 门控交易社群，原创推文停留在 5 月且全为交易喊单/返佣链接，无新发行计划。）, @Rjected（Tempo 工程师个人技术号，仅一条段子推文，属基础设施开发者非项目官号。）, @wolfqing（中文个人副业记录号，内容为 AI 生图与融资新闻解读，无任何项目发行或参与入口。）, @0xjoshglobal（个人号，讨论 AI agent 交易与访谈节目，无自有项目发行与可参与额度。）, @0xtanishk（Tempo 核心开发者个人号，只发可配置账户/签名算法等技术讨论，属基础设施非打新官号。）, @0xb17z（Coinbase AI 平台员工个人号，近一年仅一条 emoji 推文，无项目与发行信息。）, @BreathOfEstova（Monad 上的像素 MMORPG，Public Alpha 已上线且免费畅玩，属游戏非打新。）, @GuanacoFi（BCH 上已上线的原生 DEX，v1.4.0 含 Launchpad，成熟项目非极早期。）, @crypto_ninjas（加密新闻研究媒体号，转发报道 CAS20 等标准，属媒体非项目官号。）, @DeVinci__Bot（Elysium/Robinhood/Solana 上的规则化喊单机器人，是对已发币代币做信号，非新发射。）, @playcambria（浏览器 MMO，$RSGP 已上线并可交易，属游戏且非极早期。）, @NoosProtocol（AI Agent 结算层，NOOS 代币已上线有排放与销毁，成熟非极早期。）, @rwaperp（RWA 永续合约已上线并进入 reduce-only，成熟产品非极早期打新。）, @Payward（Kraken 母公司，多资产金融集团，属大型成熟机构非早期项目。）, @PuffinHubx（ICP 上已发币 meme（自带 LP 与回购销毁），代币已上线非极早期新发射。）, @unvault（跨链 NFT 市场与发行平台已成熟，当前是合作方 FCF 预铸，非自身新代币发射。）, @flarememecoins（Flare meme 币数据播报/科普号，非项目官号，无 mint、无白名单、无任何可参与入口。）, @qivaliseu（欧洲银行联合的欧元稳定币（EURqi）机构项目，MiCA 白皮书刚发但仅限指定合作方接入，公开上市排到 2027，公众无早期参与口。）, @Anchorage（Anchorage Digital 为 2018 年起的老牌合规托管银行，属基础设施巨头，无早期打新可言。）, @RWA_xyz（RWA.xyz 是 2022 年起的 RWA 数据看板/合规合作平台，非可参与发行的早期项目。）, @Ente（零推文、零关注者互关、无简介无官网的个人号，无任何项目或可参与信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2886)：ufNext=1966, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
