# RESULT R3421

- 时间：2026-12-24 10:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 115.507 -> 115.507 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 663 -> 713 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=76 nonNft=75 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2932923)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @FuzzyBull（创始人个人号，只在推文中问「该在 @sentrylauncher 还是 @hookitfun 发」，无项目官号、无代币名与参与入口，暂列观察。）, @studio_frogs（极早期空壳官号（4 粉、1 推、无 bio、无官网），时间线未取到任何内容或预告，证据不足，先列观察。）
- reject (31): @thenetwork_com（2021 年就上线的「人员搜索引擎」老项目，时间线只有转推、没有原创更新，与加密打新无关。）, @ryanthawks（投资人与 AI coding harness 使用分享的个人号，没有代币发行或链上参与信息。）, @hm_arnold（Turnkey COO 的个人号，内容都是成熟钱包基础设施的 PR 与发布，没有打新入口。）, @jonasgeiping（学术研究者个人号，讨论 ML 论文与 AI agent 文化，完全没有加密项目线索。）, @MinoicAI（工业 AI 公司官方号（已获投、正在招聘），既没有发币，也没有链上参与路径，不属于加密打新。）, @krrishd（NaturalPay 创始人的个人号，推文多为观点与转推，没有官方项目发布或打新入口。）, @PalashKusumwal（CashApp 产品经理的个人号，本轮 0 条原创、20 条转推，没有项目发布或打新线索。）, @DennehyNiall（多家公司 CEO/COO 的个人号，内容是政策与支付行业评论，没有官方代币发布或参与入口。）, @rivool_finance（B2B 财富顾问金融科技公司（Base 黑客松获奖），官号仅 1 条原创且无任何铸币/白名单/公募预告，非加密打新标的。）, @maestrobots（2021 年老项目，Maestro One 产品已全面上线并接入 Avalanche/Elysium，属成熟交易机器人与多链台子，非极早期新盘。）, @Testnetly（测试网/空投教程聚合媒体号，不是项目官方推特，无自身代币或 mint 预告，属资讯媒体不收录。）, @nadoHQ（Kraken 团队做的 Ink 现货/永续/借贷交易所，产品已上线并办 1000Xmas 竞赛，属成熟台子，非极早期打新。）, @dobprotocol（RWA 代币化基础设施（Stellar/Base），官号在讲功能迭代（代币化、定期付款、领取），无代币发行/白名单/公募预告，基础设施类不收。）, @goldenwhalevip（2025 年已上线运营的多链 meme/发射台生态（含 Zcash、Runes 发射台与 480 个奖励资产），非极早期，也无具体开新盘预告，属自我推广老台子。）, @unseendotmoney（已发币 $UNSEEN 并有 5500 万枚回购销毁与多链桥、Hyperliquid 永续交易，产品上线属于存量项目，不再属极早期打新。）, @tydroHQ（Ink 上 Aave 抵押借贷市场，已做到 10 亿美元 TVL 并接入 Kraken Pro，属成熟 DeFi 项目，非极早期打新。）, @fixedratescan（固定利率借贷数据看板/周报类媒体号，非项目官方发行方，也没有任何代币或 mint 预告。）, @roosterwarsnft（个人测试网打卡/返佣日志号（带自有推荐码），非项目官方推特，且自述「不保证价值」，属个人号不收。）, @pocketcoded（Pocket 吉祥物号，仅 1 条 4 月旧推文且无任何发行或 mint 预告，非可参与项目。）, @maxibitcat（个人评论型账号，仅谈比特币/Kaspa 与量子话题，无项目预告或可参与入口。）, @starkfiapp（Starknet 开源 CLI/AI Agent DeFi 工具，产品已上线，无代币、空投或 mint 预告，属基础设施工具。）, @nexchain_ai（$NEX 预售已结束并已上 Uniswap 开放领取，属于已发币上线项目，超出极早期门槛。）, @zama_fhe（已迁移至 @zama 的旧账号，仅 1 条转推且无原创内容，不具筛选价值。）, @ElanInsights（加密数据与行情情报媒体号，仅发布数据解读，不是项目官号也无发行事件。）, @KairosGems（meme 喊单与晒收益 KOL 号，只回放已发生行情，无项目官号预告。）, @BullishCalls_（meme 币喊单 KOL，靠晒收益导流私域 TG，无项目官方发行信息。）, @Immortal_ADP（空投推广与新闻聚合频道，非项目官号，也无自身可参与的发行预告。）, @SOCKETProtocol（2021 年成立的跨链路由基础设施，产品与合作已成熟上线，不属于极早期可参与项目。）, @phantom_web3（个人 Web3 社区管理员/内容创作者账号，仅发表行业感悟并转发他人项目，非项目官号、无自有打新预告，按规则个人号不收。）, @MynerBtcMining（代币 MBTC 已在 Solana/Raydium 发币上线并可在 DEX 交易，仅剩 2027 Q4 上所计划，属已上线项目而非极早期可参与打新，且推文为同文案重复刷屏。）, @mayan（2022 年成立、35K 粉丝的成熟跨链兑换/桥基础设施项目，与 Enso 等已完成集成，处于运营期而非极早期可参与打新，且属基础设施类别，按规则不收。）
- 404/失效 (2): @giwa, @vy_network
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3422)：ufNext=713, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
