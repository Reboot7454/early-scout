# RESULT R3009

- 时间：2026-12-15 19:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 15.756 -> 15.56 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1882 -> 1932 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=49 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2808217)

## 新收录 (1 张)

- usethornpad｜Thorn｜@usethornpad｜台子/Meme｜focus:false｜links.x=https://x.com/usethornpad｜极早期发射台官号仅 3 条推文、粉丝 48，官网和介绍视频已发布，主打开放参与，符合极早期官号预告的收录条件。

## 观察 / 拒绝

- watch (5): @valuedotmarket（这是零推文、无官网、5粉丝的新号；无法确认是否为官方项目，也无可参与动作，先列为观察。）, @abitzamines（这是个人号替BloxBroker宣传NFT铸造（mint在数日后）；它不是项目官号，因此列观察、不建卡。）, @1timecash（这是新建的支付基础设施号（零推文），暂无任何公告或参与入口；先列为观察，等官号发声再判断。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: PAWUP 官号极早期（建号 2026-11-11、仅 2 条原创、27 粉、fwing 13）已发布预告视频，定位为 DogeOS 上可编程代币发射台，获得 @DogeOS 背书并处于测试网阶段，仍可参与；按极早期官号预告必收条款收录。）, @GIWA_by_Upbit（Upbit 旗下 OP Stack 链，目前仅有测试网，主网尚未上线且无公开参与入口或发币计划，仍需等待进一步信号。）
- reject (21): @0xZerah（这是个人Meme喊单KOL账号，有付费小群，不是项目官方推特，也没有可参与打新动作。）, @0xpips_（这是个人账号且没有原创内容（17条全是转推），并且不是项目官方推特。）, @nova_popstar（这是个人歌手账号，pump.fun代币已上线；12月发的是歌曲，不是代币发行。）, @havelaw11（这是个人韩文宏观/空投KOL账号，发二手信息和日程整理，不是项目官方推特。）, @adam__xyz（这是AI创业者个人账号，没有项目官方打新、代币或白名单动作。）, @yubotHQ（这是AI助手产品官号，属于应用/基础设施；没有代币发行，也没有mint、白名单等可参与入口。）, @explabsai（这是YC系开源AI网关基础设施官号；没有代币发行，也没有打新或白名单参与入口。）, @CanaryFunds（Canary Capital 是已发行多只 ETF（INJC、XRPC、HBR）的老牌发行商，$INJC 已在纳斯达克上市，属于已上线老项目，既非极早期项目，也没有仍可参与的新发行窗口。）, @EkuboProtocol（Ekubo 是 Starknet 上老牌 AMM 基础设施（2023 年建号、EKUBO 代币已流通），当前推文仅为 LP 激励与私有兑换功能更新，属于老项目、已上线的 DeFi。）, @crypto_ninjas（CryptoNinjas 是纯新闻/研究媒体号，广泛转载行情与行业新闻，不属于项目官号，也没有任何可参与的发行或 mint。）, @circuitxtrade（CircuitX 虽然建号仅 10 天，但代币已部署并流通，现货和永续市场已上线，成交量突破 100 万美元并执行回购；属于已发币上线的基础设施，不符合“极早期且仍可参与”的收录门槛。）, @vesuxyz（Vesu 是 Starknet 上运行多年的借贷协议，近期推文只涉及 BTC 借贷激励和不安全事故处理；属于老项目、已上线 DeFi，并非新发射标的。）, @TomatooKingdom（TomatooKingdom 是 2022 年起持续发行的跨链 NFT/文创收藏项目（Fractal CAT721、XRPL、LINE 贴纸、Kindle 书），多个合集已 Mint Out，属于已发行老项目，并非可参与的早期打新。）, @trovesfi（Troves 是 2024 年起的 Starknet 收益策略协议，10 月底遭遇漏洞攻击，此后推文仅为被盗追偿和暂停金库的进展说明；属于老项目、已上线且处于事故善后阶段，并非打新标的。）, @CryptoWax_NxS（CryptoWax 是链上文化类 NFT 小店加每日比特币区块数据播报账号，商品已在 sprunger.shop 正常销售（如 Block 979-797 明码 19.97 美元），属已上线零售项目而非早期新发行。）, @PinkBrains_io（Pink Brains 是由 DefiIgnas 等人创办的 DeFi 内容和研究工作室，主要发布周报和文章转推，属于媒体与 KOL 属性，没有自身项目的打新或可参与机会。）, @DoShiPepe（代币已上线，CA 已在推特公开，并连续多日上涨，属于已发币上线项目，不收。）, @perptools（DEXTools 旗下成熟永续合约 DEX，官号 5.5 万粉丝，产品已上线运营，属成熟项目。）, @Re7Labs（2021 年成立的 DeFi 金库管理团队，多个金库已上线产生收益，属于成熟项目。）, @elenalin01（个人 KOL 和内容创作者账号，以行情解读和项目点评为主，不属于项目官号。）, @xing8047（个人号和游戏推广号，内容主要是用游戏链接拉新和返佣招募，不属于早期打新标的。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3010)：ufNext=1932, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
