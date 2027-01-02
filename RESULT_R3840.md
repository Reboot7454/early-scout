# RESULT R3840

- 时间：2027-01-02 08:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.329 -> 104.319 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2911 -> 2961 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=380, bytes=2996660)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号开放封闭 beta 并上线 Pre-TGE 空投 Season 1（1.2M $LCI，2027 Q1 TGE），仍未发币、可参与）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer、DogeOS 上的极早期发射台官号，主网已上线并可创建代币，按发射台收录仍可参与）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 关联的 GIWA 链官方号，官方明确主网尚未启动、测试网（Sepolia/Karst 硬分叉）运行中，仍属极早期且可参与。）
- reject (31): @miltonappl3（个人文学与宗教随笔号，全部推文与加密打新无关，非项目官号无任何预告。）, @Andrey_10gwei（链上侦探个人号，自建 Polymarket PnL 工具但无代币、无 mint 或预售，属个人/工具非打新。）, @kus_inaa（NFT 收藏家/主持的 KOL 号，只是转述 @hey_its_doodoo 等他人 mint，自身无项目官号预告。）, @NPC_68（空投/链上 alpha 研报 KOL 号，仅分析 @metricxyz 积分与估值，非项目官号、无自家 mint。）, @lone13z（中文个人号，记录学 AI 做抖音小游戏的副业过程，已退坑币圈，无任何加密项目。）, @AgentDrop（0 条推文、无简介无官网、粉丝 9，账号空壳无法核实任何项目或预告。）, @oslopraiz（NFT 收藏家个人号，日常闲聊与喊单（@hoojafun、@Froglings），无自有项目或官号预告。）, @Twinspalace（WL 搬运/预告号，内容均为 @whalesonink、@Wizart_INK、@Wooblz_rh 等他人项目，自身无项目；应改审上述项目官号。）, @ATLASDegens（Ink 链 5,555 NFT 已于 2026-10-26 mint 并 sold out 上线，属已发币上线老项目，不再极早期可参与。）, @nftpricefloor（2021 年即存在的 NFT 数据聚合平台，本轮只是网站改版公告，无打新或首发机会。）, @Treggs6（个人账号，内容为 builder 观点与 @Seedplex_io 相关感慨，无自家项目 mint、候补或可参与入口）, @DogiDrc20（2023 年已发行的老 DRC20 代币项目（1.1 万+持仓），仅预告新市场，非极早期可参与打新）, @amiasmg（QED 投资人个人号，无项目官号身份与打新、空投入口）, @kaleidoswap（BTC RGB 钱包和兑换产品已上线主网，无代币或 mint 预告，属已上线基础设施）, @QEDInvestors（老牌 fintech VC 机构号，与打新、可参与发行无关）, @LiquidiumFi（BTC 借贷产品已上线运营（年借贷 583 万美元），无新 mint 或空投参与入口）, @Bakxys（LayerZero Labs 高管个人号，非项目官方账号）, @sonsofsatoshi0（2024 年起 Ordinals 藏品，推文是旧宣传，无现行 mint 或可参与入口）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已公开发币上线，属老项目，且仅 2 条推文为财库买入公告，无新发射。）, @blakecduncan（个人账号，Alchemy 工程师，内容为以太坊/EIP 技术随笔，非项目官号且无任何发射预告。）, @LoopScale（Solana/BTC 上已正式上线的订单簿借贷协议，3.6 万关注，产品与多个金库均正常运行，非极早期。）, @HalseyHuth（个人号（MoonPay/PayBox 团队成员），以行业观点输出为主，非项目发射官号。）, @PayBox（已上线的 AI Agent 钱包产品（4.5 万关注、575,000+ 用户），属成熟基础设施产品，非极早期且无代币发售。）, @kleffew94（个人号（x402 合著者、前 Coinbase），内容为 agent 交互范式讨论，无项目发射。）, @caleb_banister（LayerZero 联合创始人个人号，长贴多为图片/短句，与机构号同属已发币老项目体系。）, @arilitan（个人号（前 LayerZero COO），仅 2 条原创，内容为个人感慨与投资表态，无项目发射。）, @omniriskio（AI 加密风控情报工具号，仅发布通用风险随笔，无任何 mint/白名单/上线预告，且最近更新停留在 6 月。）, @iruletrenches（个人交易员/KOL 号，推文多为 Solana meme 喊单与夸赞 X Layer 的口水贴，无任何项目官方预告或可参与入口，不属项目官号。）, @mboilyETH（个人比特币生成艺术家号，DMT-CENT 拍卖已结束（unboxing 已发），并非项目官号，也无仍可参与的极早期新盘。）, @Arietoshi（Ordinals 艺术家个人号，Ordskul 与 DigiGolds 已运营多时（原创仅 3 条多为转推），属存量 NFT 项目而非极早期新盘官号。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人号（非项目官方账号），且 Zero/ATLAS 已上线、ZRO 早已发币，属成熟项目而非极早期可参与标的。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3841)：ufNext=2961, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
