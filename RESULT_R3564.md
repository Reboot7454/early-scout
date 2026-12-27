# RESULT R3564

- 时间：2026-12-27 12:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.065 -> 113.061 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1579 -> 1629 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2977729)

## 新收录 (1 张)

- han-markets｜Han Markets｜@han_markets｜打新｜focus:false｜links.x=https://x.com/han_markets｜极早期官号，Solana 上泡菜溢价价差交易协议，官号持续发布产品演示，仍可参与。

## 观察 / 拒绝

- watch (2): @silicon_exch（AI算力代币化叙事早期，但官号仅观点输出，无mint/预售/上线预告，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号宣布testnet已开放可创建代币，仍可参与。）
- reject (31): @FanAccountPyon（粉丝自建号，非项目官方推特，且已发币上线。）, @01Resolved（链上财务数据研究/媒体号，非打新项目，无参与窗口。）, @N3M3S1S_555（个人艺术家号，非项目官方推特。）, @Demosthenes555（个人号，非项目官方推特，仅转发抽奖。）, @its_pickletime（个人主播/剪辑号，非项目官方。）, @ultrapara（个人号，SIPHON 代币已发 CA 上线，非极早期。）, @FabriqTrade（Solana LP 管理工具，已运营较久，非极早期打新项目。）, @playlootmine（游戏项目，按规则游戏不收。）, @BaseChain（个人艺术家/收藏号，非项目官方。）, @RadarDexHQ（多链安全扫描工具，官号明确无代币无CA，属基础设施非打新。）, @amiasmg（QED投资人个人号，内容为金融科技观点，非项目官号。）, @loaddotgame（游戏项目，官号仅2条推文且为游戏上线预告，游戏类不收。）, @QEDInvestors（老牌风投机构官号，内容为行业报告，非打新项目。）, @Bakxys（LayerZero CBO个人号，ATLAS已上线，属老项目高管个人号。）, @LayerZero_Labs（LayerZero Labs官方号，ZRO已发币上线，老项目不收。）, @ANetworkLLC（自建L1挖矿项目，已运行且有钱包/代币，属老项目非极早期打新。）, @blakecduncan（Alchemy工程师个人号，内容为技术讨论，非项目官号。）, @LoopScale（Solana 订单簿借贷协议已上线运营多时，属成熟 DeFi 产品而非极早期打新，官号无任何 mint/预售预告。）, @HalseyHuth（个人号（MoonPay 员工/投资人），非项目官号，且内容为个人观点与行业讨论。）, @PayBox（面向 AI Agent 的钱包产品已上线 iOS/Android/Web，属成熟产品运营号，未发布任何 mint/预售。）, @kleffew94（个人号（x402 联合作者，前 Coinbase/Replit），个人观点推文，非项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，仅零散短推，非项目官号且无新发行预告。）, @arilitan（个人号（前 LayerZero COO、前 The Athletic CPO），内容为个人评论，非官号无预告。）, @omniriskio（AI 风险情报数据号，推文全为风险认知科普，官号从未发布代币/预售/上线预告，属基础设施数据类。）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，且提及的 ATLAS/Zero 已正式上线，非早期可参与标的。）, @SteakhouseFi（机构级稳定币金库与顾问服务商，TVL 与生态合作成熟，属存量 DeFi 机构而非极早期打新。）, @reservoir_xyz（Agua 金库已上线四个月、TVL 超 2000 万，属成熟收益产品，官号无任何新发行或 mint 预告。）, @spockwoz（创始人个人号而非项目官号，$CORPUS 已存在且无新 mint/参与窗口，属已上线产品更新。）, @bitcoin2themars（个人 KOL 号，仅喊单 TapeOut/$BEM，代币已交易，非项目官号也无新 mint。）, @TatersCrypto（个人交易员号，仅泛谈链上艺术与行情，未见项目官号、mint 或可参与入口。）, @xiaozhanyangx（TapeOut 社区个人开发者号，TapePing 为已发布 SaaS 产品，无代币 mint 或打新入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3565)：ufNext=1629, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
