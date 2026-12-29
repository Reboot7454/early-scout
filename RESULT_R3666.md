# RESULT R3666

- 时间：2026-12-29 17:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.103 -> 110.091 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 445 -> 495 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3052128)

## 新收录 (4 张)

- inkswap-org｜inkswap｜@inkswap_org｜台子/Meme｜focus:false｜links.x=https://x.com/inkswap_org｜Ink链DEX官号，极早期且官号多次发Coming soon预告，仍可参与
- inqoraink｜Inqora｜@InqoraInk｜台子/Meme｜focus:false｜links.x=https://x.com/InqoraInk｜Ink链私有OTC台子官号，极早期，官号发Testnet coming soon预告
- wirelingsonink｜WIRELINGS｜@wirelingsonink｜台子/Meme｜focus:false｜links.x=https://x.com/wirelingsonink｜Ink链999只猫NFT官号，极早期且官号明确Free mint预告，仍可参与
- casflap｜CASFLAP｜@CASFLAP｜台子/Meme｜focus:false｜links.x=https://x.com/CASFLAP｜BNB Chain 极早期 CAS20 发射台，官号已发 Launchpad 并可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化发射台，测试网已开放仍可参与。）
- reject (29): @marketmaker_hq（老牌投资KOL，内容为持仓观点与DePIN讨论，非项目官号也无打新预告）, @quantperp（已发币$QUANT并上线DEX、锁仓，属已上线老项目）, @nearballfun（$NEARBALL已mint上线并交易，属已发币项目）, @NoTomorrowLeft（独立游戏开发号，游戏类不收）, @PlayBroodxyz（AI世界模拟游戏，游戏类不收）, @HumanBehindArt（零推文无任何预告内容，无法确认项目与参与窗口）, @mimcoinbtc（$MIM老项目已发币上线，非极早期）, @leftclickbuynft（成熟 NFT 艺术家个人号，推文为社区闲聊，无早期打新预告。）, @amiasmg（QED 合伙人个人号，内容为金融科技观点，非项目官号新盘。）, @RGB_Pioneers（RGB 生态资讯聚合号，非项目官方首发，无自有打新动作。）, @Stephan27777（个人挖矿打卡号，仅提及 Asepad 挖矿，非项目官方。）, @QEDInvestors（老牌 fintech 风投机构号，非打新项目官号。）, @leluyk85814（个人散户账号，仅转发 Asentum 测试网任务，非项目官方。）, @Oringold_（中文 MEME KOL 个人号，发合约地址与叙事，非项目官号。）, @Bakxys（LayerZero CBO 个人号，谈已上线 ATLAS，非极早期新项目官号。）, @sipalinglamis（印尼个人账号，仅刷 Asentum 空投水贴，非项目官方号，无官方预告或可参与打新动作。）, @LayerZero_Labs（非 LayerZero 官方主账号（官方为 @LayerZero_Core），仅 2 条推文；ZRO 已上线属成熟项目，非极早期。）, @krypto_kratos（个人账号，原创仅两条 Asentum 空投刷链推文，非项目官方号，无官方预告。）, @T0P1O0（个人矿工号，仅记录 AsePad 挖 ASPD 进度，非 AsePad 官方号，无官方预告。）, @blakecduncan（Alchemy 工程师个人账号，发观点与技术评论，非项目官方号，无打新预告。）, @GorillaWhale1（个人号，发怪兽图片并打卡挖 ASPD，非项目官方号，无官方预告。）, @AuraLayer（既有 AI 收件箱产品的 $AURA 已通过 Montra 代理在 Elysium 上线，属已发币，非极早期可参与；网站为临时 vercel 域名。）, @satto_doomer（个人交易号，内容为短线交易与 DiggerBit 小游戏打卡，非项目官方号，无官方预告。）, @Phonggreenhome（越南农场主个人生活账号，内容为咖啡与乡村，与加密打新无关，非项目官方号。）, @LoopScale（Solana 链上老牌借贷协议，产品与代币均已长期运营（3.6 万粉、2021 年建号），属成熟DeFi基础设施，非极早期打新。）, @MOJOAIWA（个人刷任务/撸空投号，非项目官号，无打新预告）, @HalseyHuth（个人号（Moonpay/Paybox员工），非项目官号，内容为AI/支付评论）, @vantanfs01（个人号，仅转发/推广Asentum测试网，无官号预告）, @PayBox（已上线成熟产品（iOS/Android/Web），非极早期，无打新/预售预告）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3667)：ufNext=495, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
