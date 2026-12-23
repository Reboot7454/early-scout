# RESULT R3394

- 时间：2026-12-23 20:42 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.921 -> 115.921 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2430 -> 2480 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=371, bytes=2900487)

## 新收录 (3 张)

- bibi20dotcom｜Bibi-20｜@Bibi20dotcom｜打新｜focus:false｜links.x=https://x.com/Bibi20dotcom｜BSC 上 bibi-20 铭文发射台官号，FREE MINT 已上线且仍可参与，属 BNB Chain 铭文首发项目。
- agnt201｜AGNT-20｜@AGNT201｜打新｜focus:false｜links.x=https://x.com/AGNT201｜BNB Chain 铭文发射台 AGNT20 官号，Genesis 铭文活动 4 小时后开启，仍可参与。
- stonkpadink｜StonkPad｜@stonkpadink｜台子/Meme｜focus:false｜links.x=https://x.com/stonkpadink｜Ink上3天新发射台，官号自营且$STONKPAD市值仅$15K，仍可参与，属极早期台子。

## 观察 / 拒绝

- watch (0): 无
- reject (31): @smallxzx（个人交易员/KOL 号，仅讨论 meme 与行情，无项目官号或可参与打新动作。）, @clazoplug（个人交易员分享 PNL 与 meme 观点，非项目官号，无打新动作。）, @EL_Cashador（个人投资者/KOL 号，讨论持仓与市场，非项目官号。）, @tontheneko（个人 KOL/Alpha Caller，讨论 meme 与行情，非项目官号。）, @GiulioRebuffo（以太坊基金会 AI 研究员个人号，讨论模型与工具，非打新项目。）, @ArewaGadgetPlug（个人/生态贡献者号，转发他人 NFT 合作抽奖，非项目官号。）, @GrokCityLIVE（Grok Bot 虚拟城市/游戏类项目，按规则游戏不收。）, @hk4788（个人号，参与他人 mint 与白名单抽奖，非项目官号。）, @ZKGraph（zkGraph已在Solana与Starknet上线且代币已发并锁仓至2028，属已发币上线项目。）, @Testnetly（测试网指南聚合工具/媒体号，非项目首发或可参与打新机会。）, @amiasmg（QED Investors合伙人个人号，属VC个人非项目官号。）, @QEDInvestors（QED Investors为老牌VC机构官号，非加密打新项目。）, @Peplord（PulseChain市场评论KOL个人号，非项目官号。）, @Bakxys（LayerZero Labs CBO个人号，属高管个人非独立项目。）, @CrusherHODL（PulseChain链上分析KOL个人号，非项目。）, @LayerZero_Labs（LayerZero Labs成熟机构官号，仅公告回购ZRO，非极早期打新。）, @dr_pegger（PulseChain宏观/行情分析KOL个人号，非项目。）, @VexicanHexican（PulseChain 生态个人 KOL 号，仅讨论 $pDai/$pwbtc 与 FreeRH，无项目方任何铸造或开盘预告，非项目官号。）, @blakecduncan（Alchemy 员工个人号，讨论以太坊基础设施与 AI Agent 账户，无项目官方发行预告。）, @DeFiTriggs（PulseChain 支持者个人号，95% 为转推与喊单，无项目官方铸造或上线预告。）, @yourfriendSOMMI（YouTube 行情 KOL 个人号，12.8 万推文，内容为大盘与情绪分析，无项目官方预告。）, @LoopScale（Solana 上已上线运营的订单簿借贷协议，规模项目，非极早期，且无代币发行或铸造预告。）, @HalseyHuth（Moonpay/PayBox 从业者个人号，输出 x402 与 AI 技术评论，非项目官号且无发行预告。）, @PayBox（PayBox 为已上线运营的 AI Agent 钱包产品（iOS/Android/桌面/网页），属基础设施，无代币发行或铸造预告。）, @kleffew94（个人号（x402 白皮书合著者），内容为 OpenAI Skydive、FSD 等工具体验，非项目官号，无任何发行预告。）, @Auto_Router（AutoRouter 为 AI 模型路由工具初创，招募 100 家试点团队，属纯 AI 基础设施，无任何代币/mint/预售预告。）, @heypcbai（HeyPCB 为已上线推广的 AI 硬件/PCB 设计平台，流量大但属硬件工具基础设施，官号无任何代币、mint 或预售预告。）, @caleb_banister（这是 LayerZero 联合创始人的个人日常账号，推文没有 mint、预售或新项目上线预告，属于个人账号，不收录。）, @arilitan（前 LayerZero COO 的个人账号，自我介绍为保姆遛狗，几乎只转推，没有项目或打新信息。）, @OndoPerps（这是 Ondo 已上线的股票和商品永续合约产品；perp 类产品应直接排除，且不是极早期项目，也没有 mint、预售或可参与的打新窗口。）, @ProprXYZ（这是已经运营并产生超过 750 万美元收入的 prop 自营交易平台，做 Perps 和 Polymarket 预测市场；它不是早期打新或发射台，也不是可参与的 mint 或预售。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3395)：ufNext=2480, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
