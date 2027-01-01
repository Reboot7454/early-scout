# RESULT R3818

- 时间：2027-01-01 21:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.99 -> 105.938 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1811 -> 1861 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=3005750)

## 新收录 (2 张)

- coinnibalfun｜Coinnibal｜@Coinnibalfun｜台子/Meme｜focus:false｜links.x=https://x.com/Coinnibalfun｜Robinhood Chain 极早期游戏官号，官号预告 beta play soon，仍可参与。
- plylift｜Plylift｜@Plylift｜台子/Meme｜focus:false｜links.x=https://x.com/Plylift｜X Layer 极早期发射台官号，刚上线仍可参与，符合发射台收录。

## 观察 / 拒绝

- watch (1): @nio_trade（该项目是 X Layer 生态的交易终端工具，Open Beta 已运行一个多月，属于基础设施/工具类而非打新或发射台；Season 0 积分计划细节未公布，暂列观察。）
- reject (31): @degenpackfi（$DP 已 TGE 上线并开放领取，属已发币项目，非极早期可参与。）, @CryptoSammy（个人 KOL 号，非项目官号，仅转发他人项目。）, @pixnvm（个人艺术家号，非项目官号，mint 为个人作品。）, @CRKSPR（$CRKSPR/$CRKBUD 已发币上线 pumpfun，属已发币项目。）, @BlockRush_X（游戏已上线并已挖矿发币 $BLOCK，属已上线游戏项目。）, @BowenWang18（个人号，River AI 联合创始人，非打新项目官号。）, @VarFND（零推文，无任何预告或可参与信息。）, @GeneralAnalysis（AI 安全研究机构，非加密打新项目。）, @Treggs6（个人KOL号，非项目官号，无自身打新/发射项目）, @ZKProofport（ZK隐私基础设施项目，属基础设施类，非打新标的）, @0xweb3_ti（TapeOut生态KOL/建设者个人号，非项目官号）, @DogiDrc20（已发币上线老项目（2023年DRC20），非极早期）, @turretobelisk（TURRET代币已上线并已产生交易量，非极早期）, @luciaprotocol（营销基础设施项目，已进行空投活动，属基础设施非打新）, @amiasmg（个人VC投资人号，非项目官号）, @kaleidoswap（BTC跨链兑换基础设施，已上线主网产品，非打新）, @Fizzy_web3（TapeOut生态KOL个人号，非项目官号）, @ChameoXtech（X Layer上agent治理基础设施，属基础设施类，非打新）, @QEDInvestors（老牌风投机构，非项目官号，无打新或可参与信息）, @LiquidiumFi（已上线运营的借贷协议，非极早期项目）, @Leanboysol（已发币上线主网并运行硬件产品，非极早期）, @Bakxys（LayerZero高管个人号，非项目官号）, @TheAntAcademy（NFT教育KOL号，非项目官号，无打新）, @reflectmoney（已上线稳定币收益平台，非极早期项目）, @LayerZero_Labs（LayerZero官方实体号，已发币ZRO，非极早期）, @notabene_id（合规Travel Rule基础设施公司，非打新项目）, @lean4human（AI科研验证平台，非加密打新项目）, @blakecduncan（Alchemy工程师个人号，非项目官号）, @DataPlanetJapan（DataDance 主网已正式上线，该项目属于成熟的 DataFi 数据资产平台，既非极早期打新项目，也没有仍在进行的 mint、预售或空投。）, @DayShuai（该账号是个人号（NUS 计算生物学博士生），内容主要是宣传 @Lean4Human 的科研成果，因此并非项目官方推特，也没有打新要素。）, @LoopScale（这是 Solana 上成熟的链上订单簿借贷协议，粉丝 36k+、推文 1,400+ 且已长期运营，因此该项目并非极早期打新项目。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3819)：ufNext=1861, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
