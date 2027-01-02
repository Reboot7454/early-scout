# RESULT R3854

- 时间：2027-01-02 15:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 103.511 -> 103.488 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 494 -> 544 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=375, bytes=2991154)

## 新收录 (2 张)

- getcosignxyz｜Cosign｜@getCosignXYZ｜打新｜focus:false｜links.x=https://x.com/getCosignXYZ｜极早期新官号（12-28建、仅4推），代币刚部署并发CA仍可参与，跟单平台定位明确，按新门槛收录。
- psyrobnetwork｜PSYROB Network｜@psyrobnetwork｜挖矿｜focus:false｜links.x=https://x.com/psyrobnetwork｜官号极早期（2026-10 建号、粉 55），CPU 手机挖矿 DAG 网络无预售、仍可参与测试挖矿。

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号在推进内部封闭测试与 PRE-TGE 空投第一季，TGE 定在 2027 Q1，仍可参与。）, @10010_o1（这是 KOL 抽奖号，正在为 Ink 链 @wirelingsonink、@inkrillaz 的免费 mint 发放白名单；它不是项目官号，先列为 watch，追踪对应项目官号）
- reject (30): @igmarinelli（创始人个人号，推文以LiveWar项目动态与pump.fun代币喊单为主，非项目官方号。）, @topfloormoorf（个人Degen号，内容为pump.fun合约地址与meme喊单，非项目官方号。）, @iwazaruh（个人号，仅发BTC日度行情与个人观点，无任何项目发行信息。）, @RebelAnts（2022年老NFT项目，Sherwood Colony已6秒售罄，属已上线且不再可参与的NFT/游戏项目。）, @XEvrenAksel（个人中文KOL号，内容为AI/欧洲生活评论，非加密打新项目官号。）, @KanghailinA（个人号记录用AI做电商卖货（银饰、抖店），与加密打新完全无关。）, @0xOuyk（个人抽象号，内容含“台子收跑付”等灰色业务，非项目官方号。）, @louisregis（Propr创始人个人号，产品已运营并有营收，无新代币/发行可参与。）, @PlayStonkville（P2E浏览器游戏且$VILLE已上线流通，属游戏类排除项目（非打新发射）。）, @Treggs6（这是个人建设者或 KOL 账号，只发观点，没有官号项目预告和可参与打新入口。）, @sonsofsatoshi0（这是 2024 年的 Ordinals 艺术项目，已发行且近期无更新，不属于极早期可参与项目。）, @DogiDrc20（2023 年已在 Dogecoin 完成公平 mint 的 DRC20 老币，不属于新卡候选。）, @amiasmg（这是 QED 投资人的个人账号，只评论金融科技与人工智能，不是项目官号。）, @Ducatstable（主网已上线两周，借贷与奖励都已运行，不属于极早期可参与项目。）, @QEDInvestors（这是金融科技风投机构官号，不发行代币，与打新无关。）, @Bakxys（这是 LayerZero CBO 的个人账号，ZRO 已上线，不属于打新对象。）, @LayerZero_Labs（这是 LayerZero 官号，但 ZRO 已流通，属于成熟项目，不属于打新，且仅 2 条推文。）, @blakecduncan（这是 Alchemy 工程师个人账号，关注基础设施和开发观点，不是项目打新官号。）, @LoopScale（已上线多年、持续运营的 Solana 借贷与收益协议，并非极早期可参与项目（此判断不依赖是否有具体开盘时间））, @HalseyHuth（PayBox 创始人个人号，内容为 AI Agent 观点分享，非项目官号，也没有打新动作）, @PayBox（AI Agent 钱包产品已在 iOS、Android、桌面端和网页端上线，并拥有 57 万用户，属于成熟产品，并非极早期项目）, @kleffew94（Coinbase、Replit 前成员的个人号，讨论 Agent 界面与 x402，没有项目发射或参与入口）, @caleb_banister（LayerZero 联合创始人的个人号，ZRO 早已发行上线，属于已老项目）, @arilitan（LayerZero 前 COO 的个人号，以转推为主，没有自身打新或发射内容）, @omniriskio（AI 加密风险情报内容号，推文为行情与鲸鱼解读语录，没有代币发射、白名单或参与入口）, @mboilyETH（比特币生成艺术家的个人号，DMT-CENT 拍卖已结束，没有可参与的早期发射）, @Arietoshi（Ordinals 艺术家个人号，Ordskul 与 DigiGolds 为长期运行的老项目，没有新的早期发射）, @ryanzarick（LayerZero CTO 个人号，谈的是已上线的 Zero/ATLAS 与后量子升级路线，无新打新或 mint 可参与。）, @SteakhouseFi（成熟 DeFi 金库/资产管理机构，产品已运行多时，无早期发射或 mint。）, @reservoir_xyz（收益金库产品已上线数月，非早期项目，无 mint/presale 可参与。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3855)：ufNext=544, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
