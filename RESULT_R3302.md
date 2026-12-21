# RESULT R3302

- 时间：2026-12-21 22:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 40（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.093 -> 121.049 | spendUsdEst≈0.0380
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 947 -> 997 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=10)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2896033)

## 新收录 (1 张)

- nonquantumnft｜Non-Quantum｜@NonQuantumNFT｜打新｜focus:false｜links.x=https://x.com/NonQuantumNFT｜极早期NFT官号，免费mint且WL/FCFS开放，官网独立，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @SaikoHamster（已发币上线的Runes老项目，非极早期，不符合新收录门槛。）, @Prathama1995（个人NFT爱好者/KOL，仅转发和参与allowlist，非项目官号。）, @xyshimanto_og（Web3内容创作者/社区经理，主要做GTD抽奖和转发，非项目官号。）, @_alphavault（机会/远程工作社区账号，无mint、预售或代币首发预告，不符合打新收录。）, @0xNurstar（个人AI/安全领域贡献者账号，非项目官号，无mint或代币首发。）, @tpae（OsaurusAI创始人个人号，属AI基础设施方向，无代币发行或打新预告。）, @OpenSats（成熟比特币开源资助机构，非极早期项目，无mint或代币首发。）, @BarryOpenSource（个人比特币/宏观评论账号，Scruple未见具体代币或打新预告。）, @0xBoboCrypto（个人美股/期权投资博主，内容为投资书单与交易心得，非加密打新官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3303)：ufNext=997, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
