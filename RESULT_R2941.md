# RESULT R2941

- 时间：2026-12-14 09:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 127（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 31.157 -> 31.015 | spendUsdEst≈0.1250
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1599 -> 1649 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=19 nonNft=17 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2849177)

## 新收录 (2 张)

- wiseapesclub｜Kîwamî (WiseApesClub)｜@WiseApesClub｜打新｜focus:false｜links.x=https://x.com/WiseApesClub｜官号自宣 3333 只猿 NFT，12 月 mint 且已开放 Vaultlings 持有者 GTD 白名单，属极早期仍可参与，按新门槛无需具体钟点即收。
- devinci-bot｜DeVinci｜@DeVinci__Bot｜台子/Meme｜focus:false｜links.x=https://x.com/DeVinci__Bot｜官号自建发射台已在 Robinhood Chain 测试网开放测试、可免费领取测试 ETH，仍可参与

## 观察 / 拒绝

- watch (1): @vibedcards（项目官号极早期、有 video 预告且产品可参与，但推文只讲虚拟卡与 API，未见新代币/mint 窗口，列观察。）
- reject (22): @Lewis_burgess（个人交易员/KOL 账号，无项目官号属性与任何打新预告。）, @asiangirlintech（个人号，内容为线下社群与生活分享，@getofflinexyz 为线下活动社群而非打新项目。）, @tcoratger（以太坊基金会研究员个人号，讨论 PQ/协议规范，属研究型个人号不收。）, @mustafa01ali（Shopify 工程负责人个人号，讨论 AI 工具与自建应用，非项目打新。）, @HadickM（Dragonfly 合伙人个人 VC 号，发观点与行业讨论，非项目官号。）, @alteperfect（KOL/营销个人号，内容为互动与推广，无自有项目官号预告。）, @Amnaaach_（1/1 NFT 艺术家个人号，提及 @tinyterminal_ 仅为第三方点评，非其官号。）, @Iam_niekel（项目推广/增长营销个人号，代发 Midnight、perptools 等第三方内容，非项目官号。）, @crypto_ninjas（新闻资讯媒体号，只解读 CAS20/量子安全等新闻，非项目官号且非极早期）, @newonpolsia（AI 软件工作室流水账账号，只发产品 Live soon，无链上铸造或代币线索）, @NoosProtocol（代币已上线流通并持续调整排放、DEX 池撤流动性，属已发币项目非极早期）, @ForStockzOnly（个人 NFT 收藏号，只是转发第三方 Omnivein 的 RTPnft 铸造，非项目官号）, @EkuboProtocol（Starknet 上已上线运营的 AMM/DEX，做隐私兑换与 LP 激励，非极早期打新）, @SquishTardio（个人 KOL 号，仅提及第三方 RTPnft 的 GTD 时间，非项目官号）, @perptools（已上线的永续 DEX（DEXTools 系），有推荐返佣与现货交易，非极早期打新）, @Zun2025（个人 DeFi 研究员/安全开发者号，只点评 Legion 上的销售，无自有打新）, @xing8047（个人号拉人进 TapeOut 游戏充值返佣，属游戏类且非项目官号）, @FantasyWhales（AI行情播报机器人，非项目官号，无任何打新或预售预告）, @DX_VAI_（KOL个人号，仅做TapeOut内容创作，无自有项目或可参与打新）, @EMPEROR158519（个人分析师号，发布TapeOut解说视频，非项目官号无可参与打新）, @zh（个人软件工程师号，发布开源CLI钱包，属个人/基础设施，无打新预告）, @xlayer（0推文空号，撞名非X Layer官方（官方为@XLayerOfficial），无任何项目信息）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2942)：ufNext=1649, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
