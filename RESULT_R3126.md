# RESULT R3126

- 时间：2026-12-18 06:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 136.455 -> 136.304 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1498 -> 1548 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=2924447)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @orisondev（项目官号（官网 orison.dev 已建、0 推文），极早期但无任何预告或参与入口，待其发声再判。）, @SnsorXbt（个人 CM 号替 @AlienatedRH 宣传 OG/GTD 免费 mint，非项目官号，需看官号 @AlienatedRH 自身发声。）, @OrdDropz（Ordinals 发射台，官号近 21 条仅 1 条原创且只是推介他人 BTC LAND 拍卖，未公布自身新发射、白名单或时间，暂列观察。）
- reject (31): @am_kyrian（个人 NFT 账号换号自述，无项目实体、官网与任何预告，非项目官号。）, @AgentBotega（AI Agent 支付观点与数据科普内容号，无任何项目预告或参与入口，2024 年注册非极早期。）, @RealCashpig（艺术家/媒体创始人个人号，其 @AI_SlopRH 已在 OpenSea 上线可 mint，非极早期未开盘。）, @coopwrenn（Instaclaw 创始人个人号，AI Agent 产品已上线运营且属基础设施，不属打新。）, @Logan_Onchain（Web3 产品实测评测 KOL 号，非项目官号，无自营发行或预告。）, @clipsbyaditi（播客剪辑个人号，只产出内容切片，无项目或发行信息。）, @kboysen（科技公关个人号，近期推文为 10-11 月公关与生活内容，与打新无关。）, @griffinjack（VC 个人号，仅发 agent 套利等观点帖，无项目官号预告与参与入口。）, @DEFADE_（多链扫链信号与风险卡片工具，已运营且有付费社群，非新项目打新或可参与铸造）, @perptools（DEXTools 官方永续 DEX，已上线并接入 LayerZero ATLAS，成熟产品无打新动作）, @davincigraph（Hedera 发币工具套件老项目（2022 起），Launchpad 刚登测试网，属基础设施非打新首发）, @crypto_ninjas（加密新闻资讯站，只发安全、监管与行情报道，非项目官号）, @LayerZero_Labs（LayerZero Labs 公司号，ZRO 早已上线，内容仅为财库增持与免责声明）, @MynerBtcMining（MBTC 已在 Solana/Raydium 上线流通，宣称 2027 Q4 上所，属已发币高风险项目）, @Divert_Security（企业级网络安全反侦察平台，发布攻击者 IP 情报，非加密打新项目）, @caleb_banister（LayerZero Labs 联合创始人个人号，零散闲聊，非项目官号）, @Dog_Planet_ERC（2021 年老 NFT/多代币项目，DP、DPC、DPS 已在 Base 挖矿运行，非极早期）, @DogiDrc20（2023 年 Dogecoin DRC-20 社区币 DOGI 已上线流通，老项目非打新）, @EverValueCoin（代币 EVA 自 2024 年起已上线并每日披露 Burn Vault 数据，属于已发币老项目，非极早期也无可参与新盘。）, @arilitan（个人账号，内容为个人动态和转推，无项目官方信息。）, @amiasmg（QED 合伙人的个人观点账号，非项目官方号。）, @QEDInvestors（风险投资机构官号，内容为行业报告，非可参与的极早期项目。）, @Bakxys（LayerZero 高管个人号，仅转推公司动态，非项目官号且无打新入口。）, @blakecduncan（Alchemy 工程师个人号，讨论协议升级，非项目官方号。）, @LoopScale（Solana 订单簿借贷协议已上线运营多年并持续上新金库，属成熟项目，非极早期且无 mint 或预售。）, @HalseyHuth（个人账号，内容为求职、投资与项目推荐，非项目官号。）, @PayBox（PayBox 产品已在 iOS/Android/桌面端上线，非极早期，官号也无 mint、预售或公号预告。）, @ApyPulsePro（DeFi 收益数据与科普内容账号，非项目官方号，也无任何发行或参与入口。）, @omniriskio（AI 加密风险情报工具，无代币发行、mint 或白名单等参与动作，推文停在 6 月且无最新预告，非打新标的。）, @Icebergdotcash（$ICE 已发币上线并已运行一年多的 prop firm，DEFADE 标记 100/100 极端风险且自 $8.6M 高点跌 97%，属已上线老项目。）, @ryanzarick（LayerZero Labs 联合创始人兼 CTO 的个人账号，非项目官号；LayerZero/Zero 均已上线，无 mint、预售或白名单动作。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3127)：ufNext=1548, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
