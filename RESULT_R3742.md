# RESULT R3742

- 时间：2026-12-31 07:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.789 -> 108.786 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1128 -> 1178 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=419, bytes=3026823)

## 新收录 (1 张)

- humanbehindart｜Human Behind Art｜@HumanBehindArt｜打新｜focus:false｜links.x=https://x.com/HumanBehindArt｜极早期艺术 NFT 项目官方号，官方公告「申请表已开一轮 3000+ 申请」，本周更新，仍可参与。

## 观察 / 拒绝

- watch (2): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的早期发币发射台官方号，仍可发币与交易。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官网 Pre-TGE 空投 Season 1 进行至 1 月中，封闭测试开放，TGE 在 2027 Q1，仍可参与。）
- reject (31): @0xKNL__（个人KOL号，无项目官号属性，无任何打新预告）, @skunkworks_ai（开源AI研究平台，非加密打新项目，无代币/发射线索）, @123_capital（做市商/量化机构，发市场深度分析，非打新项目）, @Bullishboyx（个人NFT营销/抽奖号，非项目官号）, @farmingdotfun（游戏MMO项目，规则明确游戏不收，且自述无代币无空投）, @airdropfamer_（空投内容创作者/KOL号，非项目官号）, @TheBlackZedef（个人NFT收藏/晒图号，非项目官号）, @Theendin_（个人KOL/推广号，内容为他人项目评测与抽奖推广）, @prophubpro（预测市场prop firm，属台子/服务类，非极早期打新发射项目）, @degenscenes（NFT资讯/聚合KOL号，非项目官号，仅转述他人mint）, @interlinkAg（这是项目中文大使个人号，不是官方号；且 $ITLG 已上线并进入质押与节点分配阶段，已过极早期。）, @Treggs6（个人 KOL 账号，非项目官方号，也没有自身发行信息。）, @0xmehmeth（该账号为个人号，几乎全为转推，仅晒 @flipmoney 候补排名，并不是项目官方账号。）, @amiasmg（QED Investors 风投合伙人个人号，内容为已投公司评论，非项目官方号。）, @QEDInvestors（老牌风投机构官方号（2016 年），只做行业与已投公司评论，没有代币或参与入口。）, @Bakxys（LayerZero Labs CBO 个人号，LayerZero 已上线并已发 ZRO，属于老项目。）, @LayerZero_Labs（这是 LayerZero Labs 官方号，但 ZRO 已上线流通；最近推文涉及加仓 1000 万美元 ZRO，属于老项目。）, @blakecduncan（Alchemy 工程师个人号，仅分享以太坊/AI 技术观点，非项目官号，无打新或铸造信息。）, @LoopScale（已上线运营的链上订单簿信贷协议，成熟 DeFi 项目，非极早期。）, @HalseyHuth（MoonPay/PayBox 成员个人号，分享技术观点与考察，非项目官方账号。）, @PayBox（AI Agent 钱包产品已全面上线 iOS/Android/桌面端，成熟非极早期，无 mint/预售。）, @newgodev（Web3 安全研究员个人号，分享开源工具与审计，非项目官号。）, @kleffew94（x402 共作者个人号，仅技术观点分享，非打新项目官方。）, @caleb_banister（LayerZero 联合创始人个人号，LayerZero 已成熟，非极早期新项目。）, @arilitan（前 LayerZero COO 个人号，非项目官方，无打新信息。）, @zksecurityXYZ（加密安全审计公司，成熟商业服务，非极早期可参与的发射/资产项目。）, @0xTugg（工程师个人号，分享 @pairdotfund 开发日常，非该项目官方账号，无 mint/预售。）, @syntral_（AI Agent 目录产品已正式上线，无代币、铸造、预售或白名单等打新入口，属工具类基础设施不收。）, @omniriskio（AI 加密风险资讯内容号，无代币发行或打新参与入口，且最新推文停在 6 月，非活跃早期项目。）, @ZeroScanNet（Zero 链第三方社区浏览器，虽极新且日更活跃，但无代币、铸造或白名单等参与入口，属基础设施不收。）, @DannyHongBlog（HumanBehindArt 创始人的个人推号而非项目官方推，个人号不收（项目官号为 @HumanBehindArt）。）
- 404/失效 (3): @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3743)：ufNext=1178, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
