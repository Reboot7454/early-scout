# RESULT R3569

- 时间：2026-12-27 15:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 112.952 -> 112.939 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1829 -> 1879 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=23 nonNft=22 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=404, bytes=2982520)

## 新收录 (5 张)

- qirenapp｜QIREN｜@qirenapp｜打新｜focus:false｜links.x=https://x.com/qirenapp｜极早期官号（tw=4、fwing=8），有独立定位与官网，发布量子警报产品预告。
- inkyeth｜INKY｜@INKYETH｜台子/Meme｜focus:false｜links.x=https://x.com/INKYETH｜极早期官号（tw=6、fwing=0），发布图片/视频预热并附 CA，属极早期官号预告。
- robidinos｜RobiDinos｜@robidinos｜打新｜focus:false｜links.x=https://x.com/robidinos｜Robinhood Chain极早期NFT项目，官号宣布Free Mint已上线仍可参与
- vectbot｜vectbot｜@vectbot｜台子/Meme｜focus:false｜links.x=https://x.com/vectbot｜X Layer极早期一键发币bot，官号宣布已上线仍可参与，符合极早期发射台收录
- rallixfun｜Rallix｜@Rallixfun｜台子/Meme｜focus:false｜links.x=https://x.com/Rallixfun｜X Layer 上极早期发射台官号，已上线可参与，符合新收录两条门槛

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，testnet已开放可参与，官号活跃发布预告）, @spockwoz（Corpus Protocol 创始人个人号，Elysium 上 agent 拍卖即将开始，项目极早期但非项目官号，先列观察。）
- reject (26): @Loong998（KOL 交易分享号，非项目官号，无新项目预告。）, @0x_Sultan26（Web3 写手/KOL，仅推广他人项目，非项目官号。）, @BaseChain（老号（2017 年）艺术/Ordinals 收藏号，非极早期打新项目。）, @playheistcity（游戏项目，按规则游戏类不收。）, @Cyberzks（RGB 生态 KOL/内容号，非项目官号。）, @FanAccountPyon（粉丝账号，非项目官方号，且已发币上线。）, @01Resolved（链上财务数据/研究平台，基础设施类，非打新项目。）, @VanishNetwork_（已发币上线（$VANISH 已上 DexScreener），非极早期。）, @SimiWallet（钱包产品已上线并持续发奖励/空投活动，非极早期打新，属基础设施）, @paskywallet（钱包产品已发币(CA已公布)并持续更新功能，属基础设施且已上线）, @voutwallet（RGB钱包已上线主网并持续迭代，属基础设施，非极早期打新）, @Tokenized99（Pi Network社区KOL/挖矿推广号，非项目官号，属个人号）, @unseendotmoney（隐私交易协议已上线并公布$22M交易量，属已上线基础设施/老项目）, @EaglyFi（Hyperliquid自营交易平台已上线并做积分活动，属已上线产品）, @epayelysium（$EPAY已发币并迁移Uniswap v4上线，属已上线项目）, @xiaozhanyangx（个人开发者账号，非项目官号，无打新或可参与的极早期项目）, @safeplay571（低质转推号，零散喊单，无自营项目与官网，不属官号）, @DavidGeorge83（a16z 合伙人个人 VC 账号，非项目官号，无打新机会）, @Avimanyutwt（个人创始人 stealth 账号，无明确项目、官网或可参与发行）, @TapeAfeng（TapeOut 社区主理人个人号，非项目官推，无新发射）, @EMPEROR158519（个人分析师号，仅评论 TapeOut 生态，非项目官方推特）, @xing8047（TapeOut 社区个人 KOL，非项目官号，无新可参与发行）, @zakk_okx（OKX Wallet/X Layer 官方团队个人号，成熟基础设施，非极早期新项目）, @0x_in4nn（TapeOut 社区推广个人号，转载 TapeGame，非项目官方推特）, @thequancat（$量子猫 已在 X Layer 发币上线并登上 OKX DEX 热搜，属已上线 Meme，不再收录。）, @0xOmnia（长期个人 KOL 号，主要转评 Elysium/Kinetiq 动态，非项目官号，不属打新标的。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3570)：ufNext=1879, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
