# RESULT R3250

- 时间：2026-12-20 20:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 1 + 候选复核 20）
- GetXAPI: balance_total 125.336 -> 125.292 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1464 -> 1514 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=10)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2937363)

## 新收录 (1 张)

- chainriderz｜ChainRiderz｜@ChainRiderz｜打新｜focus:false｜links.x=https://x.com/ChainRiderz｜项目官号仍有极早期热度（fwing 50、tw 265），连发多条原创预告视频（Anarchy99、OVERLOOK），并公布 Q1 2027 NFT Drop 与 Discord，符合官号自己发布预告即可收录。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @Onebozz_（个人 CM/视频创作者，内容为晒自己 mint、求白名单和日常闲聊，非项目官号，也没有新项目预告。）, @inkatfun（$INKAT 已在 hookit.fun 发币并流通，帖子只有猫和章鱼的 meme 图，不属于仍可参与的极早期打新。）, @MSKxWeb3（12k 推文的 Web3 内容创作者和 KOL，发的是抽奖贴，并非项目官方账号。）, @Kennetoshi（个人艺术家账号，出售自己的艺术和音乐 NFT，AFTERHOURS CLUB 已在 OpenSea 上架，不是早期发射项目。）, @Raiyweb3（Alpha 信息分享与内容创作者，帖子为互关、闲聊和帮他人发 WL 抽奖，不是项目官方账号。）, @TheLastVvder（个人 NFT 收藏者和交互玩家，只替 ChainRiderz 等账号做 GTD 抽奖，不是项目官方账号。）, @ZaraBennettNFT（NFT 推广和互助号，内容全是为同一账号发布的 GTD 抽奖，不是项目官方账号。）, @Uthymann（个人账号，内容为 GM、晚安和宣布搬去小号，没有项目或打新相关预告。）, @noetic_empath（$MEKUSI 已于 11-30 在 Solana 发币并公开合约地址且持续交易，属于已发币上线的 meme 或代币项目，不符极早期未开盘收录条件。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3251)：ufNext=1514, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
