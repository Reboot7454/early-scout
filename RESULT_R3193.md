# RESULT R3193

- 时间：2026-12-19 15:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 78（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 3 + 候选复核 32）
- GetXAPI: balance_total 129.235 -> 129.152 | spendUsdEst≈0.0760
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1731 -> 1781 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=12 nonNft=12 | keywordSentToDs=6 | nonKwSentToDs=10 (probed=29)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2948417)

## 新收录 (2 张)

- beepitfun｜Beep it (beepit.fun)｜@beepitfun｜台子/Meme｜focus:false｜links.x=https://x.com/beepitfun｜BNB New L1 极早期发射台+桥+监控官号，测试网阶段仍在建设、可参与（CAS/BEP 生态发射台）。
- litedotfamily｜Lite (Lite.family)｜@LitedotFamily｜打新｜focus:false｜links.x=https://x.com/LitedotFamily｜LitecoinVM 上极早期项目官号，测试网已开放、Season 1 积分与竞赛可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (14): @0xsipu（个人点评型 KOL 号，内容均为点评他人项目，无自有项目或铸造预告。）, @solofounders（硅谷创业加速器/基金计划官号，非加密打新，无代币或铸造。）, @blitzkrieg1999（个人 NFT 玩家号，转发他人白名单/免费铸造链接，非项目官方。）, @MazeOfGains（链游官号，游戏类按规则不收；已有玩家与历史铸造，非极早期打新。）, @saprmarks（AI 安全研究员个人号，纯 AI 议题，与加密打新无关。）, @EminAhmadov14（土耳其加密 KOL/交易员个人号，内容为项目推广与返佣链接，非项目官方。）, @guillaume_boni（Marble（儿童 AI）创始人个人号，非加密、非打新项目。）, @alecwilcock（ElevenLabs 员工个人号，内容为配音模型与直播活动推广，非加密项目。）, @Irregularheadss（Irregular Heads 已于9月freemint并完成reveal，现为已mint完的NFT，非极早期仍可参与打新。）, @Sei（个人娱乐号，bio自称与加密无关，0条官号原创全为转推，非项目官号。）, @spinor_（个人KOL分析号，非项目官号，内容为对Montra/Elysium/cashcat等既有项目的评论，不属极早期官号收录。）, @hypecasinocc（$HYPEC代币已上线并公布合约CA，开盘已结束非极早期，且为已上线链上赌场平台。）, @xing8047（个人KOL账号，多为转推与Tape游戏推广，非项目官方打新号。）, @EMPEROR158519（个人/社区成员号，推广TapeOut既有Builder Camp活动，非新项目官方号或极早期打新。）
- 404/失效 (1): @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3194)：ufNext=1781, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
