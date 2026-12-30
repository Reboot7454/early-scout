# RESULT R3713

- 时间：2026-12-30 16:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.26 -> 109.255 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2795 -> 2845 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=454, bytes=3071287)

## 新收录 (2 张)

- memesrush｜Memes Rush｜@MemesRush_｜台子/Meme｜focus:false｜links.x=https://x.com/MemesRush_｜官号新建数日、粉丝极少的极早期 memecoin 发现台子，仍可参与
- soyara-xyz｜Soyara｜@Soyara_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/Soyara_xyz｜极早期官号（粉丝26）自称 Starknet 发射台并已开放 Season 1 报名、原生代币 $SOYARA 将发，仍可参与，按发射台规则收录。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，官号宣布testnet已开放、可创建与交易代币，仍可参与。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM上极早期发射台，官号称public beta进行中、mainnet临近，仍可参与。）
- reject (30): @carolcao_（Flap 团队成员个人号，内容是活动见闻与感悟，无项目打新预告）, @irene_cc06（Flap 团队成员个人号，节日祝福与行业随笔，无 mint/上线预告）, @SpringFallGame（独立开发的殖民地模拟游戏，属游戏类且无任何加密打新内容）, @bombawayio（$BWAY 已于 12-29 在 Solana Pumpfun 上线，项目已发币上线且属游戏类）, @LilCilu（安全赏金教程类个人号，非项目官方账号）, @LQDmanzana（已在运行的 RWA 代币化房产平台，LQDM 代币已存在，无新 mint/预售）, @vickkypure（个人 shitpost 式 KOL 账号，无项目、无官方定位）, @justsaksss（NFT 抽奖/合作类个人 KOL 号，为他人项目做白名单推广）, @bengrabiner（澳洲风投 Sidestage VC 投资人个人号，与加密打新无关）, @Treggs6（个人KOL号，讨论Launch to Seed与代币观点，非项目官号且无自身可参与打新。）, @OnChainGm（已上线多链水龙头/桥接工具，属基础设施且非极早期打新。）, @Karlsen_Labs（已发币$KLS的PoW矿币项目，节点升级与AI产品更新，非极早期打新。）, @luciaprotocol（已发$LCI并开启Season1空投、TGE定于2027Q1，属已上线老项目。）, @Tokenized99（Pi Network社区KOL与手机挖矿推广号，非项目官号且无自身可参与打新。）, @ZeroScanNet（LayerZero Zero链的第三方区块浏览器，属基础设施且非打新项目。）, @FX100Perp（AladdinDAO旗下永续合约产品，已上线testnet并运行20周，属成熟基础设施。）, @0xOBSlDlAN（个人加密资讯/宏观快讯号，非项目官号且无自身可参与打新。）, @etherfuse（老项目，稳定债/墨西哥比索支付产品已上线并接入 Avalanche、Stellar，非极早期新打新。）, @blockpinned（链上数据核查/研究型媒体号，只做数据披露与追问，无项目发行或参与入口。）, @VyxCrypto629（Interlink 大使个人号，只分享节点排名与推荐码，非项目官号且无新发行。）, @Jo2Life（个人投资者/晒单账号，讨论已发币的 Canton 系 meme，不是项目官号也无新发行。）, @0xBiZzy（个人交易员 KOL，晒 pump.fun 交易与观点，非项目官号且无新发行。）, @AstraCoreGlobal（已上线的多链钱包产品号，仅转发第三方 Call Dog 白名单销售，非极早期发行方。）, @LayerZWallet（已有正式版的自托管比特币钱包（1.6.1 上架），仅预告集成 USDT on RGB，无公开日期与新发行。）, @RWAFoundation_（RWA 科普/数据聚合媒体号，内容为行业统计与年度计划，无任何发行或参与入口。）, @EMPEROR158519（个人社区成员号（非 TapeOut 官号），发社区视频与 TapeTape 介绍，非官方发行主体。）, @reina_itl（InterLink大使计划/团队个人号，仅发大使NFT等级预告，并非官方公开打新或可参与mint入口，属既有挖矿网络生态运营号。）, @ZeroCool_AI（AI+人工安全审计公司账号，提供代码审计/修复复核服务，非代币打新项目，无mint或预售计划。）, @AnubisLayer1（Anubis Chain主网已于2026年上线并运营生态，属已上线Layer1老项目，无新代币mint或预售，非极早期可参与打新。）, @xing8047（个人KOL号（自称个人观点），仅推广TapeOut咖啡馆BEM奖励，非项目官方账号，无mint或预售。）
- 404/失效 (1): @berkemudi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3714)：ufNext=2845, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
