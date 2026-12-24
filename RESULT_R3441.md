# RESULT R3441

- 时间：2026-12-24 22:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.134 -> 115.128 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1663 -> 1713 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2972757)

## 新收录 (3 张)

- erc410gone｜ERC-410｜@ERC410GONE｜台子/Meme｜focus:false｜links.x=https://x.com/ERC410GONE｜BNB Chain极早期发射台官号（27粉/7推/建号数日），机制新颖且仍处参与初期，属极早期发射台收录。
- onfuzzyio｜Fuzzy｜@onfuzzyio｜打新｜focus:false｜links.x=https://x.com/onfuzzyio｜项目自己的官方号，2026-12-23 新建、248 关注、0 推，配独立官网 onfuzzy.io；Solana 上 3,333 枚 fuzzy 资产待 AI 挖取，极早期且仍可参与
- dowserhq｜Dowser｜@dowserhq｜Elysium 生态｜focus:false｜links.x=https://x.com/dowserhq｜极早期官号（5粉/4关注/26推），明确宣布 Dowser 已在 Elysium 主网上线并附 demo 与官网，仍可参与，非第三方提及。

## 观察 / 拒绝

- watch (0): 无
- reject (31): @stehendie（个人KOL晒单号，仅有持仓/收益分享，无项目官方预告，非极早期新项目。）, @clanker_world（成熟发币平台老号（57047推/3.7万粉），已上线运行，非极早期打新。）, @ethenaintra（个人矿工/中文KOL号，内容为BNT挖矿收益测算与ZADI讨论，非项目官方账号。）, @0ctochan（Kraken品牌大使个人号，仅生活/活动照片，无项目打新线索。）, @BlotWTF（$BLOT代币已发币上线且产品运行中（farm BLP/质押），非未开盘极早期项目；官号时间线无原创预告。）, @GerardGamba（聪明钱个人KOL号，仅转发评论他人代币（imaginegamelabs、404Inscribe等），非项目官方账号。）, @Jackisnotinabox（个人账号（inkonchain/Nado员工身份），推文为个人动态与产品推广，非项目官方号。）, @TokyoFuturo（AI代理经济/GameFi项目，$ZENI已上线发币并每日结算，属游戏与已上线项目，非未开盘打新。）, @MGGA_BSC（2014年老账号中文梗/闲聊号，内容为病毒热点与「SAVE」蹭梗，非官方极早期项目。）, @launch（2010 年成立的 Jason 创业加速器，属风投/创业申请而非加密打新，且非极早期）, @Poly_Perps（Polymarket 永续合约产品已正式上线运营并做活动，非极早期打新）, @zodl_app（Zcash 官方钱包已上线多年、版本迭代更新，非极早期项目）, @QFEX（股票/商品永续合约交易所已稳定运营，提供推荐返佣而非一级发行）, @extendedapp（永续 DEX 已上线且 XTEN 空投已发放并开始回购，属成熟项目）, @popdex_（永续 DEX 已运营并连续举办交易赛/大使计划，非早期打新）, @kaepora（个人号（密码学家 Nadim Kobeissi），非项目官方发行号）, @commonwarexyz（底层加密库/基础设施项目，推文多为外链，无发行或参与线索）, @mintmeproject（2018 年起运营的老交易平台，内容是上币流水公告）, @Vexlorebot（量子抗性链+钱包属基础设施，且代币已在 Solana/pump 上线，非新打新）, @Dialectic_Group（老牌加密投资机构官号（2020 年创建、6009 关注），内容是 DeFi Bench/研究宣传，无新代币发行或参与型打新动作）, @hryhorii77（个人号（Greg），推文 10 万+ 以 Base 生态闲聊为主，afterbook 为第三方应用推广，非项目官方打新号）, @PairSync（美股/欧股/印度股统计套利数据服务，面向 AI 模型提供配对数据，非加密打新或发射类项目）, @RGBMap_（RGB 资产开放注册表/数据可用性协议，属于基础设施与知识科普，账号 2018 年创建，无代币发行或 mint 参与入口）, @kaleidoswap（Bitcoin 层跨层兑换钱包/扩展产品，1.0 已开源上线，属已交付的产品型基础设施，无新币发行或打新参与）, @dotstoreio（AI 应用商店/应用上架平台（非加密代币发射），无代币发行、无 mint 或预售参与机制）, @GhostOnTON（TON 上的 memecoin 已发币上线（官号已公布 CA、FishPad 已发射并进入市值目标阶段），非未开盘的极早期参与机会）, @ApexRisingio（2024 年起的老项目，$APEX 早已流通，自建 Launchpad 已上线 Cronos（Base 待上），属已上线多链 DEX 台子，无新发行参与入口）, @Cokobar（伦敦线下活动推广/票务号（Detty December、音乐节卖票），与加密打新无关）, @surfcardano（Cardano 上已上线运营的借贷 dApp（自述 #1 TVL、625 笔在贷），非极早期打新，仅 V2 测试网进度更新，无 mint/预售。）, @RGB_Bitcoin（RGB 协议官方资讯号，内容为协议版本发布、Bug Bounty 与社区访谈，属基础设施且非极早期，无代币首发。）, @EMPEROR158519（个人号（bio 自称 Crypto Analysts，转推为主），内容为 TapeOut 社区宣传与个人链上日记，非项目官方推特。）
- 404/失效 (2): @https, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3442)：ufNext=1713, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
