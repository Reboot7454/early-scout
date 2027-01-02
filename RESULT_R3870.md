# RESULT R3870

- 时间：2027-01-03 01:23 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 132（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 90.029 -> 89.197 | spendUsdEst≈0.1280
- smartFollow: {"calls": 17, "newHits": 8, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1294 -> 1344 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": true, "XLayer": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=400, bytes=3031843)

## 新收录 (5 张)

- efezzz0｜Zaykuna｜@Efezzz0｜打新｜focus:false｜links.x=https://x.com/Efezzz0｜创始人官号持续发布 Zaykuna NFT 视频预热、Discord 已开放、Alpha NFT 社区已开，极早期且仍可参与，官方号 @ZaykunaLabs 刚建立，按新规矩收录。
- pressinknft｜pressink｜@pressinknft｜台子/Meme｜focus:false｜links.x=https://x.com/pressinknft｜Ink 上链按压 mint 项目官号，Season 2 正在 mint（5,000 供应、70% 进 ETH 池），极早期且仍可直接参与，按新规矩收录。
- wenoncore｜The Return of Wen ($WEN on Core)｜@WenOnCore｜台子/Meme｜focus:false｜links.x=https://x.com/WenOnCore｜官号仍处于极早期，官网和空投任务已经开放；官号宣布 Fairlaunch coming soon，目前仍可参与。
- traderivolt｜Rivolt｜@TradeRivolt｜台子/Meme｜focus:false｜links.x=https://x.com/TradeRivolt｜Avalanche 上的极早期代币发射台与杠杆交易平台，积分空投仍在持续发放，仍可参与。
- okxordv｜ORDV｜@okxordv｜台子/Meme｜focus:false｜links.x=https://x.com/okxordv｜官号极早期（followers=41、tw=6），自称在 X Layer 上建设后量子 Mint 发射台并发布预告视频，尚未正式开盘，仍可早期参与。

## 观察 / 拒绝

- watch (3): @schromeme（2026-12-23 新建、0 条推文且无官网，仅有简介暗示，官号未发布任何预告或参与入口，暂列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 极早期：封闭 beta 和 Season 1 空投仍在进行，TGE 定在 2027 Q1，目前可参与。）, @eidoschain（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号仍处于极早期，Genesis 预售、空投推荐与验证者报名均在开放，主网 Genesis 定于 2027-02-01。）
- reject (26): @GrokGamesSOL（$MEME2027 已在 Solana 发币上线并做 DEX Screener 付费推广，属已上线代币，非可参与的极早期打新。）, @dezgoldie（个人 KOL 号，内容是观点随笔与生活感悟，无任何项目、mint 或参与入口。）, @phillip_isola（MIT 教授个人学术号，讨论 AI／ALife 研究，与加密打新无关。）, @SuperWalk_（2022 年上线的 Move-And-Earn 老项目，GRND 代币早已流通，非新收录对象。）, @DennisBonez（Web3 社区经理／KOL 个人号，内容为他人项目转评、白单抽奖与求职，不是项目官号。）, @AkdoganCoin（个人 KOL 号，内容混杂多项目转评与个人 free mint（已售罄），非单一极早期项目的官方号。）, @officialkizi1al（NFT 内容创作者／合作经理个人号，主做第三方项目白名单抽奖，非项目官号。）, @LayerZero_Labs（LayerZero 已上线并发币(ZRO)，官号仅有2条回购公告，不属于极早期打新机会。）, @PlayPixelMiners（属于 Web3 挖矿类游戏且含付费随机道具，按规则游戏项目不收。）, @patientzero_sol（代币已在 Solana 发币上线，传播钱包超过 3200 个，属于已发币项目。）, @caleb_banister（LayerZero 联创个人号，内容为日常闲聊，不是项目官号。）, @Spawneth（AI 观战模拟游戏，不属于打新或挖矿项目；按规则游戏不收。）, @arilitan（LayerZero 前高管个人号，内容是日常闲聊，不是项目官号。）, @xboundai（开源 AI Agent 工具（GitHub 为主）官网只有链接检查和每日简报，没有代币、mint 或预售，不属于打新对象。）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech 与 AI 观点，个人账号无项目发行。）, @CoinbellAI（BTC 行情与清算数据分析营销号，内容为每日技术面和资金费率播报，没有代币或发行动作。）, @QEDInvestors（传统 VC 机构官号，内容为 fintech 投研与活动预告，没有发行或 mint。）, @pac_computer（AI 个人 agent 云电脑产品，无代币、预发行或 mint 计划，属于基础设施产品，不在打新范围。）, @Bakxys（LayerZero Labs CBO 个人号，内容为公司业务与 ATLAS 宣传，个人账号，不建卡。）, @blakecduncan（Alchemy 工程师个人号，讨论 AI 账户抽象与以太坊升级，个人账号无项目发行。）, @LoopScale（已上线且成熟运行的 Solana 订单簿借贷协议，有 3.6 万关注，属于老项目且不在极早期。）, @HalseyHuth（MoonPay/PayBox 团队成员个人号，讨论 AI Agent 支付与个人动态，个人账号无独立发行。）, @PayBox（已上线成熟产品（AI 钱包，57 万用户），非极早期打新项目。）, @omniriskio（AI 加密风险情报分析工具，属基础设施/数据服务，非打新项目。）, @ryanzarick（LayerZero Labs 联合创始人个人号，非项目官号。）, @OrdDropz（Ordinals 发射台/市场，已运营且近期仅转推，无早期可参与线索。）
- 404/失效 (4): @help, @Algogun_fun, @OKXWallet, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3871)：ufNext=1344, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
