# RESULT R3741

- 时间：2026-12-31 07:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.805 -> 108.801 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1078 -> 1128 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=3027702)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (7): @Treggs6（个人号讨论Launch to Seed与代币设计，无官号确认的自身项目开盘或参与入口。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer上极早期发射台，官号活跃发布token launchpad与Uniswap v4流动性功能，仍可参与。）, @HumanBehindArt（官号零推文，仅由创始人个人号提及申请暂停，无官号自身预告或参与入口。）, @0xTugg（个人号提及pair.fund与GIWA/LitecoinVM，但无官号确认的开盘或参与入口。）, @DannyHongBlog（个人艺术家号，为 @HumanBehindArt 造势，非项目官号）, @GIWA_by_Upbit（GIWA 官方号但主网未上线，无 mint/空投预告，仅测试网动态）, @gloamfi（隐私金融项目已上线支付/工资，白皮书发布，无 mint/空投预告）
- reject (27): @MatthewSchrager（这是TD证券自动化交易联席主管的个人号，不属于项目方，没有代币、没有参与入口。）, @123_capital（这是做市/OTC机构的行情研究号，面向机构的业务没有公开参与入口，也没有预售或空投。）, @Bullishboyx（这是NFT抽奖/GTD营销个人号，非项目官方，仅转发他人项目。）, @farmingdotfun（这是游戏项目，官号明确称无代币、无空投、仅邀请制，按规则游戏类不收录。）, @airdropfamer_（这是空投研究内容创作者个人号，只评论TAO/Affine等已上线项目。）, @TheBlackZedef（这是NFT收藏与创作个人号，只展示他人NFT并参与meme投稿，非项目官方。）, @Theendin_（这是个人分析号，只写Heddle等项目评述，并参与prophubpro抽奖推广，非项目方。）, @prophubpro（这是预测市场自营交易挑战赛平台，已运营5个月且以推广为主，无代币或打新动作，并非极早期。）, @degenscenes（这是NFT alpha聚合类KOL号（bio为redacted、无官网），内容混杂多个他人项目，非项目官方。）, @zacodil（这是NEAR生态研究员个人号，自家out_layer属基础设施类，按规则不收录。）, @leftclickbuynft（成熟NFT艺术家/创始人个人号，无新项目预告，非极早期打新。）, @luciaprotocol（已发币$LCI并开启Season 1空投，TGE定于2027 Q1，属已上线老项目。）, @newgodev（Web3安全研究员个人号，发布开源工具与审计内容，非项目官号。）, @interlinkAg（大使个人号，推广已上线$ITLG质押与主网节点，非极早期新项目。）, @zksecurityXYZ（加密安全审计公司官号，发布审计与研究成果，非打新项目。）, @noir_wallet（隐私钱包已上线v2.3.2并持续更新，属已上线产品，非极早期打新。）, @syntral_（AI agent 目录工具，非打新/发射台，无代币或 mint 线索）, @ZeroScanNet（LayerZero Zero 链区块浏览器，基础设施类，非打新）, @mfanyu17（个人 KOL 行情分析号，非项目官号）, @KrwqCash（韩元稳定币已上线，老项目，非极早期）, @TapeAfeng（TapeOut 生态 KOL/布道者个人号，非项目官号）, @Fantoumi（Doge 艺术/社区个人号，非打新项目）, @TheAntAcademy（NFT 教育/分析 KOL 号，非项目官号）, @bnb_agent（个人「god deployer」号，仅发 X Layer 合约地址与喊单，无项目官网、官方定位或参与入口，不属项目官号。）, @TheDAOLabs（运营多年的 Social Mining 老平台（WhoTweets 已长期发放稳定币），非极早期新项目。）, @giwaalpha（GIWA 第三方资讯/情报聚合号，非项目官号（官号为 @GIWA_by_Upbit），属媒体解读类不收。）, @EMPEROR158519（个人加密创作者，为 TapeOut 做宣传视频，非项目官号；且 TapeOut/BEM 挖矿已上线。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3742)：ufNext=1128, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
