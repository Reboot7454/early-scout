# RESULT R2775

- 时间：2026-12-10 21:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 127（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 18.824 -> 18.685 | spendUsdEst≈0.1250
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2650 -> 2700 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=23 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=459, bytes=3554046)

## 新收录 (2 张)

- farsight-fi｜Farsight｜@farsight_fi｜台子/Meme｜focus:false｜links.x=https://x.com/farsight_fi｜极早期官号(2推)发布产品预告视频，Polymarket分析工具
- enclausprivate｜Enclaus｜@EnclausPrivate｜台子/Meme｜focus:false｜links.x=https://x.com/EnclausPrivate｜极早期官号(126推)AI agent安全项目，Robinhood Chain上活跃开发

## 观察 / 拒绝

- watch (1): @XClearDex（官号预告12.12主网上线，但为多资产perp交易台，非打新mint类，列观察。）
- reject (24): @franzbruckhoff（个人AI观点号，无加密打新预告）, @kaepora（密码学家个人号，非打新项目）, @0xTracti0n（已发币上线(pump.fun)，非极早期）, @kova_lens（已发币上线($KOVA)，非极早期）, @kush_patel（个人创始人号，无打新预告）, @noahtrador（NFT资讯个人号，非项目官号）, @rdbotato（个人号，Argus已上线非极早期）, @NTE1928（交易者个人号，非项目官号）, @perpdotcity（已上线运行的perp DEX，有审计和合约迁移记录，非极早期打新。）, @Nodemonkes（2023年老Ordinals项目，已发币上线，非极早期。）, @trade_nyx（已发币上线并在Montra交易，非极早期。）, @HeronMarkets（Hyperliquid上已上线运行的swap市场产品，非极早期打新。）, @basemintlaunch（已上线运行的launchpad，非极早期打新。）, @RootwalletHQ（钱包产品已于12.1上线，非极早期打新。）, @lamportbtc（已发币上线并有launchpad运行，非极早期。）, @longsun5991（个人KOL号，非项目官号。）, @AveaiGlobal（2024年老牌链上数据交易平台，非极早期。）, @tradiondotfun（$Tradion 代币已发币上线并回购，Season 1 是比赛而非打新，已过早入场。）, @perptools（2024 年老牌永续 DEX（DEXTools 官方），非极早期，属基础设施。）, @BroSick69（个人 KOL 号，为 TapeOut/BEM 站台，非项目官号。）, @QMSNetwork（抗量子 L1 公链，测试网+出块激励，属基础设施挖矿类。）, @DX_VAI_（个人 KOL 号（CryptoEarningZone），宣传 TapeOut/BEM，非项目官号。）, @EMPEROR158519（个人加密分析号，宣传 TapeOut/BEM，非项目官号。）, @rizzkola（个人 KOL 号，宣传 Sapling 等第三方项目，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2776)：ufNext=2700, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
