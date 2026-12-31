# RESULT R3758

- 时间：2026-12-31 15:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.602 -> 108.6 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1928 -> 1978 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=3010607)

## 新收录 (1 张)

- hammerxdotfun｜HammerX｜@HammerXdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/HammerXdotfun｜官号极新且仍可参与：X Layer 上的拍卖式发射台，首条推文即发布产品与机制，官网已上线。

## 观察 / 拒绝

- watch (4): @z0r0zzz（属创始人个人号（项目官号为 @tacitfi），仅预告 Tacit V2 私有 DeFi 套件月内上线，无 mint/代币发售。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上 Uniswap v4 发射台官号，极早期且已上线可参与，符合发射台收录）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 营销基础设施协议官号，Season 1 空投进行中、TGE 定于 2027 Q1，仍可参与）, @syntral_（确为极早期项目官号（tw=17、粉 48，2026-12-24 建号）并已自行宣布上线与路线图，但产品是 AI Agent 目录，无 mint/白名单/waitlist 等任何可参与机制，暂列 watch，不建新卡。）
- reject (29): @darshanraju（属 X 员工个人号，内容为创作者产品与行业评论，无任何项目或打新预告。）, @RAIZ_75（0 条原创推文只转推；主页链接为 gmgn 返佣链接（robinhood 链），属交易 KOL。）, @seenaNFT（属 NFT 像素画师个人号，仅例行宣传他人项目 WL，非项目官号。）, @thenrthfox（属像素画师/合作经理个人号，0 条原创推文，无项目或打新信息。）, @0xnag1（属 KOL/数学博士个人号，内容为行情评论与 Claude Pro 抽奖，无新项目预售或 mint。）, @spark888（属中文交易 KOL 个人号，内容为行情复盘、Gate 推广与 X Layer 炒币心得，无项目官方预告。）, @Franky7（属个人交易/推广号，内容为活动抽奖、体育与 Polymarket 交易，无项目官号预告。）, @MMMusol（属个人 AI/宏观博主号，内容为年终随笔与 AI 使用技巧，无项目或 mint 信息。）, @Treggs6（个人号，讨论 Launch to Seed 与代币经济观点，非项目官号且无自身打新预告）, @Opeshsingh（传统进出口/矿业咨询个人号，与加密打新无关）, @amiasmg（QED 投资人个人号，仅转推与观点，非项目官号）, @QEDInvestors（传统 fintech VC 机构号，非加密打新项目）, @chulunyang1（AI 羊毛/返佣推广个人号，仅转发 Xons 邀请码，非项目官号）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线，非极早期新项目）, @LayerZero_Labs（LayerZero 官方机构号，已发币 ZRO，老项目非极早期）, @blakecduncan（Alchemy 工程师个人号，讨论基础设施与 AI，非项目官号）, @LoopScale（已上线多时的 DeFi 借贷协议（Solana/Base 多金库、代币与二级市场均在运转），非极早期且无任何打新/白名单动作。）, @HalseyHuth（个人号（Moonpay/PayBox 开发者、x402 生态观察者），内容为技术评论与项目点评，非项目官号。）, @PayBox（已成熟上线的产品官号（iOS/Android/桌面/Web 全端，4.5 万粉），时间线为产品宣传与视频，无代币/mint/白名单等可参与动作。）, @newgodev（个人安全研究员/开源开发者号，发的是 Playwright 渲染与 Chrome 调试等个人工具，非项目官号。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），内容为 agent 交互设计观点与幻灯片，无项目发射动作。）, @caleb_banister（LayerZero Labs 联合创始人个人号，原创仅 10 条且多为玩梗/短评，非可参与的新项目官号。）, @arilitan（个人号（前 LayerZero COO、前 The Athletic CPO），仅 2 条原创且为闲聊与转发，非项目官号。）, @zksecurityXYZ（2023 年即成立的密码学安全审计公司官号（ZK/MPC/FHE/PQC 审计与研究），属基础设施服务商且非极早期，无任何代币或可参与机制。）, @0xTugg（个人工程师号（在 @pairdotfund 上做基建，提及 GIWA / LitecoinVM），不是项目官号，且无 mint/白名单/钟点等参与入口。）, @AnubisLayer1（Anubis Chain 主网已运行约9个月，链上交易量、DEX 交易量和生态数据都很大，属于已上线的基础设施项目，并非极早期、仍可参与的机会。）, @omniriskio（OmniRisk 是 AI 加密风险分析工具，推文多为风控观点文案；最后一条发布于6月，且无发币、mint 或空投等参与动作。）, @ZeroScanNet（ZeroScan 是 LayerZero 的 Zero 链社区区块浏览器，属于第三方数据工具，没有 mint、预售、空投等可参与动作。）, @Im_zo_sol（Zo 是个人链上构建者账号，先后发布链上墓地、链上 GitHub、假新闻站等多个小工具，并非单一项目官号，也没有 mint、预售或空投入口。）
- 404/失效 (4): @https, @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3759)：ufNext=1978, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
