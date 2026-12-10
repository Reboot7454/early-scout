# RESULT R2778

- 时间：2026-12-10 23:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 18.224 -> 18.088 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2800 -> 2850 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=449, bytes=3514786)

## 新收录 (4 张)

- xcleardex｜XClear｜@XClearDex｜台子/Meme｜focus:false｜links.x=https://x.com/XClearDex｜官号自宣多资产永续台自 12.12 主网 genesis、公开测试现已开放，账号仅 6 天且可参与，属极早期官方预告。
- perpdotcity｜Perp City｜@perpdotcity｜台子/Meme｜focus:false｜links.x=https://x.com/perpdotcity｜官号亲自预热 45 万美元预发射竞赛并开放首批访问注册与免费资金账户，极早期仍可参与。
- engravedotfun｜Engrave｜@EngravedotFun｜台子/Meme｜focus:false｜links.x=https://x.com/EngravedotFun｜官号上线一天即公布 14 个币已铸造、论坛与燃烧打广告均开放，极早期且仍可参与。
- shrincsbtc｜SHRINCS｜@ShrincsBTC｜台子/Meme｜focus:false｜links.x=https://x.com/ShrincsBTC｜今日新建官号，官宣「Coming soon」并可直接免费铸造量子安全 BTC 像素块，极早期仍可参与。

## 观察 / 拒绝

- watch (2): @basemintlaunch（Base 上持币者分成的发射台已处于 Live 状态，本身无代币/新发行节点，观察其首个公平发射。）, @HeronMarkets（HIP-3/HIP-4 互换市场已上线，属已发布 DeFi 产品，无代币或新发行节点，仅作观察。）
- reject (28): @RootwalletHQ（ROOT 钱包已于 12.01 正式上线并开放下载，产品已落地，不构成新打新节点。）, @trade_nyx（$NYX 合约已上线并在 Montra 交易，属已发币上线项目，按规则不收。）, @WeightSpaceLabs（AI 研究机构发布神经网络基础模型 Theta，非加密打新项目。）, @stateroot（投资人个人号，时间线全为转推，无自有项目发行信息。）, @cornergirl999（个人生活/电竞向账号，无任何项目发行信息。）, @0xburga（Gondi 联创个人号，推广已上线产品，无新发行节点。）, @BrandonNeal（VC/政策评论个人号，无加密项目发行线索。）, @airtightdotfun（项目代币 $AIRTIGHT 已上线交易并持续回购销毁，属已发币上线项目，非极早期可打新。）, @Nodemonkes（2023 年的 Ordinals 老项目，已上线交易多年，无新发新入口。）, @instinct_xyz（Hyperliquid 永续交易产品已上线运营，官号只做行情晒单，无发新或白名单入口。）, @TapprCash（$TAPPR 代币已存在且开发份额已锁定，应用在运营，属已发币上线。）, @caleb_banister（个人账号，LayerZero 联合创私人言论，非项目官号。）, @arilitan（个人账号，前 LayerZero 高管，无项目预告或参与入口。）, @leandirectory（Solana Lean 工具目录与验证基础设施，属基础设施类，非打新标的。）, @amiasmg（QED合伙人个人账号，非项目主体，无任何打新标的。）, @SelfMadebySP3ND（$MADE已发币且硬件gacha进入开放beta，非极早期仍可参与的打新。）, @QEDInvestors（知名Fintech风投机构官号，非项目方，不做收录。）, @Bakxys（LayerZero CBO个人号，项目及ATLAS已上线，非极早期。）, @LayerZero_Labs（LayerZero官方号，ZRO早已发币的成熟项目，不符合极早期门槛。）, @blakecduncan（Alchemy工程师个人号，属基础设施讨论，非早期打新项目。）, @LoopScale（成熟链上借贷协议已上线运营，非极早期项目。）, @HalseyHuth（Moonpay/PayBox开发者个人号，非独立早期打新项目。）, @PayBox（AI钱包产品已上线运营的成熟项目，非极早期打新。）, @ryanzarick（LayerZero CTO个人号，Zero/ATLAS已上线，成熟项目非极早期。）, @RwandaMinesB（卢旺达政府矿业监管机构官方号，非加密项目，无任何代币或打新动作。）, @SP3NDdotshop（稳定币电商支付产品，2025 年已上线运营，非极早期亦无新发行，属成熟应用。）, @OrdDropz（Ordinals 拍卖/挂单平台，已长期运营且以转推他人项目为主，非极早期新发行。）, @kinetiq_xyz（Elysium 背后既有团队，链已上线主网，属成熟基础设施方而非极早期可参与新项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2779)：ufNext=2850, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
