# RESULT R2830

- 时间：2026-12-12 01:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 10.308 -> 10.156 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2283 -> 2333 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=68 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=429, bytes=3146684)

## 新收录 (1 张)

- kolmena-ai｜Kolmena Ai｜@kolmena_ai｜打新｜focus:false｜links.x=https://x.com/kolmena_ai｜官号开启 waitlist（早期成员获 founding 资格），极早期仍可参与，符合收录条件。

## 观察 / 拒绝

- watch (2): @Fatcatpluss（极早期小号但 0 推文、空简介、无官网，无任何官号预告，暂列观察。）, @Ultima_swarm（极早期项目但仅理念贴且自述 not launching soon，无 mint/白名单等参与入口，列观察。）
- reject (31): @ParityMarket（$PARITY 代币已在 pons 发币上线并开始交易与销毁，属已发币上线，按规则不收。）, @Kikispams（个人生活/KOL 号，编织文化分享兼代推他人项目，非项目官号。）, @AustineChu26295（自称 ALPHA CALLER 的个人号，转推他人项目与抽奖，非项目官号。）, @Frogtoshi_（个人创作者号，指向已成型的 Bitcoin Frogs 项目，无新盘预告。）, @foryoustd（NFT 艺术家个人号，代推 @ama_protocol 的 Wolf Gang 免费 mint，非项目官号。）, @Rzndao（WL/抽奖聚合号，代推多项目 Robinhood Chain freemint，非单一项目自有官号。）, @insidorapp（Solana 社交产品且明确无代币，0 推文、无打新/参与入口。）, @launches（账号创建于 2009 年，0 推文、0 关注、无官网无简介，属空壳，非极早期可参与项目）, @pandorfsol（个人开发者号，内容为在 GIWA/Zayro/Pabal 等测试网挖测试积分，非项目官号发布的新资产 mint 或预售）, @BreathOfEstova（像素 MMORPG 游戏公测运营号，属游戏类，规则明确游戏不收）, @crypto_ninjas（研究型新闻媒体号，仅科普解读 CAS20 等资讯，规则明确媒体/KOL 号不收）, @QMSNetwork（抗量子 Layer-1 公链，测试网运营及 Builder 招募，属基础设施类，规则不收）, @LayerZero_Labs（LayerZero 已发币成熟项目，非极早期，规则不收）, @caleb_banister（LayerZero 联合创始人个人号，个人号不收）, @Dogepay_DRC20（已发币上线的 DRC-20 老项目（$DPAY），运营成熟，规则已发币/老项目不收）, @arilitan（个人号（前 LayerZero CPO），无新项目官号预告，个人号不收）, @amiasmg（QED 投资人个人号，属个人 VC 号，规则不收）, @QEDInvestors（全球fintech风投机构，非加密打新项目，无代币发行或mint）, @Bakxys（LayerZero CBO个人号，非项目官号，ATLAS已正式上线非极早期）, @blakecduncan（Alchemy工程师个人号，非项目官号，讨论安全与政策，无打新）, @Sylic_AI（已上线AI链上分析产品(24k+用户)，非极早期打新，官号明确尚未发币）, @LoopScale（Solana订单簿借贷协议，已上线运行多时，非极早期打新）, @HalseyHuth（PayBox/Moonpay个人号，非项目官号，无打新）, @PayBox（面向AI代理的钱包基础设施产品，多端已上线，非极早期打新）, @omniriskio（AI加密风险情报分析工具，非发币/mint项目，属基础设施）, @ryanzarick（LayerZero CTO个人号，ATLAS/Zero已上线，非极早期打新）, @longbowlend（Robinhood Chain上借贷协议，产品已上线运行，非极早期打新）, @0xfairblock（Fairblock 为 2022 年老项目，Nexus/Yieldshield 产品已上线，非极早期打新）, @SocketAi（$ASK 已发币上线且 CA 已公开，CrypticPump 非极早期，已发币不收）, @TrinaVerse（个人 CM/Space host 号，非项目官号，仅推广 CrypticPump）, @OndoPerps（Ondo 旗下已上线 perp 交易平台，产品已运营，非极早期打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2831)：ufNext=2333, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
