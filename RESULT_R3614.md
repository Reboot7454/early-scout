# RESULT R3614

- 时间：2026-12-28 13:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.899 -> 111.895 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 962 -> 1012 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3018569)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @zeta__network（挖矿/大使计划开放但已见 ZX 奖励代币且 fwing=0，疑似资金盘风险高，暂观望。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期 token 发射台，测试网已全面开放仍可参与，官号仅 89 推/63 粉。）
- reject (32): @486LAB（已发币(CA在bio)且产品已上线，非极早期可参与打新）, @mgrczyk（个人号，Anthropic员工个人观点，非项目官号）, @chieftokenbased（KOL/个人观点号，无项目官号与可参与打新）, @FonziAI（AI招聘平台，非加密打新项目，无代币/预售）, @vellbright（游戏项目，规则明确游戏不收）, @aerholdgame（游戏项目，规则明确游戏不收）, @colonythegame（游戏项目，规则明确游戏不收）, @1206Devisjim（个人生活号，无项目无打新）, @orc_id_hq（MMORPG游戏项目，规则明确游戏不收）, @ace（科技评测个人号，无加密项目）, @amiasmg（QED 合伙人个人号，仅发 VC/金融科技观点，无任何项目打新或 mint 预告。）, @satflow（2023 年起的 Ordinals 交易/借贷市场，产品已上线运营，非极早期。）, @perceptroncloud（2023 年起的 AI 推理云服务，属基础设施已运营；单条 pump 地址无官方发行说明。）, @QEDInvestors（老牌风险投资机构账号，仅发行业报告与观点，非打新项目。）, @ord_net（已上线运营的 Ordinals 集藏交易枢纽（荷兰拍已开），属成熟台子非极早期发行。）, @interlinklabsas（已有代币（oITLG/ITL）的老项目印度分区号，谈 2027 路线图非极早期发行。）, @Bakxys（LayerZero CBO 个人号，仅评述 ATLAS 上线，非独立项目官号。）, @Ordinal_io（2023 年起的 Ordinals 市场，仅展示既成交易与上架，非极早期打新。）, @LayerZero_Labs（LayerZero已发币上线且官号仅公告增持ZRO，属成熟项目，非极早期可参与打新。）, @trygamma（Gamma.io为成熟比特币NFT发行平台，近期仅为常规合集推荐与运营，无新发行窗口。）, @612ceros（交易所返佣KOL与行情分析号，发布BTC/ETH行情内容，非项目官号。）, @blakecduncan（Alchemy工程师个人号，讨论AI智能账户与以太坊升级，非打新项目官号。）, @LoopScale（Solana借贷协议已运营，新增SMB金库为常规业务，非极早期可参与打新。）, @HalseyHuth（PayBox/MoonPay成员个人号，主要转发与行业评论，非独立项目官号。）, @PayBox（AI Agent钱包产品已上线iOS/Android/Web，属成熟产品而非极早期打新。）, @kleffew94（个人号，讨论x402与AI代理话题，非项目官号，无新发行。）, @caleb_banister（LayerZero联合创始人个人号，所属项目已发币成熟，无新发行。）, @arilitan（个人号转发为主，仅提及早期投资经历，非项目官号且无具体打新信息。）, @extendedapp（perp DEX 项目已发行 XTEN 代币并进入空投签署/回购阶段，属已上线成熟项目，不符合极早期仍可参与门槛。）, @omniriskio（AI 加密风险情报分析工具，无 mint/预售/发币节点，且最新推文停在 6 月，非极早期可参与项目。）, @lifofifo（ord.net 创始人个人账号，内容为 Ordinals 市场运营宣传，非项目官号也不是极早期新盘。）, @Qgg1688（独立开发者/个人 KOL 账号，分享 AI 工具、TapeGit/TapeSentinel 及行情观点，非极早期打新项目官号。）
- 404/失效 (3): @https, @marygooneratne, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3615)：ufNext=1012, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
