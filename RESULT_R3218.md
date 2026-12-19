# RESULT R3218

- 时间：2026-12-20 04:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 74（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 1 + 候选复核 34）
- GetXAPI: balance_total 127.219 -> 127.14 | spendUsdEst≈0.0720
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2981 -> 3031 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=10 nonNft=8 | keywordSentToDs=7 | nonKwSentToDs=10 (probed=27)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=7 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2947085)

## 新收录 (1 张)

- inkshadeshq｜Ink Shades｜@InkShadesHQ｜打新｜focus:false｜links.x=https://x.com/InkShadesHQ｜这是昨日新建的项目官号，仅1条推文，发布视频预告并开放首24小时保底WL申请，处于极早期且仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (16): @alteperfect（该账号是个人NFT分析师/KOL号，推文多为体育闲聊与个人持仓，不是项目官方账号。）, @Ojboy2001（该账号是个人研究者和CM/KOL号，只推广第三方项目与活动，不是项目官方账号。）, @protap67（该账号是个人账号，主要做GTD抽奖和互推，不是任何项目的官方账号。）, @mihalisdefi801（该账号是个人交易员KOL号，主要发个人交易动态与邀请码推广，不是项目官方账号。）, @mcquonalds（该账号对应的 Ink 链 Meme 币 $MCQ 已经发币上线，官号没有新的 mint 或预售预告，不属于极早期且未上线的项目。）, @A_cRyPtIc_one（该账号是个人 alpha 线索 KOL 号，内容为推荐第三方 NFT 项目并转发抽奖，不是项目官方账号。）, @gtfu_n_grind（该账号是 Spaces 主持兼抽奖号，为第三方项目发放 WL 或 GTD 抽奖，不是任何项目的官方账号。）, @Voice1258383（该账号是中文个人短线交易日记号，只记录自己的盈亏和心态，不是任何项目的官方账号。）, @DeGuLa5（该账号是个人 Degen 交易员号，只分享个人操作和行情感想，不是项目官方账号。）, @perptools（已上线运营的perp DEX，非极早期打新项目）, @OrdDropz（Ordinals二级市场/发射台已运营，非极早期新项目）, @spockwoz（个人号，非项目官方账号）, @corpus_protocol（AI agent基础设施项目，非打新/发射类，且无发行预告）, @csigmafinance（已运营稳定币收益/RWA平台，非极早期打新）, @DarwinXbt（个人meme/KOL号，非项目官方账号）, @xlayer（无任何推文与资料，无法核实，非极早期打新官号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3219)：ufNext=3031, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
