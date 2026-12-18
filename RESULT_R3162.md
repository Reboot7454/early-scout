# RESULT R3162

- 时间：2026-12-19 00:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 45（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 131.735 -> 131.684 | spendUsdEst≈0.0430
- smartFollow: {"calls": 18, "newHits": 13, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 181 -> 231 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=445, bytes=2965914)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @Rivaly_fun（$RIVALY 已于 12-18 14:00 UTC 在 Montra 上线，属已发币项目，非极早期可参与。）, @quditlive（$QUDIT 已于 12-18 在 pons 上线并公布 CA，属已发币项目。）, @usevelta（$VELTA 已发币并公布 CA，属已上线项目。）, @Letta_AI（成熟 AI agent 框架项目（2024 年创建，1.1 万粉），非加密打新项目。）, @scufffd（个人号，推广自己发的 pump.fun 代币，非项目官号。）, @pulselpsolana（Pulse 已上线并公布 pump.fun CA，属已发币项目。）, @NoirStarkHQ（$NOIRSTARK 已在 Bond 上线并获验证徽章，属已发币项目。）, @GirntAI（$GRNT 已上线并公布 CA，属已发币项目。）, @PolyStationApp（体育博彩应用，已进入 private beta 且无代币发行线索，非打新标的。）, @johnlilic（个人 KOL 号，非项目官号。）
- 404/失效 (1): @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3163)：ufNext=231, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
