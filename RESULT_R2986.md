# RESULT R2986

- 时间：2026-12-15 07:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 21.759 -> 21.552 | spendUsdEst≈0.1540
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 732 -> 782 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=80 nonNft=71 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=368, bytes=2811318)

## 新收录 (2 张)

- usemotive｜Motive｜@useMotive｜打新｜focus:false｜links.x=https://x.com/useMotive｜创建仅1天、3推、25粉的极早号，有独立官网与定位并发布图文预告，符合极早期官号预告必收。
- zokanetwork｜ZOKA Quantic｜@zokanetwork｜挖矿｜focus:false｜links.x=https://x.com/zokanetwork｜项目官方自己的很早期账号，主网还没上线，测试网 v4 正在运行，可以免费领 ZKA 参与挖矿。

## 观察 / 拒绝

- watch (2): @inferonai（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期 AI 推理项目官号，已公开提交 $INFR 至 tech.fun 并发项目页、称 soon 上线 $INFAI，仍可参与，按新门槛收录。）, @_pearlcomputer（官号产品（Solana 推理市场）已上线运行，且11-23已预告 pump.fun 代币 points，疑似已发币，不属极早期空窗，先列观察。）
- reject (28): @uncsnipes（个人 KOL/狙击号，仅推 $XMAS、$rings 等二级行情与自称 CTO，非项目官号，无早期首发可参与。）, @FramaTrading（2020年注册的量化交易/研究机构官号，内容为招聘、PostFiat 验证节点与 $GURU 推广，非早期新项目。）, @realfi_co（已上线运行的 RWA 稳定币项目（sUSDrf 市值 $3.2M、APY 10.5%），EVM 已接入，属老项目非极早期首发。）, @Oliver6768（ConvergeAI 创始人个人号，内容是 Covey/Framia 视频生成产品演示，个人号 + AI 产品公司，无代币首发。）, @Topj33t（ThePit 创始人个人号，讨论赔单/跟单数据与 Copy Score 排行榜，属个人号且产品已上线，不入打新。）, @Gkas23（MoonPay 产品负责人个人号，17/21 条为转推，仅偶尔评论 AI/代理基础设施，无项目发射线索。）, @thematt_ross（个人号，刚入职 MTSlive 媒体，推文为时尚/播客/媒体内容，与加密打新无关。）, @schiffygld（Robinhood Chain 上代币和 Pupkins 游戏都在运营，属于已上线游戏项目，不是极早期新盘。）, @bitflow（Stacks 上成熟的老牌 DEX，2022 年就有，产品、活动和代币生态都完整，不是早期新盘。）, @ChopLogsApp（$CHOP 已经在 10 月 7 日公平发射，协议运行了 9 周，多个日志已经上线，属于已发币上线项目。）, @crypto_ninjas（加密货币新闻媒体号，只报道 CAS20 等资讯，不是项目官方号。）, @itl_brazil（这是 Interlink 的巴西地区社区号，不是项目官方号；项目已有 800 万用户，而且 TGE 时间没有官方确认，不属于极早期。）, @LongbowLend（Robinhood Chain 上的借贷协议已经上线多个市场和金库，也有合作方接入，不是极早期新盘。）, @GraniteBTC（这是 2023 年成立的 BTC 借贷协议，产品和积分计划已经运行，不是早期打新。）, @LayerZero_Labs（这是 LayerZero 官方实体账号，只公告增持 ZRO，没有新项目发行，而且已经有代币。）, @axol_io（在 Robinhood Chain 上的代币已经上线，并且已经在 Poloniex 出现；Raxol 运行时也已经发布，不是极早期项目。）, @realninjacat（$NINJACAT 已经发币并上线，在 Robinhood Chain 运营社区、YouTube 和周边，因此不是极早期、仍可参与的项目。）, @caleb_banister（这是 LayerZero Labs 联合创始人的个人账号，没有新项目或新发行预告，个人号不收录。）, @arilitan（这是 LayerZero 前高管的个人账号，近半年只有两条原创内容，没有新项目或新发行预告。）, @VelarBTC（这是比特币生态已发币的老项目，PerpDEX 曾遭攻击，LP 资金被抽干并撤出流动性，因此不是极早期或低风险项目。）, @0x_punisher（这是 KOL 和开发者的个人账号；其 CrawlScan 代币已经发行，并且已经上线持有者分层，不是极早期新发行项目。）, @one_bns（这是 Stacks 上的 BNS 域名身份层项目，2023 年已经上线并已发币运营，不是极早期项目。）, @amiasmg（这是 QED Investors 合伙人的个人账号，推文内容仅为行业观点和转推，没有项目发行信息。）, @QEDInvestors（这是老牌风投机构的官方账号，发布内容为行业报告和播客，不是打新或发射台项目。）, @Bakxys（这是 LayerZero CBO 的个人账号，ATLAS 已经是早期上线产品，属于既有项目动态，不是极早期新发行。）, @ArkadikoFinance（Arkadiko 是 2021 年就上线的 Stacks 稳定币协议，已经发币并稳定运营多年，不是极早期项目。）, @blakecduncan（个人号（Alchemy 员工，前 ZeroDev/Ethereum 基金会），仅发表行业观点与讨论，无项目官号、无任何发行或参与入口，按新收录两条门槛不收录。）, @LoopScale（Solana 上已上线运营的订单簿借贷协议，代币与金库早已运行，属成型老项目而非极早期，且近期出现攻击与金库暂停事件，不符合「极早期、仍可参与」门槛。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2987)：ufNext=782, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
