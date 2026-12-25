# RESULT R3490

- 时间：2026-12-25 23:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.478 -> 114.473 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 996 -> 1046 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2983632)

## 新收录 (1 张)

- observevalue｜ObserveValue (OV)｜@ObserveValue｜打新｜focus:false｜links.x=https://x.com/ObserveValue｜项目自有官号，在 Robinhood 链做免费 mint，正持续开放首批 500 个 EVM 钱包白名单，仍可参与。

## 观察 / 拒绝

- watch (2): @1XDEGENX（极早期新号（2026-12 建号、零推文）自称 @x039panda 创始人，尚无任何官方预告或 mint 信息，先观察。）, @redactpad（官号极早期（2026-12-23 建号，83 粉）自称 private token launchpad，但 0 推文、官号自己未发任何预告，先列观察下轮重判。）
- reject (31): @ayoolag60（个人内容/数据分析KOL，只转发他人项目白名单抽奖，不是项目自有官号。）, @Super_Guyue（BNB/Flap 生态个人 KOL，内容为行情复盘、撸毛与抽奖，非项目官方号。）, @jcspinell（CollabFund 普通合伙人个人号，只发投资观点，无任何打新项目。）, @RyanMWexler（SignalFire 企业投资 VC 个人号，仅讨论 AI/招聘话题，非项目官方。）, @arpanpunyani（Garuda VC 创始人个人号，内容为投资项目宣传，非项目官方号。）, @christine_tsai（500 Global 首席执行官个人号，生活/活动内容，与打新无关。）, @AtomusVentures（风投机构账号（39 关注、零推文），非代币发行/打新项目官号。）, @avhidotsol（@ordrtrade 创始人个人号，产品已上线（Titan Exchange），属成熟工具非极早期打新。）, @grokmetaverse（已上线预售并宣称多所交易所上线，属已发币/老项目且为典型资金盘式营销，非极早期可参与打新。）, @orxyne（定位为代币索引API/MCP基础设施工具，非打新发射台或代币首发，按规则基础设施不收。）, @amiasmg（QED Investors合伙人个人号，内容为VC/金融科技观点，非项目官号。）, @deadpouule（Hookit平台创始人个人号，平台已上线运营并已发币，非极早期新项目。）, @xploralx（Mine-to-Earn应用已上线Open Beta并已发XPLX代币，属已上线老项目。）, @QEDInvestors（风投机构官号，内容为金融科技行业报告，非打新项目。）, @Zibitechfun（Solana后量子安全基础设施SDK，非发射台或代币首发，按规则基础设施不收。）, @Bakxys（LayerZero Labs CBO个人号，内容为ATLAS等已上线产品，非极早期打新。）, @donordotcharity（已在Flap上线并发行$DONOR代币、完成多轮募资，属已发币上线项目。）, @clanker_world（Clanker发射台已成熟运营并大量发币，属老项目，非极早期。）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 已发币上线且为成熟跨链基础设施，仅发国债式增持公告，非极早期打新。）, @Hannah_juzi（中文个人交易记录与行情解读 KOL，非项目官号、无打新动作。）, @blakecduncan（Alchemy 工程师个人号（前 ZeroDev/以太坊基金会），属个人技术分享，非项目官号。）, @world_of_stark（Starknet 上链上卡牌游戏，游戏类按收录门槛不收；虽官号极早且 testnet 公开试玩，仍仅列最低优先级记录。）, @LoopScale（Solana 上成熟链上信贷/借贷协议（3.6 万粉），产品与资金池已长期运行，属老项目非极早期打新。）, @HalseyHuth（个人号（Moonpay/PayBox 成员、x402 生态），以行业观点与转推为主，非项目官号。）, @PayBox（面向 AI Agent 的钱包/支付产品，iOS/Android/桌面已上线运营，属成熟基础设施产品且无代币发行，不属极早期打新。）, @kleffew94（个人号（x402 白皮书合著者、前 Coinbase AI GTM），技术观点分享为主，非项目官号。）, @caleb_banister（LayerZero Labs 联合创始人的个人账号，发帖稀疏且多为梗图，非项目官号亦非新项目。）, @arilitan（个人号（前 LayerZero COO 现自称保姆遛狗），仅有转推与闲聊，无任何项目官号、mint 或预售预告，不建卡。）, @AnubisLayer1（主网已于 4 月上线，已有 2.8 亿笔交易与 20 万合约，属已上线老项目且无新 mint/白名单可参与，按规则不收。）, @omniriskio（AI 风险情报/行情观点类账号，推文均为泛泛的市场叙事，无代币发行、mint 或白名单预告，属资讯基础设施类，不收录。）, @J72MeDia（足球集锦剪辑工作室账号，与加密打新完全无关，直接排除。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3491)：ufNext=1046, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
