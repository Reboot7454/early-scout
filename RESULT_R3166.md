# RESULT R3166

- 时间：2026-12-19 02:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 58（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 30）
- GetXAPI: balance_total 131.503 -> 131.443 | spendUsdEst≈0.0560
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 381 -> 431 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=5 | keywordSentToDs=5 | nonKwSentToDs=10 (probed=22)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=447, bytes=2970219)

## 新收录 (3 张)

- salienceaix｜Salience Protocol｜@SalienceAiX｜打新｜focus:false｜links.x=https://x.com/SalienceAiX｜官号极早期（8推、43粉），$SLP 刚在 Solana Meteora 动态联合曲线上公平发射，仍可参与，SDK/Chat 已上线有实盘产品。
- mclabdev｜McLab｜@McLabDev｜台子/Meme｜focus:false｜links.x=https://x.com/McLabDev｜官号发布 12-20 Launch Day 预告与分轮空投计划，极早期仍可参与，未正式开盘。
- olympuspad｜Olympus｜@Olympuspad｜台子/Meme｜focus:false｜links.x=https://x.com/Olympuspad｜刚上线的 Fraxtal(Frax) 首个发射台，账号极早期仍可参与打新，属发射台类收录。

## 观察 / 拒绝

- watch (1): @andrasimely（创始人个人号，仅9月一条「launching soon」且无具体项目/代币细节，本轮仍不足以建卡。）
- reject (11): @nicholastao（个人号，内容为Cognition员工日常与活动宣传，非项目官号。）, @twlexrobinson（个人KOL号，内容为宏观/比特币观点，无项目。）, @Letta_AI（AI基础设施/开源框架项目，非打新，且无代币发行。）, @scufffd（个人号，为Pulse LP项目做宣传，非项目官号。）, @pulselpsolana（项目已上线并已发币（PULSE），属已发币项目，非极早期。）, @NoirStarkHQ（Starknet暗池协议已部署主网并已发币（NOIRSTARK），属已上线项目。）, @GirntAI（GPU算力/量化工具项目已上线并已发币（GRNT），属已发币项目。）, @KarmaWallet_Eco（生态研究/信号媒体号，非项目官号，无自身打新。）, @Rivaly_fun（Elysium上社交预测项目已发币（RIVALY）并上线，属已发币项目。）, @T1K0_AI（$T1K0 早已发币且联合曲线已完成、路线图进展到 Phase 2，非极早期可参与项目。）, @aaronjmars（个人 KOL 号宣传 @aeonframework，项目代币已在 Base 上线并有回购，非极早期新标的。）
- 404/失效 (1): @erc4626
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3167)：ufNext=431, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
