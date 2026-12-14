# RESULT R2946

- 时间：2026-12-14 11:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 30.287 -> 30.11 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1849 -> 1899 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2850987)

## 新收录 (1 张)

- runes-fun｜Runes.fun｜@Runes_fun｜台子/Meme｜focus:false｜links.x=https://x.com/Runes_fun｜官号自宣 $RUNE 将在数分钟内于 Pumpfun 公平发射，Solana 发射台处于极早期且可参与。

## 观察 / 拒绝

- watch (1): @Elysticxyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium上极早期perp基础设施官号，已发代币CA并发布预告视频）
- reject (32): @VaneAILab（AI设计工具个人创作者号，非加密打新项目）, @t3dotcodes（AI编程应用，非加密打新项目）, @SparklingAI（已上线交易应用，非极早期打新）, @UpscaleTrade（已运营prop firm，非极早期打新）, @Sikes_（个人号，非项目官号）, @0xend（个人号，非项目官号）, @MYTO_fantasy（Base上Fantasy Football游戏，游戏类不收）, @qryptbtc（已发币上线(pump)的量子抗性钱包，非极早期）, @perpchute（黑客松项目，未上主网无代币发行）, @santahatgp（代币已上线一年并公开合约地址，属已发币老项目，而非极早期可参与标的。）, @perptools（DEXTools 官方永续 DEX，产品已上线且运营一年多，属成熟基础设施。）, @OrdiLinkTrade（$ORDILINK 已在主网流通并有回购销毁，产品上线，属已发币项目。）, @Himpool_（匿名矿池，属挖矿基础设施，不在打新收录范围。）, @crypto_ninjas（加密新闻媒体号，仅解读 CAS20 等标准，按规则媒体科普号不收。）, @LayerZero_Labs（仅 2 条推文、零互关的疑似仿号，LayerZero 本身也非极早期新盘。）, @TheSuitedApes（2024 年已发行的 Robinhood Chain NFT 项目，处于解谜营销期，非极早期新盘。）, @signyxtech（新币信号与模拟工具，已正式运营并推订阅，属数据工具而非打新项目。）, @caleb_banister（LayerZero 联创个人号，按规则个人账号不收录。）, @arilitan（个人号，前LayerZero COO，发帖为个人感慨，非项目官号也无打新预告）, @amiasmg（QED投资人个人号，讨论fintech与AI，非项目官号）, @QEDInvestors（风投机构官号，发布行业报告与播客，非打新项目）, @Bakxys（LayerZero CBO个人号，ATLAS已上线，非极早期新项目）, @blakecduncan（Alchemy基建工程师个人号，讨论量子与政策，非打新项目）, @LoopScale（已上线的订单簿借贷协议，运行中并有安全事件，非极早期打新）, @HalseyHuth（Moonpay/Paybox开发者个人号，发AI话题，非项目官号）, @PayBox（已上线运营的AI Agent钱包产品，多端可用，非极早期打新）, @newonpolsia（平台自动播报新用户应用的机器人号，非单一极早期项目本身）, @omniriskio（已运营的AI加密风险情报分析工具，内容为行情洞察，非打新项目）, @nero_eth（以太坊基金会研究员个人号，讨论 PQ 升级，无自有项目/打新或 mint 预告。）, @sisidev（TapeOut 社区建设者个人号，宣传已发币的 $BEM，非项目官号。）, @spongemochi（个人建设者，做 TapeTape 开源 SDK，非项目官号且 TapeOut 已上线。）, @Tapekoala（TapeOut 社区建设者/推广号，非官方项目号，无自有 mint 或可参与新标的。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2947)：ufNext=1899, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
