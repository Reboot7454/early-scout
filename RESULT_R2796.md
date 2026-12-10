# RESULT R2796

- 时间：2026-12-11 07:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.043 -> 15.897 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 583 -> 633 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=3295411)

## 新收录 (1 张)

- ratchet-on｜Ratchet｜@ratchet_On｜打新｜focus:false｜links.x=https://x.com/ratchet_On｜极早期官号（41粉/0关注/4推），AI做市代理产品已上线并即将首发 $RATCHET 代币，官网+GitHub齐备。

## 观察 / 拒绝

- watch (0): 无
- reject (33): @hapecorp（官号0条推文、无任何预告内容，仅Discord线索，无法确认项目与参与方式）, @studwud（链游项目The Crypt，属游戏类，按规则不收；且非打新）, @Tomooze_（官号原创0条，全为转推，无项目预告或可参与信息）, @longwoodlabs（GameFi工作室，已有多款上线游戏，属老项目/游戏类，不收）, @YabThem（个人KOL号，接广告推广，非项目官号）, @PoShenLoh（数学教授个人号，与加密打新无关）, @FabriqTrade（Solana上已上线的DLMM/DAMM流动性产品，属成熟DeFi基础设施，非极早期打新）, @Moeez_o（AI内容创作者/KOL，发推广链接，非项目官号）, @shubgaur（个人号，讨论AI工具与生活，无加密打新内容）, @saurinx（SpaceXSI工程师个人号，仅模糊预告无项目信息，非项目官号）, @LayerZero_Labs（LayerZero已发币上线、市值成熟，非极早期项目）, @wearejpegfrens（NFT合集已上线二级市场，非极早期可mint项目）, @FireblocksHQ（加密基础设施老牌公司，非打新项目）, @HollowedNFT（NFT合集已sold out并二级交易，非极早期）, @AFSAFETY（美国空军安全中心官方，非加密项目）, @caleb_banister（LayerZero联创个人号，非项目官方打新号）, @Quotrons404（ERC-404合集已上线交易并运行campaign，非极早期）, @arilitan（LayerZero前COO个人号，非项目官方打新号）, @amiasmg（QED投资人个人号，非项目官方打新号）, @QEDInvestors（风投机构官方号，非极早期打新项目）, @Bakxys（LayerZero Labs CBO 个人发声号，非极早期项目官号。）, @blakecduncan（Alchemy 工程师个人账号，讨论技术与政策，非项目官号。）, @EtchytheAlpaca（Etchy 发射台吉祥物号，所述代币十月已上线并持续交易，非极早期。）, @LoopScale（Solana 成熟借贷协议，3.6万粉、产品长期运行，属老项目。）, @HalseyHuth（MoonPay/PayBox 从业者个人号，KOL发声，非项目官号。）, @PayBox（已多端上线（iOS/Android/Desktop）的成熟AI钱包产品，非极早期。）, @flarememecoins（Flare 生态meme代币数据分析/科普媒体号，非打新项目官号。）, @omniriskio（AI加密风险情报/α内容号，纯观点输出，非可参与的极早期打新。）, @xmaquina（5.7万粉成熟机器人DAO，RCM Protocol 为受限证券型发行且面向合格投资者，非极早期打新。）, @artificiallyinu（已发币上线且为股票行情追踪类，非极早期打新）, @ryanzarick（LayerZero联创个人号，非项目官号）, @RamsesExchange（已上线多链DEX老项目，非极早期）, @perpsiumspace（$PERPSIUM已发币上线，非极早期可参与）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2797)：ufNext=633, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
