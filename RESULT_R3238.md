# RESULT R3238

- 时间：2026-12-20 14:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.963 -> 125.92 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 864 -> 914 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2935982)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @NostraaProo（法语体育博彩/下注推广号，非加密打新项目，且自称仅为提醒小号。）, @syntonate（音乐/数学科普创作者，非加密项目，无代币或发射计划。）, @tomieinlove（个人AI/哲学评论号，非加密项目官号，无代币或发射信息。）, @ArrakisFinance（已上线成熟DeFi做市协议，非极早期项目，不符合新收录门槛。）, @sabrinalove__（个人社交号，内容为Vine搞笑转发，与加密无关。）, @opsec_ai（已发币上线（CA已公布、LP已烧），属已上线项目，不符合极早期收录门槛。）, @coal_alarm（仅发布无文字视频短链，无项目定位、官网或代币/发射信息，无法确认加密打新属性。）, @instarbuilds（AI机器人自建项目，属硬件/机器人实验，非加密打新发射项目（虽有pump.fun代币但已发行）。）, @otc_reserve（已发币上线（Solana pump代币已公布），且内容为持续买入Desk的收益策略，非极早期打新。）, @MemeManonSF（$MEMEMAN已发币上线（StonkFun生态meme），属已上线meme，非极早期可参与项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3239)：ufNext=914, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
