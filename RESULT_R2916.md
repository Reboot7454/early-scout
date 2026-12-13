# RESULT R2916

- 时间：2026-12-13 20:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 35.557 -> 35.403 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 349 -> 399 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2880710)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @JetJadeja（个人号推广 tiny.xyz 早期 beta（DM 获取访问），非项目官方账号，先列观察。）, @OrdDropz（Ordinals 发射台和市场，官号近期几乎只转推，最后一条原创只是旧成交宣传，未见自己发布的新 mint 或上线预告。）
- reject (32): @HoodRichies（NFT 二级炒作+抽奖引流的个人号，非项目官号早期发行。）, @TelcoinTAO（Telcoin 老项目的协会运营实体号，非极早期新项目。）, @lanceyyan（AI 对齐研究者的个人号，无项目发行或早期参与入口。）, @shan3v（个人开发者的太空模拟/语音 agent 项目，属基础设施与个人作品。）, @LordWarship（个人 KOL 号，内容为行情与品牌计算器，无早期发行。）, @duitkripto（BNB Chain 社区 KOL 个人号，内容为科普与互动，无项目发行。）, @TSCwatch（TensorCash 已上线链的第三方数据看板，属已上线项目的基础设施/媒体。）, @ComputeSub（CSD 链已在运行（高度 15 万+、2 名矿工），属已上线 PoW 项目，非极早期。）, @MomenBuilds（个人成长/鸡汤类内容号，仅提及做 MaxedAI 的 CTO，无发行信息。）, @RogueInfra（自营 Zcash 矿池运营方，属基础设施服务而非极早期代币项目，无 mint/预售可参与）, @LayerZero_Labs（老牌项目 LayerZero 官方号，ZRO 早已上线，仅披露增持，无新发行或可参与窗口）, @crypto_ninjas（加密新闻媒体号，只做资讯与 CAS20 等标准解读，非项目官号，媒体不收）, @caleb_banister（LayerZero 联创个人号，个人账号且项目成熟，无新发行）, @arilitan（个人号，前 LayerZero COO，发推极少无任何项目发行预告）, @drjingle（讲师/研究者个人号，内容为 BTC 观点与中文随笔，非项目官号）, @amiasmg（QED Investors 合伙人个人号，仅转推与旧帖，无任何发行预告）, @AbsurdbunnyABSB（$ABSB 已发币且公布合约，内容为行情搬运加自家代币喊单，非极早期可参与项目）, @QEDInvestors（风投机构号，只发研报与活动直播，无代币发行或打新入口）, @Bakxys（LayerZero CBO 个人号，个人账号且项目成熟，ATLAS 已上线）, @blakecduncan（Alchemy 基础设施从业者个人号，无独立打新或发行动作）, @LoopScale（已上线多链 DeFi 借贷协议，非极早期打新）, @HalseyHuth（Moonpay/Paybox 从业者个人号，无独立打新动作）, @PayBox（AI 代理钱包产品已全平台上线，非极早期打新）, @newonpolsia（平台公告新用户/多款消费应用的聚合推送号，非打新）, @omniriskio（AI 加密风险情报分析工具，属基础设施/工具非打新）, @ordinaleggs（Bitcoin Ordinals NFT 老项目，多合集已售罄，非极早期）, @ryanzarick（LayerZero CTO 个人号，ZRO/ATLAS 已上线，非极早期打新）, @fantasyfunded（自营交易/Prop Firm，非加密打新项目）, @CapitalMintMkt（迪拜自营交易 Prop Firm，非加密打新项目）, @PerpsElite（这是自营永续合约 prop firm，官号已宣布「Perps are live」正式开盘，不是代币或 NFT 的极早期打新，也不属于 BNB CAS20 发射台。）, @STARKPerps（Starknet 上的永续合约 prop firm，$STARKPERPS 代币已发币上线，并已登上 DEX 榜单，不是还没开盘的极早期项目。）, @Frogtoshi_（比特币蛙 Bitcoin Frogs 创建者个人号，该项目 2023 年已完成 free mint 并成老蓝筹，个人号本身不发新盘预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2917)：ufNext=399, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
