# RESULT R3306

- 时间：2026-12-22 00:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 92（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 2 + 候选复核 56）
- GetXAPI: balance_total 120.795 -> 120.696 | spendUsdEst≈0.0900
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1147 -> 1197 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=23 nonNft=23 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2896343)

## 新收录 (2 张)

- castlea-thieves｜Castlea Thieves｜@castlea_thieves｜打新｜focus:false｜links.x=https://x.com/castlea_thieves｜极早期官方账号 3 条推全为视频预告，以 CODE 开放免费 mint 入口，仍可参与。
- diversonink｜DIVERS｜@DIVERSonInk｜打新｜focus:false｜links.x=https://x.com/DIVERSonInk｜官号极早期(12-20新建,仅2推)且白名单已开放、12月27日Ink免费mint，符合新收录两条要求。

## 观察 / 拒绝

- watch (2): @twilightlabs（极早期隐私支付官方账号，仅 1 条理念推文，没有任何 mint 或候补预告，暂列观察。）, @qshift_ink（Ink 链发币发射台极早期官方账号，但没有任何原创内容或上线信息，暂列观察。）
- reject (24): @BlockScholes（机构级加密衍生品数据与研究媒体，非打新项目，也非极早期。）, @_alphavault（社群拉新或互关型 KOL 账号，内容为远程兼职与互关抽 WL，并非项目官方账号或发射台。）, @0xKnownxd（个人 NFT 交易者 KOL 账号，主要点评他人 mint，并非项目官方账号。）, @mecalor0x（土耳其个人 NFT 玩家账号，分享免费 mint 试玩与 DYOR 记录，并非项目官方账号。）, @InkcelsUnited（Ink 链 memecoin $INKCELS 已上线并可交易，不属于极早期仍可参与的项目。）, @Hesappylsim1（土耳其 Steam 账号与赛事链接分享账号，与加密打新完全无关。）, @pgaff_digital（O2O Capital 合伙人个人 VC 账号，内容为 RWA、借贷行业评论，没有任何打新动作。）, @LayerZero_Labs（LayerZero官方成熟项目、ZRO已上线交易，非极早期打新。）, @zguard_rhc（Robinhood Chain上AI Agent支付防护基础设施产品号，无代币/mint计划，属基础设施不收。）, @caleb_banister（LayerZero Labs联合创始人个人号，非项目官方打新号。）, @arilitan（前LayerZero COO个人号，个人观点为主，非项目官方打新号。）, @amiasmg（QED Investors合伙人个人号，风投人士观点，非项目官方打新号。）, @QEDInvestors（传统Fintech风投机构官方号，非加密极早期打新项目。）, @Bakxys（LayerZero Labs CBO个人号，非项目官方打新号。）, @blakecduncan（Alchemy工程师个人号，以太坊基建技术讨论，非极早期打新号。）, @LoopScale（Loopscale为已上线成熟链上信贷协议，非极早期打新项目。）, @HalseyHuth（LayerZero 联合创始人关联的个人号，内容为个人观点与选项目推荐，非项目官号、无打新预告。）, @PayBox（AI 钱包/支付基础设施产品，iOS/Android/桌面/网页均已上线，已发币上线项目，无 mint 或预售预告。）, @omniriskio（AI 风险情报内容号，推文清一色交易心理学/链上风险科普，无官网、无 mint 或产品首发预告。）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，ZRO 已发币上线，讨论 Zero/ATLAS 技术路线，非新项目打新。）, @SteakhouseFi（成熟 DeFi 金库管理人（Ethereum/Base/Kamino 等），产品与 TVL 已具规模，老项目无打新要素。）, @reservoir_xyz（金库收益产品已上线数月（Agua 金库 TVL 超 2000 万、10% APY），属已上线成熟项目，无新发射预告。）, @superstakefun（链上游戏/街机平台，Doge Mode 与多款游戏已上线运营，属游戏类且已上线，按铁律不收。）, @xlayer（账号无头像外的任何资料、无官网、0 条推文、0 粉丝，仅被第三方链接提到，无法确认为项目官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3307)：ufNext=1197, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
