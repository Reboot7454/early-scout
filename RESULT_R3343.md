# RESULT R3343

- 时间：2026-12-22 19:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 87（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 4、Mentions 3 + 候选复核 36）
- GetXAPI: balance_total 117.797 -> 117.639 | spendUsdEst≈0.0850
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2997 -> 3047 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=13 nonNft=12 | keywordSentToDs=8 | nonKwSentToDs=10 (probed=26)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2874260)

## 新收录 (3 张)

- getshiftfun｜Shift｜@getshiftfun｜打新｜focus:false｜links.x=https://x.com/getshiftfun｜官号极早期（6 推、3 粉）发布人形机器人租用市场预告视频，官网 getshift.fun 已上线，$SHIFT 即将发行，仍可参与。
- sneaky-sharks｜Sneaky Sharks｜@Sneaky_sharks｜打新｜focus:false｜links.x=https://x.com/Sneaky_sharks｜官号自曝代币分发的钱包收集与 555 个免费 mint 名额（截止 12-30），仍可参与且白名单开放中。
- flop-labs｜Flop Labs / Flop Network｜@flop_labs｜挖矿｜focus:false｜links.x=https://x.com/flop_labs｜Flop Network 官方账号；Testnet 正在运行，矿工和验证者都可以参与；voucher 会转成空投，1,000 个主网席位仍在招募，属于极早期、仍可参与的挖矿项目。

## 观察 / 拒绝

- watch (2): @OpenAlmondHQ（极早期官号（tw=1、fwing=23）无官网、无简介、零条原创推文，无任何预告内容可判断，暂列观察。）, @xlayer（该账号是空账号，没有推文、简介或官网链接，仅由第三方日历 @TapeLaunch 提及，官方账号自己尚未发言，因此暂列观察，不建卡。）
- reject (13): @moto_the_shadow（2,000/2,000 NFT 已全部 mint 售罄（12-21），仅剩 reveal，已不满足仍可参与的极早期条件。）, @0xChqrles（个人开发者账号，讨论 AI 安全与 ERC 提案，非项目官号或打新标的。）, @adraffy（个人 ENS 开发者账号，发布自家工具与像素 NFT 创作，非早期项目官号。）, @BhushitAgarwal（Circle 员工个人号，讨论 TEE/可验证 AI，非项目官号。）, @SpaceSRM（太空遮阳非营利研究机构，非加密项目，也无代币或 mint。）, @hotdogbebrave（个人叙事/生活故事号，与加密打新无关。）, @fouadmatin（OpenAI 安全负责人个人号，讨论模型安全与 Daybreak 计划，非打新项目。）, @naviali386（这是个人空投刷量博主，发布的全是任务和推荐链接，并非项目或发射台的官方账号。）, @Testnetly（该账号是测试网指南聚合站（已有站点和内容运营），属于工具、媒体型项目，并非极早期打新或挖矿项目。）, @trustit01（这是 Telegram 空投和挖矿类推广号（VeryChat、Gido 等项目的下线推荐链接），属于 KOL 或刷量账号，并非项目官方。）, @trustit（该账号主要转发英国学校 IT 服务商的转推和运维内容，与加密打新无关，可能是同名账号。）, @energy_0x（该账号是尼日利亚创意或视频个人号，只做互推，不发布任何项目发行或挖矿时间安排。）, @cryptomedics01（该账号是 Web3 社区经理个人号，发布生活类内容和吐槽，没有项目官方发行信息。）
- 404/失效 (1): @Lift
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3344)：ufNext=3047, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
