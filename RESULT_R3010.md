# RESULT R3010

- 时间：2026-12-15 19:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 15.475 -> 15.286 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1932 -> 1982 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=375, bytes=2807818)

## 新收录 (3 张)

- parallaxcoredev｜Parallax (PLX)｜@ParallaxCoreDev｜挖矿｜focus:false｜links.x=https://x.com/ParallaxCoreDev｜官方账号发布 Parallax (PLX) 开源 L1 Scrypt PoW 链、钱包与矿机更新，仍可参与挖矿，属极早期挖矿项目。
- blackswantm｜Black Swan｜@BlackswanTM｜台子/Meme｜focus:false｜links.x=https://x.com/BlackswanTM｜Black Swan 官号宣布 Solana Launchpad 已上线并持续预告，属极早期发射台，仍可参与。
- circuitxtrade｜CircuitX｜@circuitxtrade｜台子/Meme｜focus:false｜links.x=https://x.com/circuitxtrade｜CircuitX 官号宣布首个后量子永续 DEX 已在 Starknet 上线并持续更新，属极早期可参与项目。

## 观察 / 拒绝

- watch (4): @1timecash（极早期新号有官网与定位，但零推文无任何官号预告，暂列观察）, @valuedotmarket（极早期新号但零推文零简介，无任何信息，暂列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: PAWUP 官号宣布 DogeOS 上可编程代币发射台，处于 Chikyū 测试网极早期，仍可参与。）, @OrdDropz（该账号是 Ordinals 发行台子，已运营一年多且推文破万，并非极早期；它仅预热新合集 Ordinal Citizens，无 mint 时间、价格，因此放入观察名单）
- reject (27): @0xpips_（个人号，仅转推无原创，无项目官号预告）, @0xZerah（个人KOL喊单meme，非项目官号）, @regents_sh（已上线产品与桌面应用，属成熟基础设施非极早期打新）, @Meatmarkrh（游戏类项目，按规则游戏不收）, @nova_popstar（个人音乐人账号，非加密项目官号）, @havelaw11（个人KOL资讯号，非项目官号）, @adam__xyz（个人创始人账号，非项目官号）, @yubotHQ（已上线成熟AI产品，非极早期打新）, @LayerZero_Labs（LayerZero 官方机构号，已发币上线，非极早期打新项目。）, @EkuboProtocol（Ekubo 为已上线 Starknet AMM 基础设施，非极早期打新项目。）, @CanaryFunds（Canary Capital 为机构 ETF 发行商，已上线多只 ETF，非极早期打新。）, @crypto_ninjas（CryptoNinjas 为加密新闻媒体号，非项目官号，不收。）, @caleb_banister（个人号（LayerZero 联合创始人），非项目官号，不收。）, @arilitan（个人号（前 LayerZero COO），非项目官号，不收。）, @CryptoWax_NxS（官号主要是比特币日评与既有NFT纪念品销售，非极早期可参与打新。）, @amiasmg（QED风投合伙人个人号，无项目官方打新信息。）, @TomatooKingdom（2022年老NFT项目，多系列已mint并上架交易，非极早期。）, @PinkBrains_io（DeFi内容创作/媒体号，非项目官方推特，无打新参与入口。）, @QEDInvestors（风险投资机构官号，非打新项目。）, @Bakxys（LayerZero首席商务官个人号，非独立项目官方推特。）, @blakecduncan（Alchemy开发者个人号，非项目官号，无打新入口。）, @LoopScale（已上线借贷协议且近期受攻击暂停部分金库，非极早期。）, @HalseyHuth（Moonpay/PayBox团队成员个人号，非独立项目官号。）, @PayBox（PayBox多端产品已上线，属成熟钱包/支付基础设施，非极早期打新。）, @omniriskio（该账号发 3565 条推，内容多为 AI 风控/鲸鱼观察营销文案，无 mint、预售或上线公告，且并非极早期项目）, @DoShiPepe（该代币已在 Solana 上线交易并连续上涨，属于已发币上线的 meme 盘，不符合极早期收录条件）, @ryanzarick（该账号是 LayerZero 联创 CTO 的个人号，属于个人账号，且 LayerZero/Zero 是老项目，并非打新标的）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3011)：ufNext=1982, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
