# RESULT R3304

- 时间：2026-12-21 23:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 48（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 2 + 候选复核 22）
- GetXAPI: balance_total 120.914 -> 120.85 | spendUsdEst≈0.0460
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1047 -> 1097 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=2 nonNft=1 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=367, bytes=2893016)

## 新收录 (1 张)

- sector-444｜Sector 444｜@Sector_444｜打新｜focus:false｜links.x=https://x.com/Sector_444｜官号确认免费mint（12-22 9am ET），极早期NFT项目，仍可参与。

## 观察 / 拒绝

- watch (4): @BlueInkDigital（仅1条视频推文，无项目定位/官网/预告用语，信息不足。）, @mutationcode（有官网与人工生命实验定位但0推文，无官号预告，列观察。）, @qshift_ink（Ink链发射台定位但仅1条转推、无官号原创预告，列观察。）, @Oinkonink（Ink链meme定位但0推文、无官号预告，列观察。）
- reject (6): @Prathama1995（个人NFT玩家/社区成员号，非项目官号，无自身打新项目。）, @xyshimanto_og（Web3内容创作者/KOL号，做giveaway，非项目官号。）, @_alphavault（社区/求职机会聚合号，非打新项目官号。）, @PONSCATS（已上线游戏项目（Solana），非极早期打新，且含2%/日收益宣传。）, @funabyss（$ABYSS已live上线并发币，属已上线项目，非极早期。）, @superstakefun（已上线的真钱街机/博彩类游戏平台（Doge Mode 已 live、有周度创作者分润），官号建号 2026-03 且已发 3017 条推文，非极早期仍可参与的新项目，属已上线游戏/GO 盘子，按门槛不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3305)：ufNext=1097, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
