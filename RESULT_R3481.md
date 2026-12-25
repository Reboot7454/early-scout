# RESULT R3481

- 时间：2026-12-25 19:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 114.621 -> 114.621 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 546 -> 596 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=24 nonNft=23 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2970245)

## 新收录 (2 张)

- blockbondeth｜BlockBond｜@BlockBondETH｜打新｜focus:false｜links.x=https://x.com/BlockBondETH｜官号明确 Free mint January 1 且 whitelist is open，极早期可参与，符合收录门槛。
- leadauranft｜Leadaura｜@LeadauraNFT｜打新｜focus:false｜links.x=https://x.com/LeadauraNFT｜官号已官宣 Whitelist/Waitlist 开放、部分免费 mint 仍可参与，mint 时间 TBA 不影响收录。

## 观察 / 拒绝

- watch (1): @mksvibe（开发者个人号，揭示 @svag_bot 已将发射基础设施扩展到 Clanker，并称 public launch soon；但这不是项目官号，先列入观察。）
- reject (26): @YumiC001（个人生活向账号，无项目定位与任何打新/预售预告，非项目官号。）, @david_decato（个人开发者 3D 贺卡工具，非加密打新项目，无代币/mint。）, @asbryx（个人 KOL 号，仅评论他人项目，无自有项目或 mint 预告。）, @ordinalOS（已上线项目（BAWK mint live），非极早期，且为成熟 NFT 平台。）, @Inkwell_trade（交易终端已上线（Trade Now），属基础设施/工具，非极早期打新。）, @0xiodotxyz（Octra 钱包已上线多版本，属基础设施工具，非极早期打新。）, @SolguruNFT（NFT 分析师/CM 个人号，无自有项目或 mint 预告。）, @PlayMintXYZ（游戏平台已上线（24h since launch），属游戏/基础设施，非极早期打新。）, @jellyjellyreal（成熟社交/娱乐金融产品，已上线 App 与代币，非极早期。）, @DeribitExchange（零推文零官网的空壳号，疑似交易所名抢注或仿冒，非项目官号。）, @GetStake（合规 RWA 房地产代币化公司，首个代币化产品已正式上线，属老项目非极早期。）, @AnubisLayer1（L1 已主网运行（4 月上线，2.8 亿笔交易），属成熟老项目，非极早期。）, @clanker_world（Base 上已大规模运营的发币平台（自述已发射 150 万+ 代币），属老项目。）, @Hannah_juzi（中文个人 KOL 行情/新闻解读号，非项目官方账号。）, @world_of_stark（Starknet 上的链上卡牌游戏，属游戏类，按规则不收。）, @J72MeDia（足球集锦剪辑媒体号，与加密和打新无关。）, @Rocket_Swap_（已有完整 V2/V3 兑换、流动性等功能的成熟 DEX，非极早期。）, @justbrunoc（个人加密/AI 评论号，非项目官方账号。）, @Avimanyutwt（个人增长类账号，只转发 AI 工具和免费额度信息，没有自己的项目或打新活动可参与。）, @ai2humannetwork（自述为「AGI 验证层」的研究型项目，代币已在 Base 上线四个多月，不是极早期项目。）, @EMPEROR158519（个人分析师账号，转推 TapeOut 活动和红包互动，不是项目官号。）, @Jiajia_OKX（OKX 社区大使的个人品牌号，发布科普和直播内容，没有自己的新项目。）, @HODLonAnubis（$HODL 是 Anubis Chain 上的 meme 币，已经在 oftfun 正常交易并做积分活动，早就过了极早期。）, @xing8047（个人 KOL 账号，推广 TapeOut 观点和第三方游戏充值拉群广，不是项目官号。）, @stanisloou（Clanker 生态社区成员的个人分析号，不是任何新项目的官号。）, @iqramband（Venmo 联合创始人的个人号，推广已发行的 #helpsomebody 代币，早已开售流通。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3482)：ufNext=596, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
