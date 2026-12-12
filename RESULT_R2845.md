# RESULT R2845

- 时间：2026-12-12 09:06 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 42）
- GetXAPI: balance_total 7.26 -> 7.098 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3033 -> 3083 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=38 | keywordSentToDs=17 | nonKwSentToDs=4 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=429, bytes=3084080)

## 新收录 (1 张)

- phew-pro｜Phew｜@phew_pro｜台子/Meme｜focus:false｜links.x=https://x.com/phew_pro｜这是多链发射台官方账号，$PHEW 预售正在进行且仍可参与，属于极早期发射台

## 观察 / 拒绝

- watch (1): @ZeroKnownHQ（极早期 Robinhood Chain 代币安全基础设施，预告 $ZKN v2 工厂代币，需观察是否公开发售）
- reject (19): @kaleb0147（这是一个个人 NFT 和 Space 主持账号，并非项目官方账号，只是在代发 Perle Labs 的宣传内容）, @Hector001X（个人 NFT 玩家账号，发布 Tosheez 白名单申请和喊单内容，并非项目官方账号）, @X0nderi（低粉丝开发者分析账号，点评 Orrery 等项目，并非自身项目的官方账号）, @BarmanPalak（个人吐槽账号，代发 AskSurplus 数据，并无自有待发项目）, @BreathOfEstova（Monad 上的像素 MMORPG，Public Alpha 已上线，游戏类按规则不收录）, @Qsantabald（Starknet 上的 $QSANTA meme 币合约地址已公开并上线交易，不属于极早期）, @crypto_ninjas（加密新闻媒体账号，只做资讯与 CAS20 标准解读，并非项目方）, @playcambria（Base 上的 MMO 游戏，$RSGP 已于 10-29 上线交易；游戏和已发币项目都不收录）, @pandorfsol（个人开发者/做市账号，推的是 GIWA 测试网第三方项目并带返利链接，并非自家项目的官方账号）, @Dogepay_DRC20（DRC-20 老项目，$DPAY 已上线并持续运营，非极早期、非仍可参与的新盘）, @tavu_app（匿名隐私聊天应用，“即将推出 NFT 社区”属产品功能更新，非代币打新）, @rwaperp（RWA 永续平台已上线运营并进入 reduce-only 限制期，非极早期打新）, @flarememecoins（Flare meme 币查询与链上数据解读资讯号，非代币发射台/打新）, @newonpolsia（Polsia 平台自动公告用户作品，“coming soon”为 AI 应用非加密代币打新）, @USDDecentralize（USDD 去中心化稳定币已上线老项目，收益营销为主，非极早期打新）, @OndoPerps（Ondo 旗下美股/ETF 永续平台已上线运营，非极早期打新）, @SocketAi（$ASK 已发币，CrypticPump 项目目录已运营半年，非极早期打新）, @Firelightfi（Firelight 链上保障协议已上线并约 $50M 覆盖规模，非极早期打新）, @ConnorSullie（该账号是 Firelight CSO（首席安全官）的个人号，不属于项目官号；Firelight 已于 10 月上线，约 5000 万美元活跃承保，因此不满足极早期条件，也没有 mint/预售可参与。）
- 404/失效 (12): @LukasSchubertMT, @Kaleb, @0xcastle_chain, @stagedhappen, @kingprodi, @bladethechamp, @0xSunRun, @influencebyYe, @TrinaVerse, @MakkuOnChain, @NinjaRoninN, @OrdiLinkTrade
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2846)：ufNext=3083, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
