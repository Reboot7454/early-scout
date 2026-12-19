# RESULT R3179

- 时间：2026-12-19 08:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 58（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 130.642 -> 130.578 | spendUsdEst≈0.0560
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1031 -> 1081 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=8 nonNft=8 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=25)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2945241)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @_bankr0bb3r（个人 KOL 号非项目官号，但连续放出 @scrapcage 在 Ink 公测上线、可赚积分且用其邀请链接的线索，留作追踪线索、不建卡。）, @kus_inaa（个人 NFT 藏家/语音主持号，放出 @Nylum_xyz Genesis NFT 免费领取（仅付 gas、剩数小时）与 @Noodle_Fi 白名单线索，留作线索、不建卡。）
- reject (10): @eigenlabs（Eigen Labs 官方研究号，属开放 AI 推理研究/基础设施（Darkbloom、Yukon），并非可参与的极早期打新；成立早、无关铸或参与入口。）, @just_zazi（个人号，只是晒自己申请 @whalespaint 在 BNB Chain 的免费 mint 白名单，并非项目官号，也无自有项目预告。）, @MisterMilard（个人玩家号，内容是晒自己已 GTD/FCFS 铸造完的 NFT 与「when lambo」，无项目官号或未开盘预告。）, @KurtG（个人号，@inkonchain 生态成员，内容为生态宣传与情绪喊话（go time、cambrian explosion），无具体项目或铸造/白名单预告。）, @nft_mint_speed（以太坊 NFT 新 mint 播报工具/机器人号，不是项目官号；所报多为已开铸藏品，不构成新卡。）, @cruelhandeth（个人号（Sentry/inkfnd 成员），内容是 Kraken Launch 机制解读与 Ink 生态基金表态；$TENEO 公售为第三方平台项目且已结束，非自有官号预告。）, @antcolonyink（$COLONY/$ANT 已在 Ink 上交易并有资金费率（已发币上线），属 Meme 喊单号，涨跌吹捧「市值超越全球 GDP」，不符合「未开盘+可参与」的极早期门槛，风险极高。）, @blitzkrieg1999（个人号（Ordzaar 相关），只转晒第三方白名单与免费 mint 链接（UnicornGPrix、originalbrokers），无自有项目预告，且最新推文停留在 11-24。）, @TelcoinTAO（Telcoin 协会官方号，Telcoin Network 主网已对公众开放、TEL 早已发币，属于已上线成熟项目而非未开盘极早期；LayerZero 互操作已上线。）, @TelcoinTAO（Telcoin Association 官号，Telcoin Network 主网已对公众开放且 TEL 早已流通，属已上线老项目，非极早期可参与打新。）
- 404/失效 (1): @AcrossPro
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3180)：ufNext=1081, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
