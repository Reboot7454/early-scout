# RESULT R3318

- 时间：2026-12-22 06:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 58（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 120.057 -> 119.991 | spendUsdEst≈0.0560
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1747 -> 1797 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=2 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=20)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2875258)

## 新收录 (1 张)

- raf-btc｜RAF Bitcoin Private Money｜@RAF_BTC｜打新｜focus:false｜links.x=https://x.com/RAF_BTC｜官号自述正在比特币上做隐私支付与抗量子铭文；12-05 明确发布「Quantum-secure inscriptions will drop soon」，属于仍可参与的极早期自研项目，按新收录门槛纳入。

## 观察 / 拒绝

- watch (3): @twilightlabs（极早期官方项目号（tw=2、fwing=1）且定位隐私跨链现金/抵押，但目前只有理念引言、无 mint/白名单/候补等任何参与入口，且偏基础设施，仅列观察待其发布可参与信号。）, @milo_labs（疑似极早期官方项目号（26 粉、fwing=4、有 milolabs.com）但 0 推文、无 bio、无任何媒体预热或参与入口，无法核实项目与可参与性，先列观察。）, @LevelsCommunity（仅 0 推文 + Discord 拉群（Join Our Discord To Trade With Us），无项目主体与打新信息，交易社群性质风险高，暂列观察不建卡。）
- reject (8): @poweruserlg（个人号，内容全为 AI 安全/Claude 观点吐槽，无任何项目、代币或打新预告。）, @Gathi32（NFT 藏家个人号，只在点评他人已上线合集（如 @Sector_444）并晒持仓，非项目官号且无自身打新预告。）, @girlnamednisa（极低关注个人生活号（16 粉、推文为演唱会与日常），无任何加密项目信息。）, @CaptainChiotte（degen 个人号，官号原创 0 条全为转推，无自营项目与打新信号。）, @r_a_b_z（艺术家个人号，Pixelateids 为已上线老合集，最新仅是给持仓 NFT 绑定 AI agent，属存量项目功能更新而非极早期新打新。）, @natal1e_c（VC 个人号，内容为开源迷你电脑硬件 DIY（Mona），与加密打新/发行无关。）, @eliasmufa（Collide Capital 投资人的个人号，内容为 AI 估值研究与招聘，非项目官号、无打新预告。）, @xlayer（零推文、无官网与简介，仅被路人账号 WatchLink 提及，无官号预告也无参与入口，无法确认为活跃极早期项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3319)：ufNext=1797, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
