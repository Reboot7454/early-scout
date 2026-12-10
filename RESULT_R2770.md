# RESULT R2770

- 时间：2026-12-10 19:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 19.678 -> 19.536 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2400 -> 2450 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=478, bytes=3620749)

## 新收录 (2 张)

- satoshipad-io｜SatoshiPad｜@satoshipad_io｜打新｜focus:false｜links.x=https://x.com/satoshipad_io｜比特币铭文发射台官号，极新且封存铭文功能今日刚上线，仍可参与发行。
- polgrapefun｜Polgrape｜@Polgrapefun｜台子/Meme｜focus:false｜links.x=https://x.com/Polgrapefun｜Polygon 上的 memecoin 发射台官号，项目极早期，用户仅百余人，前 10 次发射免费，官号已预告 launch/coming soon，仍可免费参与。

## 观察 / 拒绝

- watch (2): @runesbiz（仅两条无内容推文、无任何官号预告，先列观察。）, @X1_EcoChain（官号宣布最终测试网阶段仍在运行，并且可以参与quest；但公售已于12月7日截止，因此暂时只列入观察。）
- reject (28): @TapprCash（代币已在 Solana 上线并公布 CA，不属于极早期仍可参与的新盘。）, @0xbiswasweb3（个人 KOL 型早期 alpha 账号，非项目官方号。）, @zihan_kalism（项目大使/空投猎手个人号，无自有打新。）, @0xAdityaaaaa（个人开发者账号，做小工具站，无打新动作。）, @YourXYZHub（$XYZHub 代币已上线并分红发放，已过极早期。）, @fossilabs（Gnoland 老项目，mint 计划停留在年初且近期无新预告。）, @LayerZero_Labs（LayerZero 官方机构号，老牌基础设施，非打新标的。）, @caleb_banister（LayerZero 联创个人号，非项目官方发行账号。）, @arilitan（前 LayerZero 高管个人号；无新项目发行、无 mint 或参与入口。）, @amiasmg（QED 合伙人个人号，内容为 fintech/AI 观点，无发行。）, @QEDInvestors（老牌 fintech 风投机构号，发布研报与市场观点，非早期打新。）, @Bakxys（LayerZero Labs CBO 个人号，谈 ATLAS 已上线产品，非新发。）, @blakecduncan（Alchemy 工程师个人号，谈后量子签名与立法，无发行。）, @LoopScale（2021 年既有借贷协议，已上线且经历攻击恢复，属老项目。）, @HalseyHuth（Moonpay/PayBox 团队成员个人号，AI 工具观察为主。）, @PayBox（2024 年既有产品，已上 iOS/Android/Web，属成熟项目。）, @Quantixfinance（QFI 已上 MEXC 并发币，机构信贷老项目，不符合早期门槛。）, @Evolution_DAO（私募 VC 基金账号，仅「soon」式空话，无具体发行或参与入口。）, @oddiyana_vc（风险投资机构，只是X1、Catapult等项目的投资方，自身并非打新标的。）, @Anchorage（2018年成立的老牌合规托管银行，adiUSD要到2027年才发行，没有早期参与的机会。）, @ryanzarick（这是LayerZero Labs CTO的个人账号，只发布观点与团队进展，不是可参与的项目。）, @OrdDropz（这是Ordinals市场、上线服务方，已长期运营，本轮只做藏品推广，没有新mint。）, @AveaiGlobal（Ave.ai是成熟的链上行情与交易平台，不属于极早期项目，也没有mint。）, @SteakhouseFi（这是机构级稳定币资金管理方，属于成熟DeFi基础设施，没有早期发售。）, @reservoir_xyz（Reservoir金库已运行数月，TVL达千万级，属于成熟产品，没有新开盘。）, @mosfik_eth（这是个人开发者账号，只发布TapeOut生态自建工具，不是可参与的项目。）, @spinor_（这是个人KOL账号，只推广Montra、Elysium等，而且没有官宣测试网或具体部署。）, @benyhao76（个人号，只发关于 TapeOut 社区成员的恶搞梗图，没有项目、没有官方预告，也没有可参与动作。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2771)：ufNext=2450, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
