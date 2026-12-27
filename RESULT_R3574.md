# RESULT R3574

- 时间：2026-12-27 17:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.855 -> 112.85 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2079 -> 2129 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2978674)

## 新收录 (3 张)

- bloxbroker｜BloxBroker's｜@Bloxbroker｜台子/Meme｜focus:false｜links.x=https://x.com/Bloxbroker｜Robinhood Chain 上极早期手续费分红 NFT 台子，官号仍开放购买/融合/租借参与。
- 1secbefore｜One Second Before｜@1secbefore｜打新｜focus:false｜links.x=https://x.com/1secbefore｜数字艺术工作室官号，极早期预热 GOATz Genesis Herd 333 枚 NFT，仍可参与。
- qu4rkpad｜QU4RK｜@qu4rkpad｜台子/Meme｜focus:false｜links.x=https://x.com/qu4rkpad｜BNB Chain 极早期后量子发射台，官号刚发布自发行代币与 ML-DSA-65 签名机制，仍处早期

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号确认 testnet 已开放、可创建并交易代币，仍可参与）
- reject (30): @123_capital（做市商机构官号，仅发布订单簿深度研究，无任何开盘/代币/可参与机会。）, @KarstenPalmer（个人开发者号，发字体/AI实验与教程，非项目官号亦无代币或募集。）, @navirafun（P2E MMO 游戏且 $NVR 已在 Solana 上线并锁dev供应，游戏+已发币不收。）, @minocraft_app（Web3 挖矿 P2E 游戏，已上线运营并已发 MINO 代币，游戏+已发币不收。）, @Prius633372（NFT 合作经理个人号，只发抽奖与代发他人 mint 名额，非项目官号。）, @therealturch（个人号（Stripe 稳定币卡业务负责人），内容为餐厅清单与转推，非项目官号。）, @Money_1Dollar（$1 是 Solana 上已发行两年的 meme，已上多家CEX，属已发币老项目不收。）, @FardeemM（个人号（behold/basis 创始人），发 AI 与生活随想，非打新项目官号。）, @paskywallet（已发币上线（CA 已公布）且为钱包基础设施，非极早期打新）, @amiasmg（个人号（QED 合伙人），非项目官号）, @voutwallet（已上线运营的 RGB 钱包，非极早期可参与项目）, @bitcoin2themars（个人 KOL 号，非项目官号）, @unseendotmoney（已上线并已发币（有 burn tx），非极早期）, @QEDInvestors（老牌 VC 机构号，非打新项目）, @EaglyFi（已上线运营的 Hyperliquid 自营交易平台，非极早期打新）, @Bakxys（LayerZero CBO 个人号，非项目官号）, @epayelysium（$EPAY 已于 12/22 上线 Uniswap v4 流通，属已发币项目而非仍可参与的极早期，不收录。）, @LayerZero_Labs（LayerZero Labs 官方主体号，$ZRO 已上线多年，属成熟基础设施，非打新标的。）, @blakecduncan（个人号（Alchemy 工程师），仅讨论智能账户和以太坊升级，无项目方打新线索，不收。）, @LoopScale（Loopscale 是成熟 DeFi 借贷协议并已发币，并非极早期项目，且与 LayerZero 关键词撞名。）, @HalseyHuth（个人号（PayBox/Moonpay 员工），不是项目官号，仅讨论 x402 和 agent 话题，不收。）, @PayBox（AI Agent 钱包产品已在多端上线，拥有 4.5 万粉，没有铸造或开盘计划，并非极早期打新项目。）, @kleffew94（个人号（x402 作者之一），不是项目官号，没有打新或铸造信息，不收。）, @caleb_banister（LayerZero 联合创始人个人号，不是新项目官号，没有早期打新线索，不收。）, @arilitan（个人号（LayerZero 前 COO），仅两条旧推，不是项目官号也没有开盘信息，不收。）, @omniriskio（AI 加密风控情报账号，最后一次更新停在 6 月，且代币与铸造方面无动作，不是打新标的。）, @RaccooonForge（中文个人开发者账号，仅宣传自研开源工具 TapeCircle/TapeGit，非官方项目打新号，无代币或 mint。）, @upochtech（Robinhood Chain 上的 AI 代理基础设施，产品已主网上线且 bio 已挂 CA，属已发币上线、无打新窗口。）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，讨论 Zero/ATLAS 与后量子，属成熟项目高管个人号。）, @SteakhouseFi（成熟 DeFi 金库与机构咨询项目，2022 年至今运营，无发币或打新动作。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3575)：ufNext=2129, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
