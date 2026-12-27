# RESULT R3568

- 时间：2026-12-27 14:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.982 -> 112.982 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1779 -> 1829 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=400, bytes=2977603)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号宣布 testnet 已开放可创建代币，仍可参与。）, @epayelysium（EPay 是 @Enter_Elysium 上的自托管新银行，$EPAY 已于 12-22 在 Uniswap v4 迁移上线，非极早期打新、现无 mint/预售，仅可跟踪其 Elysium 部署进展。）
- reject (32): @OneTrillions（代币已在 Solana 上线并上 DexScreener，属已发币项目，非极早期可参与。）, @playlootmine（2.5D 提取类 RPG 游戏，按规则游戏类不收。）, @BaseChain（2017 年老号，内容为 Ordinals 艺术收藏，非极早期打新项目。）, @playheistcity（浏览器多人游戏已上线并发行 $HEIST，属游戏类且已发币。）, @Cyberzks（个人 KOL 号，内容为 RGB 资产科普与喊单，非项目官号。）, @FanAccountPyon（粉丝账号且代币已上线，非项目官号、非极早期。）, @01Resolved（链上财务数据研究平台，属基础设施/数据服务，非打新项目。）, @VanishNetwork_（$VANISH 已上线 DexScreener 且发射台已开放，属已发币项目。）, @INKYETH（代币已在 Ink 链上线并公布合约，属已发币项目。）, @catcursormeme（代币已在 Solana 上线并上 DexScreener，属已发币项目。）, @Merovantsbs（已发币 $MRVT 并上线 DEX，属已上线项目，非极早期打新。）, @paskywallet（钱包产品已发币 $Pasky 并持续运营，属老项目非极早期。）, @amiasmg（QED 投资人个人号，非项目官号，不收。）, @robidinos（NFT 项目已 Free Mint 上线并售罄，属已上线老项目。）, @SimiWallet（钱包产品已发币 $SIMI 并持续运营，属老项目非极早期。）, @unseendotmoney（Hyperliquid 隐私交易产品已发币并上线多市场，属老项目。）, @QEDInvestors（传统风投机构官号，非加密打新项目，不收。）, @EaglyFi（Hyperliquid 上 prop firm 产品已运营并上线积分，属老项目非极早期。）, @Bakxys（LayerZero 高管个人号，非项目官号，不收。）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 早已发币上线，属成熟老项目，非极早期可参与打新。）, @blakecduncan（个人号（Alchemy 工程师），内容为以太坊/AI 见解，非项目官号且无打新动作。）, @LoopScale（Loopscale 为 Solana 上已运营的借贷协议（3.6 万粉），属成熟老项目，无早期参与机会。）, @HalseyHuth（个人号（Moonpay/PayBox 成员、投资人），内容为行业评论与项目推荐，非项目官号。）, @PayBox（PayBox 为已上线多端（iOS/Android/桌面）的 AI Agent 钱包产品，无代币发行或早期参与窗口。）, @kleffew94（个人号（x402 白皮书合著者），内容为 Agent 界面与行业观察，非项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，推文多为转推/短评，非项目官号且无早期参与机会。）, @arilitan（个人号（前 LayerZero COO），仅两条历史推文，非项目官号、无打新内容。）, @omniriskio（OmniRisk 为 AI 加密风险数据工具号，推文是泛行情风险警句，无 mint/预售或可参与的早期发行。）, @mboilyETH（这是个人比特币生成艺术家账号，DMT-CENT 拍卖已经结束，并非项目官号，也不是仍可参与的极早期打新。）, @Arietoshi（这是个人 Ordinals 艺术家账号，Ordskul 与 DigiGolds 均为既有收藏并正在办圣诞抽奖，并非极早期新项目的官号。）, @King_Memento（这是个人 KOL 交易吐槽账号，主要内容是点评和喊单各类发射台，没有自有新项目的官号和可参与打新。）, @ryanzarick（这是 LayerZero 联合创始人的个人号，ATLAS 与 Zero 已上线，并非仍处于极早期、可参与的新项目官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3569)：ufNext=1829, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
