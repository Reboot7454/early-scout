# RESULT R2913

- 时间：2026-12-13 19:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 36.091 -> 35.93 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 199 -> 249 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=78 nonNft=70 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=409, bytes=2908650)

## 新收录 (1 张)

- qivaliseu｜Qivalis (EURqi)｜@qivaliseu｜打新｜focus:false｜links.x=https://x.com/qivaliseu｜欧洲多家大行联合的欧元稳定币，官号已发布 MiCA 白皮书并宣布开始对合作方发行 EURqi，公开上市定在 2027 初，属极早期官方首发预告。

## 观察 / 拒绝

- watch (1): @solieum（Solana L2仅公开devnet，主网未上线且无发行预告，列观察）
- reject (29): @TSCwatch（独立数据看板，非项目官方发行号，且已运行无新发行）, @ComputeSub（社区号，CSD链已上线运行，非新发行且无新铸造入口）, @tradorzac（个人交易KOL号，非项目官方，且无新盘预告）, @JetJadeja（个人创始人号推广 tiny.xyz，非项目官号且无公开打新入口）, @HoodRichies（个人NFT/行情号，非项目官方，且无新发行预告）, @TelcoinTAO（老牌Telcoin协会运营号，无新发行或极早期参与入口）, @lanceyyan（个人AI研究者号，非加密项目官方，且无发行预告）, @tj_littlejohn（个人号，仅提到在 build iPhone agent，非项目官方且无打新预告）, @ryanli（个人AI金融创始人号，非加密新项目官方，且无打新预告）, @shan3v（个人多项目开发者号，非单一加密项目官方，且无打新预告）, @pennywhaleio（已上线运行279天、有价格与挖矿周期，属老项目非极早期打新）, @noir_wallet（钱包基础设施类，已上线多链功能，非打新标的）, @trylendr（P2P借贷产品已上线运行，非极早期打新）, @crypto_ninjas（新闻媒体号，纯资讯解读，不收）, @newonpolsia（平台新用户公告聚合号，非项目官号发行）, @BlowFlyHQ（NFT项目已发售并进入合作阶段，非极早期打新）, @hellominds_（Animoca旗下AI产品已获融资运营，非打新）, @NoosProtocol（已发币上线、有排放与销毁数据，属老项目）, @cmnetwork112（云挖矿平台已运行、KYC收费，风险高且非极早期打新）, @arbolitoo_（已在 Celo/MiniPay 上线可用的汇款应用，官号无任何代币或发行预告，属已落地产品而非打新标的。）, @BaseStonk（$BSTONK 已发行且发射台在 Base 上正常运转（OG 徽章、ticker 抢占），不属极早期未开盘项目。）, @AbsurdbunnyABSB（以新闻搬运+喊单自家 DBTC/ABSP-01 的营销号，代币合约已流通，属已发币老号。）, @Payward（Kraken 母公司级成熟机构，已获 OCC 信托牌照条件批准，属老项目/基础设施。）, @sealix_dev（浏览器内可信执行环境的开发者 SDK/CLI，产品已开源上线，无代币或发行计划，属基础设施。）, @pasheur（个人交易者/观点号，非项目官方账号，无任何发行信息。）, @Stoxesfun（BNB Chain 代币化股票发射台，但 $STX 已上线并完成第二轮回购销毁，已过极早期开盘阶段。）, @tacitlabsco（AI+生命科学应用研究实验室，内容为招聘与基准发布，且 9 月起停更，非打新项目。）, @Anchorage（2018 年成立的合规托管巨头，内容为政策与后量子安全观点，属成熟基础设施。）, @RWA_xyz（成立于2022年的RWA数据看板/基础设施服务商，仅发布合作与研报，官方无任何mint、代币或可参与的早期发售动作，属老项目基础设施，不符合收录门槛。）
- 404/失效 (1): @Authorize
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2914)：ufNext=249, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
