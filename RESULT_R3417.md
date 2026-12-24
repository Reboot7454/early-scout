# RESULT R3417

- 时间：2026-12-24 08:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 115.554 -> 115.553 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 463 -> 513 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=62 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2925678)

## 新收录 (2 张)

- misfitgalaxymmo｜Misfit Galaxy｜@misfitgalaxymmo｜打新｜focus:false｜links.x=https://x.com/misfitgalaxymmo｜官号自己宣布 1 月 22 日在 Robinhood Chain 发行 $MISFIT 并公布初始 MC/FDV，尚未开盘仍可参与。
- fuseboxhq｜Fusebox｜@fuseboxhq｜Tape/电路｜focus:false｜links.x=https://x.com/fuseboxhq｜X Layer/TapeOut 生态极早期项目（16 粉、官网独立），已入选加速器 11 强，demo 与 SDK 均开放可参与。

## 观察 / 拒绝

- watch (1): @starkfiapp（极早期 Starknet DeFi CLI/AI Agent 工具（19 粉、开源可即时试用），但暂无代币、积分或空投机制，先列观察。）
- reject (26): @jonasgeiping（个人 ML 研究员账号，内容为学术评论，与加密打新无关，非项目官号。）, @cryptonft00（个人 NFT 玩家/KOL 号，转发式点评他人项目（如 Sector_444），非项目自己的官号。）, @AbyssOfGains（已上线链游（$AOG 已发币、游戏可玩），且游戏类不收录。）, @spacejellycoin（官网与推文均确认 $JELLY 已 launched、DEX 已付并加 30x boost，属已发币上线不收录。）, @BertOnInk（$BERT 已发币流通、Inkscriptions/Bertdropper 已运行，非极早期新发行。）, @FuzzyBull（个人号在讨论要用哪家 launchpad，无自家项目官号或任何 mint/预售信息。）, @RyuStudioHQ（老牌 Web3 游戏工作室，近期推文是 X 算法/涨粉教程，无新发行可参与。）, @vitorialima_42（Notion 员工个人账号，内容为职场与写作，与加密打新无关。）, @galdayan1895（Dial 创始人个人号，推的是 AI 客服电话产品，非加密打新或发行。）, @lodhb（TX Ventures 投资人个人号，内容为支付与 fintech 评论，非项目官号。）, @maestrobots（2021年老号、已上线交易机器人与 Maestro One 终端，成熟运营产品，非极早期新项目打新。）, @xiaozhanyangx（个人开发者 KOL 号，混有抽奖与生活内容，非项目官方极早期打新。）, @Testnetly（测试网资讯聚合平台，仅搬运各项目测试网教程，非自身极早期可参与项目。）, @DongBnb（个人 Meme 交易 KOL 账号，非项目官方极早期打新标的。）, @nadoHQ（Kraken 团队已上线交易所（现货/永续/借贷一体），成熟产品非极早期。）, @unseendotmoney（隐私基础设施且已发币上线（$UNSEEN 销毁/跨链/永续），不符合极早期可参与门槛。）, @tydroHQ（Aave 支撑的借贷协议已上线运营（TVL 达 10 亿美元），成熟项目非极早期。）, @ApexRisingio（已发币 $APEX 的多链 DEX/永续/Launchpad，成熟项目非极早期打新。）, @pocketcoded（仅 1 条推文的吉祥物附属号，无独立项目定位或任何发行预告，无法判断为极早期打新。）, @MynerBtcMining（MBTC 已在 Solana/Raydium 流通并反复营销，属已上线代币，非未开盘极早期。）, @SOCKETProtocol（2021 年老项目、跨链路由基础设施，代币与产品早已上线，不属极早期。）, @mayan（2022 年老项目、跨链兑换协议，产品与代币已成熟运行。）, @TacBuild（2024 年 TON/EVM 公链，主网与 $TAC 已上线，且刚发生桥攻击，非极早期。）, @musinoot（个人投研 KOL 号（运营 @xlayerzh），非项目官方账号。）, @MaHaDi71Dm（第三方 NFT/空投信息聚合号，转发他人免费 mint，非项目官方号。）, @RootkitAlpha（个人吃瓜/评论号，推文围绕 NFT 纠纷，无自有项目或发行动作。）
- 404/失效 (1): @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3418)：ufNext=513, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
