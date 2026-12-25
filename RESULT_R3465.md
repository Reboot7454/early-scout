# RESULT R3465

- 时间：2026-12-25 11:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.801 -> 114.801 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2863 -> 2913 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=2989678)

## 新收录 (2 张)

- oneofusxyz｜ONE OF US｜@oneofusxyz｜打新｜focus:false｜links.x=https://x.com/oneofusxyz｜官号仅 2 条推文、24 粉丝且有独立官网 oneofus.xyz，12-25 发出「2027 年交易日上线」预热帖，属官号自发的极早期预告，无具体钟点仍收录
- jellyterminal｜JellyTerminal｜@jellyterminal｜台子/Meme｜focus:false｜links.x=https://x.com/jellyterminal｜官号今天新建、只有 6 条推文，是 Solana 极早期发射台（台子）；平台已开放且人人可发币参与，官号自己发文确认上线，符合极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @SUPERQURVE（官号 2026-12-24 新建但 0 条推文、无简介无官网，没有任何预告或参与信息，无法确认项目实体）, @arbarbhype（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号 12-24 新建、仅 2 条原创推文的极早期项目号，自述为建立在 @Enter_Elysium 上的套利基础设施；虽无 mint 钟点与白名单信息，按新门槛不因此不收录）
- reject (30): @sco8tio（个人成长/涨粉日记与生活分享账号，与加密项目打新无关）, @itsgleninnit（Payward/Ink 从业者个人 KOL 账号，仅以传闻口吻提及「coming soon」，非项目官号）, @AnikiCrypto（印尼语个人行情/LP 与定投日记类内容账号，无项目发行信息）, @codyreim247（美国亚利桑那州议员个人政治账号，与加密打新无关）, @chiefgrug（Nockchain 运营/NatCompute 创始人个人号，非新项目官号，无打新预告）, @adamcandoit（MIT AI 安全研究者个人号，内容为学术与 AcademicEvals，非加密打新）, @StephenLCasper（哈佛助理教授个人号，AI 政策与论文讨论，与加密打新无关）, @fluxinkxyz（$FLUX 已于今日发币上线，CA 与 Dex Paid 均已公开；该产品实质是 Solana 到 Ink 的跨链桥基础设施，不属于可参与的早期打新。）, @streetethics_（这是音乐厂牌与播客账号，并非加密打新项目。）, @zodl_app（这是 Zcash 官方钱包的成熟产品账号，拥有 2.2 万关注，正在发布 3.24 版本更新，不是极早期打新。）, @ApexRisingio（这是多链 DEX 加借贷和 NFT Hub 的成体项目，$APEX 早已流通，多个产品同时上线，不属于极早期打新。）, @kaepora（这是密码学者 Nadim Kobeissi 的个人号，内容为论文与行业评论，属于个人 KOL 号，不予收录。）, @commonwarexyz（这是通用密码学或共识基础库项目，主要转推链接，没有代币或募集迹象，属于基础设施，不在收录范围。）, @Dialectic_Group（这是加密投资机构和研究机构，推文内容为 DeFi Bench 与 AI 交易展示，不是极早期打新项目。）, @hryhorii77（这是个人开发者账号，正在做 Base 上的代币化股票产品 afterbook，没有独立代币募集，属于个人号加基础设施。）, @PairSync（这是美股与加密永续合约的配对交易数据服务，属于股票行情和数据类产品，已有成品且没有代币发行，不予收录。）, @Rocket_Swap_（2023年成立的老牌DEX，产品与流动性已长期运营，非极早期新项目）, @futurestar（娱乐品牌账号，全为转推、无原创，与加密打新无关）, @Checker1crypto（后量子/隐私赛道研究解读型KOL媒体号，纯科普解读不收）, @Cokobar（伦敦活动策划/票务公司账号，与加密打新无关）, @0xOmnia（个人/投资人账号评论Elysium进展，非Elysium官方号）, @drdavecoin（BAYC持有者个人NFT收藏号，非项目官方）, @bitcoin2themars（TapeOut社区KOL个人号，非TapeOut官方，生态已发币）, @Avimanyutwt（个人号，仅AI模型与玩梗内容，无明确未上线加密项目）, @ai2humannetwork（AI验证层项目已发币上线约4.5个月，近期停更，非极早期）, @Riyad_X1（Web3社区版主/KOL个人号，非项目官方）, @HODLonAnubis（Anubis链上$HODL memecoin官推，代币已上线交易，非极早期未发行项目，无新mint/预售可参与。）, @biu_X（个人KOL号，主要转述TapeOut和$BEM，不是项目官方账号，无新发行或可参与机会。）, @tactical_nook（AI研究者个人账号，讨论KV-cache压缩等技术话题，非加密项目官号，无打新或预售信息。）, @EMPEROR158519（TapeOut生态社区个人号，整理月报与TapeWiki，非项目官方账号，无新增极早期打新机会。）
- 404/失效 (3): @twinlockfun, @Robinhoodminers, @Craigmayc2026
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3466)：ufNext=2913, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
