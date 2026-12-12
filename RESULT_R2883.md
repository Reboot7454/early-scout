# RESULT R2883

- 时间：2026-12-13 04:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 46）
- GetXAPI: balance_total 40.684 -> 40.531 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1816 -> 1866 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=65 | keywordSentToDs=13 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=437, bytes=2999474)

## 新收录 (1 张)

- skeletalapes｜Skeletal Ape Society｜@SkeletalApes｜打新｜focus:false｜links.x=https://x.com/SkeletalApes｜极早期全链上像素猿 NFT，官号公布 2027 mint 及近 2000 免费名额，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (22): @sfxnz（个人 AI 开发者号，无项目代币或 mint 预告，非打新标的。）, @Debot_Official（2021 年起运营的成熟链上交易终端，非极早期、非新 mint 项目。）, @eCalmAlpha（NFT 门槛的交易 alpha 群，多数为转推，无新项目 mint 预告。）, @thib0ault（Polymarket 合作岗位的个人号，无自发项目或 mint。）, @kubimensah（Titan/Gattaca 创始人个人号，基础设施方向，非极早期打新。）, @JReedRosenthal（Index Industries CEO 个人号，RWA 指数话题，无打新动作。）, @Rjected（tempo 工程岗个人号，几乎无原创，无打新预告。）, @wolfqing（AI 产品/生图个人号，讨论融资与 prompt，无项目 mint。）, @0xjoshglobal（个人加密话题号，转推与闲聊为主，无自发项目或 mint。）, @BreathOfEstova（像素 MMORPG 游戏已 Public Alpha 上线，游戏类且已运行不属打新。）, @crypto_ninjas（加密新闻媒体号，只解读 CAS20 等标准，按规则媒体/KOL 不收。）, @DeVinci__Bot（Elysium/Solana 上的喊单机器人工具，无自身代币或部署，属基础设施。）, @playcambria（$RSGP 已上线并可在 OpenSea/Aerodrome 交易，老项目不属极早期。）, @rwaperp（RWA 永续合约交易台，已进入 reduce-only 暂停期，非打新发行。）, @Payward（Kraken 母公司级老牌金融基础设施，非极早期项目。）, @PuffinHubx（PUFFIN 代币、NFT、质押均已上线运行，属已发币老项目+游戏。）, @unvault（已是运营中的跨链 NFT 市场/发射平台，2024 年老号，非极早期。）, @flarememecoins（Flare meme 币数据看板/资讯号，属分析工具非项目发行。）, @qivaliseu（欧洲银行联合欧元稳定币，白皮书刚发布但仅限合作方，无公开参与通道。）, @Anchorage（2018 年成立的老牌合规托管巨头，非极早期项目，官号无 mint/预售/参与入口，仅政策与安全宣传。）, @RWA_xyz（代币化 RWA 数据看板平台，2022 年成立，官号仅合作与数据公告，无极早期打新/预售。）, @Ente（零推文、零关注、无简介的个人号，无任何项目信息，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2884)：ufNext=1866, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
