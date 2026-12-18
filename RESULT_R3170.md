# RESULT R3170

- 时间：2026-12-19 04:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 55（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 131.245 -> 131.189 | spendUsdEst≈0.0530
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 581 -> 631 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=4 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2952368)

## 新收录 (5 张)

- ecdlpio｜ECDLP Research｜@ecdlpio｜打新｜focus:false｜links.x=https://x.com/ecdlpio｜极新官号（tw=4、fwing=0、创建仅数日）自称开放协作的 AI Agent ECDLP 研究平台，官网+GitHub 已上线且任何人可接入自有 Agent。
- pulselpsolana｜pulse lp｜@pulselpsolana｜台子/Meme｜focus:false｜links.x=https://x.com/pulselpsolana｜极早期官号（创建 12-04、tw=14、fwing=1）的 pump.fun 自动 LP 发射台已上线，任何人可无许可发币并自动做市/回购销毁。
- noirstarkhq｜Noir Stark｜@NoirStarkHQ｜打新｜focus:false｜links.x=https://x.com/NoirStarkHQ｜极新官号（fol=71、tw=68、创建 12-08）的 Starknet 暗池已主网上线、MIT 开源，AI Agent 可经 MCP 直接接入参与。
- girntai｜Girnt｜@GirntAI｜打新｜focus:false｜links.x=https://x.com/GirntAI｜官号创建仅 1 天、tw=10 即上线开源 GPU 量化算力平台并对接 MCP，$GRNT 刚发行仍处极早期可参与。
- rivaly-fun｜Rivaly｜@Rivaly_fun｜Elysium 生态｜focus:false｜links.x=https://x.com/Rivaly_fun｜体育社交 P2P 预测房，官号确认 $RIVALY 已在 Elysium 的 Montra 上线数小时，房间与持币投票等仍在推进，属极早期可参与。

## 观察 / 拒绝

- watch (1): @0xweb3_ti（个人builder号推广TapeStream（已在12-12上线、用现有$BEM），官号为@TapeStreamX，非官号自述）
- reject (7): @andrasimely（个人创始人号（@0xcyberthrone），非项目官号，近期仅转推与里程碑感慨，无新的可参与预告。）, @Nnewi_City（尼日利亚地方新闻号，内容为政治、体育与教育新闻，与加密打新无关。）, @cruelhandeth（个人投资人号，点评 Kraken Launch $TENEO 与 Ink 生态基金，非项目官号；其提及的 2 小时窗口不作 ≤2h 开盘依据。）, @scufffd（发币者个人号，PULSE 已在 pump.fun 上线交易，其指向的项目官号为 @pulselpsolana（另行入库）。）, @KarmaWallet_Eco（独立合作运营的研究/信号号，多为转推与喊单他人代币（@KarmaWallet 附属），非项目官号。）, @mefta_（个人开发者/KOL号，展示TapeMind原型等自建工具，无项目官号身份与任何打新/参与入口）, @gmharryyy（个人KOL号，仅转发预告AlephTape/TapeSwarm进展与直播抽奖，非项目官号且无打新入口）
- 404/失效 (1): @MaskHood_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3171)：ufNext=631, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
