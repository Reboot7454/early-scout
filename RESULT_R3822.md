# RESULT R3822

- 时间：2027-01-01 23:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.445 -> 105.426 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2011 -> 2061 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=3003720)

## 新收录 (1 张)

- playoxhold｜Oxhold｜@playoxhold｜台子/Meme｜focus:false｜links.x=https://x.com/playoxhold｜2026-12-31 新建极早期，Discord alpha-1 捕获，官网 oxhold.quest 上线免费浏览器玩法并预热，$OXHOLD 仍可参与，予以收录。

## 观察 / 拒绝

- watch (1): @VarFND（Variational 生态基金会新建官方账号，但 0 条推文、无任何参与方式或开盘公告，先列入观察并等待官方账号动作。）
- reject (32): @playCozyville（MMO 游戏的社区号，$COZY 已发行，官方账号 2 条推文全为转推且无原创预告，属游戏类，因此不收录。）, @networkingking0（个人 AI 赚钱教学 KOL 号，无项目、无代币、无打新要素。）, @GeneralAnalysis（AI 网络安全评测研究机构，内容为模型 CVE 榜单，非加密打新项目。）, @satstatsapp（$STATS 已发币上线并进入回购销毁阶段，属已上线项目而非打新，因此不收录。）, @FredTurnerBio（Curative 医疗健康公司 CEO 个人账号，与加密打新无关。）, @ZidanCassim（机器人领域个人账号，发布个人感想与技术评论，非加密项目官方账号。）, @perkinscr97（Franklin Crypto 负责人的个人 KOL 账号，内容为机构宏观预测，非打新项目官方账号。）, @139141853j（bio 仅一个 @ 提及的随机个人账号，内容为情绪树洞推文，与加密打新无关。）, @RogueInfra（Zcash 矿池运营方，已上线服务，非极早期打新项目）, @Treggs6（个人号，讨论 Launch to Seed 等话题，非项目官号）, @DogiDrc20（2023 年已发币的 DRC20 老项目，非极早期）, @turretobelisk（TURRET 代币已上线交易并分发分红，非极早期未开盘）, @luciaprotocol（已发 $LCI 空投并预告 TGE，属已进入代币阶段项目）, @amiasmg（QED 投资人个人号，非项目官号）, @kaleidoswap（2024 年成立、扩展已上线主网，属成熟项目非极早期）, @QEDInvestors（风投机构官号，非打新项目）, @LiquidiumFi（已上线运营的借贷协议，2025 年成立，非极早期）, @Bakxys（LayerZero CBO 个人号，非项目官号）, @TheAntAcademy（2022 年成立的 NFT 教育/KOL 号，非项目官号、无任何打新或 mint 预告，不符合新收录两条门槛。）, @LayerZero_Labs（LayerZero 已发币（ZRO）实体的国库公告号，推文仅 2 条谈增持 ZRO，属已上线老项目，不建新卡。）, @blakecduncan（Alchemy 工程师个人号，仅技术评论与转发，非项目官号且无发行计划，个人号不收。）, @LoopScale（Loopscale 已在 Solana 主网上线并运营借贷金库（含 SMB 金库），属已上线老项目，非极早期打新。）, @HalseyHuth（Moonpay/PayBox 成员个人号，仅产品分享与技术观察，非项目官号也不涉打新，个人号不收。）, @PayBox（PayBox 为已上线多端成熟产品（宣称 57.5 万用户、120 万笔交易），非极早期项目且无代币/mint 预告。）, @kleffew94（x402 共同作者、前 Coinbase 成员的个人号，内容为 AI agent 接口观点，非项目官号且无发行信息，个人号不收。）, @caleb_banister（LayerZero 联合创始人个人号，仅短评与转推，非项目官号、无任何 mint/发行预告，个人号不收。）, @arilitan（前 LayerZero COO 的个人号，近年仅 2 条原创（投资感慨与段子），非项目官号，个人号不收。）, @omniriskio（加密风险情报/AI 分析内容号，仅有观点推文，官号未发布任何 mint、预售或代币首发预告，也无参与入口。）, @iruletrenches（个人交易员KOL号（4.8万粉/2.4万推），仅点评 $BATON、X Layer 等既有标的，无任何自营新项目或极早期发射预告，属个人号不收录。）, @kamin（29粉/18关注/0推文，无官网、无bio、无任何项目定位或预告，完全无信息量可判断，不达收录门槛。）, @credibly360（美国小企业贷款传统金融公司（2010年老号），推文停留在2022年，非加密打新项目且早已上线，属老项目/非加密，不收录。）, @mboilyETH（个人艺术家账号，DMT-CENT #1/#2 已完成拍卖上线（出价0.023 BTC级），属个人号+已发行项目，非极早期未开盘，不收录。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3823)：ufNext=2061, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
