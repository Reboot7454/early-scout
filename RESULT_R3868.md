# RESULT R3868

- 时间：2027-01-02 22:52 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 93.325 -> 92.505 | spendUsdEst≈0.1400
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1194 -> 1244 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=396, bytes=3024946)

## 新收录 (2 张)

- mugshotxyz｜The MugShot｜@mugshotxyz｜打新｜focus:false｜links.x=https://x.com/mugshotxyz｜极早期官号（tw=2,fwing=1），官号预告booking开放，仍可参与
- evmsocial｜evm.social｜@evmsocial｜打新｜focus:false｜links.x=https://x.com/evmsocial｜极早期官号（tw=12），官号预告明日上线Ink，仍可参与

## 观察 / 拒绝

- watch (2): @relicsrascals（官号0推文，仅bio写coming soon，无任何官号动态可核实）, @eidoschain（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号正在公开 Genesis Sale（$0.05/EIDOS），极早期 L1 且仍可参与，符合收录两条。）
- reject (30): @olxlekan（个人KOL号，内容为WL抽奖转发，非项目官号）, @Fw_Credox（个人号，内容为WL抽奖与日常闲聊，非项目官号）, @QwaddlePad（Genesis已售罄且mint已取消，项目已上线，非极早期）, @0xwindy7（个人号，内容为生活随笔与闲聊，非项目官号）, @jiaodu668（KOL/媒体号，内容为梗与角度解读，非项目官号）, @Dylanbtc1（个人KOL号，内容为行情与生活评论，非项目官号）, @MintsOnchain（社区/合作号，仅发合作公告与抽奖，非项目官号）, @xCryptoParadise（已发币($SEAL)且为老牌KOL/DAO号，非极早期可参与项目）, @LayerZero_Labs（LayerZero官方实体号，已发ZRO，非极早期）, @pumper_official（已发币PUMPER且刚发生安全事件，非极早期）, @OfficeGreenpi（Pi生态电商挖矿项目，已运行多年，非极早期）, @luciaprotocol（已启动$LCI空投Season1并公布TGE Q1 2027，属已发币/老项目）, @patientzero_sol（已发币($0)并上线交易，属已发币项目）, @interlinkAg（InterLink大使个人号，非项目官方号）, @caleb_banister（LayerZero联合创始人个人号，非项目官方号）, @Spawneth（AI游戏项目，规则明确游戏类不收）, @arilitan（LayerZero前COO个人号，非项目官方号）, @xboundai（开源 AI agent 工具账号，无代币/预售/mint，不属于打新。）, @amiasmg（QED 合伙人个人号，发布 fintech/AI 观点，非项目官号。）, @CoinbellAI（AI 行情分析与 BTC 日评账号，无代币发行/预售，非打新。）, @QEDInvestors（老牌 fintech VC 机构官号，发布行业报告，非打新项目。）, @pac_computer（个人 AI 代理云电脑产品，无代币/预售/mint，非打新。）, @Bakxys（LayerZero Labs CBO 个人号，项目已上线成熟，非新打新。）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊与 AI 基础设施，非项目官号。）, @LoopScale（已上线 Solana 借贷协议，产品成熟且无新代币预售，非极早期打新。）, @HalseyHuth（PayBox 成员个人号，推广 AI 钱包产品，无代币发行/预售，非项目官号。）, @PayBox（已上线成熟产品（45k 粉、iOS/Android/桌面端可用、获奖），非极早期新项目，无 mint/预售可参与。）, @omniriskio（AI 风险/鲸鱼数据行情分析工具号，3565 推老号，无 mint/预售，属基础设施不收。）, @ryanzarick（LayerZero 联合创始人个人号，谈 ATLAS/Zero 等已上线内容，非项目官号亦非极早期。）, @SteakhouseFi（机构级 DeFi 金库与顾问项目已上线（13.5k 粉），无 mint/预售，非极早期。）
- 404/失效 (2): @Algogun_fun, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3869)：ufNext=1244, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
