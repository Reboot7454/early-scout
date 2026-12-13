# RESULT R2914

- 时间：2026-12-13 19:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 159（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 35.916 -> 35.746 | spendUsdEst≈0.1570
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 249 -> 299 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=88 nonNft=78 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2897090)

## 新收录 (3 张)

- trylendr｜Lendr｜@trylendr｜挖矿｜focus:false｜links.x=https://x.com/trylendr｜11 月新建官号，积分体系已上线可持续参与，EVM 扩展预告，尚未发币，符合极早期可参与条件。
- felesmengo｜The Numbers of the Chain｜@felesmengo｜打新｜focus:false｜links.x=https://x.com/felesmengo｜官号持续自行发布 Base 免费 mint 预告，10,000 枚全链上 NFT 现仍可参与，符合极早期官号宣发收录。
- basestonk｜BaseStonk｜@BaseStonk｜台子/Meme｜focus:false｜links.x=https://x.com/BaseStonk｜Base 上极早期发射台，官号活跃推广代币化股票/RWA 发射，仍可参与

## 观察 / 拒绝

- watch (5): @noir_wallet（隐私钱包产品已上线并接入 Four.meme，属工具类，官号无代币或空投预告，暂列观察。）, @solieum（Solana 兼容 L2 仍处公开 devnet 阶段，基础设施类且 SEU 已在主网流通，暂列观察等测试网。）, @hellominds_（Animoca 旗下已融资的 AI 代理产品号，产品已上线但无代币或空投预告，暂列观察。）, @cmnetwork112（手机云挖矿 app 官号自宣虚拟卡/NFT/USDT 提现即将上线，但已运营数月且 KYC 收费暂停，风险高先观察。）, @sealix_dev（隐私 AI agent 开发工具，官号无代币/mint 预告，仅产品发布）
- reject (26): @JetJadeja（创始人个人号宣传 tiny.xyz 交易产品测试，非独立项目官号且属交易工具/基础设施，非打新代币。）, @HoodRichies（NFT 收藏者/个人号，仅发赠送活动与转发，非项目官方号也无早期 mint。）, @TelcoinTAO（成熟 Telcoin 协会运营主体官号，仅发年会/峰会/科普，无早期 mint 或代币首发。）, @lanceyyan（AI 对齐研究者个人号，内容为哲学/AI 讨论，与加密打新无关。）, @tj_littlejohn（个人开发者账号，聊机场/苹果/AI，指向 tapkit 智能体，非加密打新官号。）, @ryanli（SurfAI/Logits 创始人个人号，AI 金融研究，非加密打新项目官号。）, @shan3v（个人开发者账号，做 3D 游戏/太空模拟器，非加密项目打新。）, @LordWarship（个人加密 Meme 号，发报价/品牌计算器等泛内容，无自营项目或早期 mint。）, @duitkripto（BNB Chain KOL 个人号，发 BTC 科普/圣经/闲聊与 Meme 感慨，非项目官号且无早期 mint。）, @TSCwatch（为已上线 $TSC 代币做的第三方数据看板，非项目官号也无早期 mint/首发。）, @LayerZero_Labs（LayerZero 官方主体，ZRO 早已发币上线，属老项目，不符合极早期打新条件。）, @crypto_ninjas（加密新闻资讯媒体号，非项目官号，不参与任何发行。）, @caleb_banister（LayerZero 联创个人账号，闲聊为主，非项目官号，不收。）, @arilitan（前 LayerZero COO 的个人账号，几乎全是转推，非项目官号，不收。）, @arbolitoo_（Celo 上已上线的稳定币汇款工具，非打新项目）, @amiasmg（QED 投资人个人号，无项目发行）, @QEDInvestors（传统 fintech VC 机构号，非加密打新）, @Payward（Kraken 母公司成熟企业号，非极早期打新）, @Bakxys（LayerZero 高管个人号，非项目发行）, @blakecduncan（Alchemy 工程师个人号，无项目发行）, @AbsurdbunnyABSB（已发币 $ABSB 的老 meme 项目，且内容为行情搬运）, @LoopScale（Solana 上已上线借贷协议，成熟项目）, @HalseyHuth（MoonPay/PayBox 员工个人号，非项目官号且无任何发行预告）, @PayBox（产品已在 iOS/Android/Desktop/Web 全量上线，非极早期，也无 mint 或空投预告）, @newonpolsia（自动化播报新用户上线的产品动态号，非发币项目，无任何参与或 mint 入口）, @omniriskio（仅做链上风险情报内容，无代币、无 mint、无任何发行预告）
- 404/失效 (2): @Authorize, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2915)：ufNext=299, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
