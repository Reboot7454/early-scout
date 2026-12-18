# RESULT R3163

- 时间：2026-12-19 00:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 56（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 131.682 -> 131.623 | spendUsdEst≈0.0540
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 231 -> 281 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=1 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=21)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=445, bytes=2966916)

## 新收录 (1 张)

- chillpillsrh｜Chill Pills｜@ChillPillsRH｜打新｜focus:false｜links.x=https://x.com/ChillPillsRH｜项目自己的官方号已公布完整 mint 时间表：GTD 免费 mint 12-18 22:00 CST 起 24 小时，FCFS 12-19，Public 12-20，现仍可参与，属极早期。

## 观察 / 拒绝

- watch (0): 无
- reject (12): @KarmaWallet_Eco（生态研究/信号媒体号，非项目官号，无打新或发射台属性）, @adlinzainal（个人号，内容为生活与播客运营，非加密项目）, @getshepherdAI（稳定币会计/财务SaaS工具，属基础设施类，非打新项目）, @DominiPay（巴西Pix支付企业服务，属支付基础设施，非打新项目）, @cacao_cash（拉美跨境支付App，属支付基础设施，非打新项目）, @twlexrobinson（个人KOL号，内容为行情观点与吐槽，非项目）, @Letta_AI（AI Agent框架基础设施，非打新项目）, @scufffd（个人号，推广已上线pump.fun代币，非极早期官号）, @pulselpsolana（pump.fun自动LP发射台，代币已上线并已开盘，非极早期）, @NoirStarkHQ（Starknet暗池协议，代币$NOIRSTARK已上线，非极早期）, @mjweb3_（个人 KOL/NFT 玩家号，内容为个人评论与转发他人项目，无自有项目官号定位，也无 mint 或发行可参与。）, @MrBlack4384（个人艺术家/BAYC 藏家号，@theeyesbtc 已是既有老项目，近期内容为抽奖与祝贺，无新发行、无 mint 或预售可参与。）
- 404/失效 (3): @oonacompany, @BARRIERest2026, @erc4626
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3164)：ufNext=281, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
