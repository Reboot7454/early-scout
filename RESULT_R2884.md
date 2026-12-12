# RESULT R2884

- 时间：2026-12-13 04:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 40.517 -> 40.356 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1866 -> 1916 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=88 nonNft=79 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=437, bytes=2999629)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @greatpeteX（作者本人在做 Robinhood 链免费 mint，仍是个人号；官号 @RobinMoomis 才是收录对象，应改抓该号。）, @unvault（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号正在进行的First Class Frenchies NFT预铸可参与，属早期打新）
- reject (28): @Debot_Official（已是成熟在营交易终端（5000+ 推、1.8 万粉），非极早期项目，预告帖只是产品更新。）, @eCalmAlpha（NFT 门控交易群，原创仅 3 条且全为 Banana/Axiom 返佣链接，无自有打新项目。）, @kubimensah（Titan Builder/Gattaca CEO 个人技术号，属区块构建基础设施，与打新无关。）, @JReedRosenthal（Index Industries CEO 个人号，内容是宏观与指数化观点，无任何新项目预告。）, @Rjected（Tempo 工程师个人技术号，20 条中 19 条转推，无项目发行动作。）, @wolfqing（个人副业 AI 产品记录 + AI 绘图 prompt 分享号，无链上打新项目。）, @0xjoshglobal（个人 AI×crypto 访谈/随笔号，无自有项目与发行时间。）, @0xtanishk（Tempo 核心开发者个人技术号，讨论账户抽象与签名，非打新项目。）, @0xb17z（Coinbase AI 平台员工个人号，仅 1 条原创且为表情，无项目线索。）, @BreathOfEstova（像素MMORPG已在Monad公开测试上线，属已上线游戏而非早期打新）, @crypto_ninjas（新闻研究媒体号，仅科普解读CAS20等资讯，按规则媒体号不收）, @DeVinci__Bot（Elysium等链的喊单/打新播报机器人，非项目官方发行主体）, @GuanacoFi（BCH上已上线运行的DEX，产品成熟，非极早期打新）, @playcambria（浏览器MMO，$RSGP已发币上线交易，属已上线游戏）, @rwaperp（RWA永续平台已运营并进入reduce-only收缩，非早期可参与）, @Payward（Kraken母公司企业号，成熟机构非早期项目）, @PuffinHubx（ICP上PUFFIN代币及生态已上线多年，代币早已发行）, @caleb_banister（LayerZero联创个人账号，非项目官方发行）, @arilitan（个人账号（前 LayerZero COO），无项目发行或可参与打新信息。）, @amiasmg（QED 合伙人的个人号，讨论 fintech 与 AI，无早期项目发行。）, @QEDInvestors（老牌 fintech 风投机构官号，非打新项目方。）, @qivaliseu（受 MiCA 监管的欧元稳定币发行方，仅限选定合作方接入，2027 年才向公众开放。）, @Bakxys（LayerZero CBO 个人号，宣传 ATLAS 等已上线基础设施，无早期打新。）, @LayerZero_Labs（LayerZero 公司号，内容为用资金回购 ZRO，ZRO 早已上线。）, @blakecduncan（Alchemy 工程师个人号，讨论密码学与政策，无项目发行。）, @LoopScale（Solana 上已上线的借贷协议，近期以风控暂停为主，非极早期发行。）, @HalseyHuth（MoonPay/PayBox 成员个人号，输出 AI agent 观点，无早期项目发行。）, @PayBox（面向 AI agent 的钱包与卡产品，iOS/Android/Web 均已上线，非极早期发行。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2885)：ufNext=1916, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
