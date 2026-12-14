# RESULT R2943

- 时间：2026-12-14 10:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 133（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 30.816 -> 30.667 | spendUsdEst≈0.1310
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1699 -> 1749 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=22 nonNft=19 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2850860)

## 新收录 (1 张)

- guinssociety｜Guins Society｜@Guinssociety｜打新｜focus:false｜links.x=https://x.com/Guinssociety｜官号自述 1200 个 OG 免费 mint 名额、GTD 白名单正在申请且为最后机会，极早期仍可参与。

## 观察 / 拒绝

- watch (2): @posterachain（极早期 post-quantum L1，官号活跃、社区与版主招募已开启，但暂无代币、mint 或可参与路径，且属基础设施类。）, @perpchute（Solana Phoenix 清算救援工具，黑客松项目、未上主网且无代币，属工具型基础设施，列观察。）
- reject (24): @Elysticxyz（Elysium 上的 perp 项目，按规则属硬排除类；且 $ELYSTIC 代币合约已上线，不属极早期。）, @MYTO_fantasy（Base 上的梦幻足球游戏已上线并免费开赛，属已上线游戏应用，无 mint 或代币发行。）, @qryptbtc（抗量子金库产品，代币已在 Solana 上线（CA 已公布），属已发币项目。）, @Lewis_burgess（个人交易者号，仅 1 条原创「Gm... Let's talk」，无项目方与打新信息。）, @asiangirlintech（个人生活/活动类账号，讨论线下聚会与 Solana 活动，无任何项目方发行动作。）, @tcoratger（以太坊基金会研究员个人号，讨论抗量子 EIP 与代码，非项目发行方。）, @mustafa01ali（Shopify 工程负责人个人号，内容为职业建议与自建工具，与打新无关。）, @perptools（已上线成熟perp DEX，非极早期打新）, @OrdiLinkTrade（已发币上线并有回购销毁，非极早期）, @Himpool_（挖矿矿池运营号，非打新发射）, @eadxofficial（成熟交易所IEO，非极早期新项目）, @crypto_ninjas（新闻媒体号，非项目官号）, @newonpolsia（AI平台用户公告号，非加密打新）, @NoosProtocol（已发币上线运营，非极早期）, @EkuboProtocol（成熟AMM基础设施，非极早期打新）, @pecunfinance（已发币$PEN上线，非极早期）, @Zun2025（个人研究KOL号，非项目官号）, @Fizzy_web3（个人KOL号，宣传已上线的TapeOut/$BEM生态，非官方极早期项目。）, @FantasyWhales（AI行情机器人播报号，非项目方，无任何打新信息。）, @xing8047（个人号，宣传TapeOut生态并拉人入游戏充值，非官方项目号。）, @DX_VAI_（Web3 KOL内容创作者，宣传TapeOut，非官方极早期项目号。）, @EMPEROR158519（个人分析号，宣传TapeOut/Tape Stream等既有产品，非官方极早期项目。）, @zh（个人软件工程师号，发技术/生活内容，无任何打新预告。）, @xlayer（空账号，0推文0简介，非官方XLayer项目号，无任何信息。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2944)：ufNext=1749, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
