# RESULT R3244

- 时间：2026-12-20 17:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.661 -> 125.615 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1164 -> 1214 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2935369)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @Vein_ETH（官号0推文、仅1关注，无任何预告或官网，无法确认项目与可参与性，暂列观察。）
- reject (9): @NostraaProo（内容为体育博彩下注与抽奖，非加密打新项目，属个人/博彩号。）, @Yizhiyangfund（KOL/个人投资号，发已上线代币喊单与持仓，非项目官号。）, @chasers24k（AI/本地模型资讯聚合号，与加密打新无关。）, @yvngxruddy2_0（Tessera 已上线产品，属基础设施/工具，非极早期打新。）, @MemeManonSF（$MEMEMAN 已发币上线，属已上线meme，非极早期可参与项目。）, @shaanspatels（个人号，Slash 团队CRO，无打新预告。）, @nocktoshi（Nockchain 生态开发者/基础设施（NNS 域名服务），非打新发射项目。）, @Thaolarry01（KOL/大使内容号，写项目评测与科普，非项目官号。）, @dannyengHQ（个人号，Affirm 产品经理，谈AI与金融科技观点，非加密项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3245)：ufNext=1214, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
