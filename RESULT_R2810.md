# RESULT R2810

- 时间：2026-12-11 14:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 13.969 -> 13.818 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 14, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1283 -> 1333 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=415, bytes=3215025)

## 新收录 (1 张)

- mercatoragens｜MercatorAgens｜@Mercatoragens｜台子/Meme｜focus:false｜links.x=https://x.com/Mercatoragens｜官号自述为交易机器人/AI Agent 早期发射台，正公开招募 builder 上线，仍可参与

## 观察 / 拒绝

- watch (1): @OrdDropz（比特币ordinals发射台，2025年11月新建但近期几乎只转推，无自身新发射预告）
- reject (32): @draper0x（个人创意工作室账号，无加密打新项目或官号预告）, @petertherock（数据研究员个人号，仅分析 Monad 链上数据，无自有项目）, @wowens（Galaxy 研究员的个人评论号，无项目发行）, @carolinwend（Pantessa 员工个人号，产品已上线且非极早期打新）, @dawidsnyders（Kamino 团队成员个人号，项目成熟非极早期）, @parkonchain（Cosmostation 联创个人号，无新发行预告）, @0xbenito_（前 BNB Chain 成员个人号，仅推广 Ethena 卡，无自有发行）, @kartojal（Polymarket 员工个人号，内容为 AI/硬件讨论）, @yeetdavidsonn（低质量个人 meme 号，无项目发行）, @OffaBean_Sol（已发币 $BEANCAT 的 meme 号，非极早期打新）, @Dogepay_DRC20（$DPAY 为 2023 年已发行的 DRC-20 代币，市场早已运行，非极早期可参与机会）, @FireblocksHQ（2019 年起的机构级托管基础设施巨头，非极早期打新项目）, @LayerZero_Labs（LayerZero 已成体量项目且 $ZRO 早已流通，官号仅发回购公告，非极早期）, @BitcoinPuppets（已成型 Bitcoin Ordinals NFT 社区号，非极早期新项目、无新参与窗口）, @caleb_banister（LayerZero 联合创始人个人号，按规则个人号不收）, @arilitan（前 LayerZero COO 个人号，非项目官方且无早期参与窗口）, @amiasmg（QED 投资人个人号，属 VC 个人号，非项目官方、无打新窗口）, @EtchytheAlpaca（Rune/ Solana 代币已上线并公开喊单，属已发币项目，非未开盘的极早期）, @QEDInvestors（老牌风投机构官方号，属投资机构而非可参与项目）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线发币，非极早期打新）, @blakecduncan（Alchemy 员工个人号，谈基建与监管，非打新项目）, @LoopScale（Solana 借贷协议已上线运行，属成熟项目非极早期）, @HalseyHuth（PayBox 相关个人号，非项目官方打新账号）, @PayBox（AI agent 钱包产品已多端上线，属成熟产品非打新）, @flarememecoins（Flare meme 币科普分析号，属媒体/KOL 不收）, @newonpolsia（Polsia 平台自动公告新用户 bot 号，非打新项目）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，老 NFT 项目非极早期）, @wheretogow（个人 KOL 炒币号，聊 meme 币交易，非项目官方）, @ryanzarick（LayerZero 联创兼 CTO 个人号，ATLAS/Zero 已上线）, @Etchy（个人社交/娱乐创业账号，内容为可口可乐、Ins日常，非加密项目官号）, @SteakhouseFi（已上线运营的机构级稳定币/借贷金库基础设施，无新代币发射）, @reservoir_xyz（收益金库项目Agua已上线数月，无新代币发射，属已运行老项目）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2811)：ufNext=1333, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
