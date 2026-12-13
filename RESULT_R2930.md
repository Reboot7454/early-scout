# RESULT R2930

- 时间：2026-12-14 03:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 33.068 -> 32.898 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1049 -> 1099 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=32 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2849162)

## 新收录 (2 张)

- ratemarketfun｜RateMarket｜@Ratemarketfun｜Elysium 生态｜focus:false｜links.x=https://x.com/Ratemarketfun｜基于Elysium的续期双边意见市场协议，极早期官号且市场已上线可创建交易
- bimbocoinbmc｜Bimbo Chain｜@bimbocoinBMC｜挖矿｜focus:false｜links.x=https://x.com/bimbocoinBMC｜非EVM PoW L1，GPU/CPU/云挖矿，测试网已上线主网待启仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (32): @HoodRichies（NFT 社区/转推号，无自身打新预告，非极早期项目官号）, @TelcoinTAO（Telcoin 协会运营实体，已成熟项目，非极早期打新）, @lanceyyan（个人 AI 研究者账号，非加密打新项目）, @Temi_eo（个人摄影师/KOL 号，仅参与他人 mint，非项目官号）, @edeyow（个人号，Zyper 团队成员，无自身打新预告）, @agentfloorworks（AI 办公产品，已发币 $AGFL，非极早期打新）, @defloptensor（Solana GPU 算力网络，已发币 $deFLOP，非极早期打新）, @zkchesterton（个人 Bitcoin 研究者号，无项目发行）, @zorkary（Dragonfly 招聘负责人个人号，无打新）, @matto__matto（艺术家个人号，无自身打新预告）, @LayerZero_Labs（LayerZero已发币上线的大型跨链基础设施，非极早期打新）, @crypto_ninjas（加密货币新闻媒体号，纯科普解读CAS20等，非项目官号）, @caleb_banister（LayerZero联合创始人个人号，非项目官号）, @arilitan（LayerZero前COO个人号，非项目官号）, @amiasmg（QED Investors合伙人个人号，非项目方）, @QEDInvestors（风险投资机构账号，非打新项目）, @Bakxys（LayerZero CBO个人号，非项目官号）, @blakecduncan（Alchemy技术个人账号，非打新项目官号）, @LoopScale（Solana 链上借贷协议已上线且遭攻击后恢复运行，属成熟项目，无任何新发行或可参与阶段。）, @HalseyHuth（个人账号（0xHalsey.eth），非项目官号，内容为 AI 与开发随笔。）, @PayBox（PayBox 产品已在 iOS/Android/桌面全量上线并接入 Kamino，属成熟产品而非极早期打新。）, @newonpolsia（Polsia 为自动播报新用户/新产品上线的机器人式账号，50 万推文刷屏，无打新或参与入口。）, @omniriskio（AI 链上风险数据工具，属基础设施且未见任何发行或早期参与安排。）, @ryanzarick（LayerZero 联创个人号，内容为 Zero/ATLAS 已上线后的技术路线讨论。）, @EkuboProtocol（Starknet 上最大 DEX，2023 年起已上线并持续运营，属老项目。）, @OrdDropz（Ordinals 铭文发射/市场平台已上线运营，官方仅转发他人直播，无新开盘或可参与预告。）, @SteakhouseFi（机构级稳定币金库管理方，产品与评级体系成熟，非极早期打新。）, @reservoir_xyz（收益金库产品已上线多年并披露 TVL/APY，属成熟 DeFi，非新盘。）, @rgXser（Ordinals 艺术家个人号，讨论钱包安全与艺术存证，无官号打新或 mint 预告）, @Zun2025（链上安全研究个人号，仅转述他人销售情报，无自有打新预告）, @Hammadbtc（Pressmarks 已 10000/10000 免费 mint 售罄，不再可参与，非极早期）, @perptools（DEXTools 旗下成熟永续合约 DEX，已上线运营并支持多链交易，非极早期可参与发行）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2931)：ufNext=1099, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
