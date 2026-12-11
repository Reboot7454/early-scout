# RESULT R2827

- 时间：2026-12-12 00:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 10.808 -> 10.651 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2133 -> 2183 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3171773)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @BITCARVEsol（极早期 Bitcoin 区块触发式发射台已出 CA 并开盘，属持续发行平台，先观察不建卡。）
- reject (33): @Kikispams（个人KOL/CM账号，仅转发他人GTD名额，无自身项目或打新预告。）, @AustineChu26295（ALPHA CALLER个人号，仅推广他人项目，无自身官号发射。）, @Frogtoshi_（老牌Ordinals项目Bitcoin Frogs创始人个人号，非新项目官号。）, @Fatcatpluss（零推文、无官网无简介，无任何可核实项目信息。）, @JpegRaider（NFT合作对接中间人号，仅发GTD/申请号召，非项目官号。）, @foryoustd（NFT艺术家个人号，仅转发Amadeus免费mint，非自身项目官号。）, @Rzndao（WL/GTD抽奖分发号，为他人项目做giveaway，非项目本身官号。）, @citruscanine（Tempo相关个人分析号，非Tempo官方推特。）, @DpumpIT（个人交易者账号，仅个人情绪与waitlist分享，无项目官号。）, @cotlage（GemachDAO创始人个人号，已成熟项目，非新打新官号。）, @launches（空账号，0推文0关注0简介，无任何项目信息）, @pandorfsol（开发者个人号，分享GIWA测试网交互记录，非项目官方打新号）, @BreathOfEstova（像素MMORPG游戏已公测上线，游戏类明确不收）, @FireblocksHQ（机构级托管基础设施巨头，成熟非早期）, @Sylic_AI（AI链上分析产品已成熟运营，官号明确未发币，非打新）, @crypto_ninjas（加密新闻媒体号，纯资讯非项目官号，CAS20仅新闻解读不收）, @QMSNetwork（抗量子L1基础设施，测试网阶段无面向散户mint，基础设施不收）, @tidewalletcc（AI钱包基础设施，TIDE代币已于Pons发币上线，已上线不收）, @HypedLaunches（Hyperliquid NFT市场平台，2022年老号非极早期）, @StreamCompanies（传统汽车营销广告公司，与加密打新无关）, @DeVinci__Bot（已上线的 Elysium/Robinhood 代币喊单与打分机器人，非极早期可参与的一级项目。）, @ZeroKnownHQ（Robinhood Chain 代币安全检测基础设施，产品已 self-serve 上线，属基础设施不收。）, @NoosProtocol（NOOS 已主网上线并多次调整代币排放，属已发币老项目。）, @Dogepay_DRC20（$DPAY 为 2023 年起的 Doge DRC-20 老项目，市场与钱包功能已运行。）, @flarememecoins（Flare 链上 meme 币数据核查媒体号，非项目官号打新。）, @newonpolsia（Polsia 平台新用户公告聚合号，非独立极早期项目。）, @Qsantabald（$QSANTA 已在 Starknet 发币交易，属已上线 meme 代币。）, @OndoPerps（Ondo 旗下股票/ETF 永续产品已上线运营，非极早期打新。）, @Firelightfi（Firelight 保险层产品已上线并管理约 5000 万美元在保资产，属成熟 DeFi。）, @ConnorSullie（Firelight 团队成员个人号，非项目官号，且项目已上线运行，不属新收录。）, @QbitDotOrg（Qbit 主网7月已上线，为比特币合并挖矿公链基础设施，非极早期可参与项目。）, @SigilVault（Sigil 已有 $SIGIL 代币且产品持续上线迭代，属已上线产品，非极早期可参与mint。）, @DX_VAI_（个人KOL/推广号，替多个项目($CON、$BEM、TapeOut)做宣传，非项目官方号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2828)：ufNext=2183, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
