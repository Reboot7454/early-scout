# RESULT R3824

- 时间：2027-01-02 00:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 105.333 -> 105.307 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2111 -> 2161 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=3002787)

## 新收录 (2 张)

- playcozyville｜Cozyville｜@playCozyville｜打新｜focus:false｜links.x=https://x.com/playCozyville｜项目官方推特，创建半年仅 2 推、fwing=10 极早期，bio 明确 MMO+$COZY 定位并带 Discord #alpha-1 线索，按极早期官号收录。
- varfnd｜Variational Foundation｜@VarFND｜打新｜focus:false｜links.x=https://x.com/VarFND｜Variational 官方基金会新号（fwing=2、0 推、刚创建），被聪明钱追踪器捕获，属极早期官方主体，按新门槛先建卡。

## 观察 / 拒绝

- watch (0): 无
- reject (32): @networkingking0（AI 赚钱内容博主个人号，非加密项目官方号，无代币与可参与发射。）, @blueshirt666（前币安/麦肯锡背景的个人 KOL 号，内容为行情观点与新年祝福，无项目发射。）, @GeneralAnalysis（AI 网络安全评测机构（DeepCVE/ExploitBench 榜单），无代币发行与打新可参与性。）, @satstatsapp（$STATS/$RUSH 已上线并已执行大额回购销毁，属已发币项目，不在新收录范围。）, @FredTurnerBio（Curative CEO 个人号，医疗健康保险内容，与加密打新无关。）, @ZidanCassim（机器人研究从业者个人号，发布机器人/AI 见闻，无项目或代币。）, @perkinscr97（Franklin Crypto 负责人个人/KOL 号，宏观与预测类观点，无新项目发射。）, @139141853j（bio 仅 @67fnf 的匿名个人号，内容为励志感慨，无项目定位。）, @Treggs6（个人KOL号，讨论Seedplex/Launch to Seed观点，非项目官号且无自身打新预告）, @DogiDrc20（已发币上线多年的DRC20老项目，非极早期）, @turretobelisk（TURRET代币已上线交易并分发分红，属已发币项目非极早期）, @RogueInfra（Zcash矿池基础设施运营号，非打新项目）, @luciaprotocol（已启动Season 1空投并公布TGE Q1 2027，属已进入空投阶段项目非极早期）, @amiasmg（QED Investors合伙人个人号，非项目官号）, @kaleidoswap（RGB on Bitcoin钱包/交换产品已上线主网，属已上线产品非极早期）, @QEDInvestors（风投机构官号，发布行业报告，非打新项目）, @LiquidiumFi（跨链借贷产品已上线运营多年，属已上线DeFi非极早期）, @Bakxys（LayerZero Labs CBO个人号，非项目官号）, @TheAntAcademy（NFT 教育/研究类 KOL 媒体号，运营多年，非极早期可参与发射项目，不收录。）, @LayerZero_Labs（LayerZero 官方主号，ZRO 已发币上线多年，非极早期可参与打新。）, @blakecduncan（个人开发者号（@alchemy 工程师），无任何项目发射或参与入口信息。）, @LoopScale（Solana 借贷协议已上线运营、有成熟产品与 TVL，属老项目非极早期。）, @HalseyHuth（个人号（PayBox 构建者），非项目官号，无独立发射预告。）, @PayBox（AI 钱包产品已全平台上线运营、用户量级大，非极早期可参与发行项目。）, @kleffew94（个人号（x402 合著者），非项目官号，无发射或预售线索。）, @caleb_banister（LayerZero Labs 联创个人号，非项目发行官号，已成线上项目不属极早期。）, @arilitan（前 LayerZero COO 个人号，非项目官号，无任何发行或参与入口。）, @omniriskio（AI 加密风险情报/行情分析类媒体号，无 mint、预售或代币首发预告，不收录。）, @ApeChainHUB（ApeChain 生态资讯聚合号，仅 2 条原创且多为转推，无任何新项目 mint/预售预告，非极早期。）, @apechurch（ApeChain 上的链上扑克/抽奖游戏平台，属游戏博彩类已运营项目，非极早期打新。）, @iruletrenches（个人交易员 KOL 号，内容为观点与喊单，并非项目官方账号，无 mint/预售信息。）, @kamin（0 推文、空简介、29 粉的个人老号，无官网无项目信息，无从判断为早期项目。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3825)：ufNext=2161, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
