# RESULT R3737

- 时间：2026-12-31 05:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.871 -> 108.866 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 878 -> 928 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=428, bytes=3039100)

## 新收录 (1 张)

- basechain｜1337 Skulls / basechain｜@BaseChain｜打新｜focus:false｜links.x=https://x.com/BaseChain｜1337 项目官号，正在自家官号宣布新的免费 1337 Remix 铸造，仍可参与且库存未空。

## 观察 / 拒绝

- watch (4): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer上的极早期发射台官号，Uniswap v4集成、流动性永久锁定，仍处早期可参与。）, @HumanBehindArt（官号零推文、无任何预告，仅官网存在，暂无法确认可参与动作。）, @Fantoumi（个人艺术家账号（$SHIBU 已上线），仅在 DogeOS 上构建 Shibu World dapp，无新 mint 或预售可参与，故不建卡。）, @gloamfi（12-29 刚发布 Whitepaper 1.0 并转向隐私金融，支付与工资单已上线，但暂无代币、mint 或空投参与入口，故先列入观察。）
- reject (29): @soreyarun（X Layer 上已上线的 GPU 租赁/AI 工具产品，官方未提代币或 mint，属产品型基础设施而非打新。）, @BitImmortal（YouTube 加密 KOL 个人号，发行情/预测与个人 app，非项目官号无打新。）, @olamhi006（交易员个人号，随机聊 BlindKnock 与 Web3 感想，无项目官号或预告。）, @gpixelsfam（NFT 爱好者/社区 mod 个人号，靠转推与 LFG 刷屏，非项目官号。）, @albertbogoraz（个人号做 NFT 抽奖与吐槽，替他人项目喊单，非官号且无自己项目。）, @123_capital（迪拜做市/量化机构号，只发订单簿深度研究报告，无代币或发射台。）, @Bullishboyx（NFT 抽奖/alpha 清单个人号，替他人项目发白名单，非项目官号。）, @ehsan_3（ZIGFinance 团队成员个人号，$ZIG 已发币，zcMS 只是项目更新而非官号预告。）, @vikdevs（West Kite 创始人个人号，产品是物理世界数据 API（基础设施），无代币或 mint。）, @CHIBESTJP（内容创作者/推广号，非项目官号，且主推手机挖矿与空投推广，非极早期可参与打新。）, @Treggs6（个人号，讨论Launch to Seed与代币经济观点，非项目官号。）, @luciaprotocol（已发币$LCI并开启Season 1空投与TGE计划，属已上线项目，非极早期。）, @newgodev（个人安全研究员号，开源工具与个人动态，非项目官号。）, @zksecurityXYZ（安全审计公司官号，属基础设施服务，非打新项目。）, @0xTugg（个人工程师号，主要讨论pair.fund与个人动态，非项目官号。）, @noir_wallet（隐私钱包已上线v2.3.2并有用户与黑客松，属已上线产品，非极早期。）, @syntral_（AI agent目录已上线，属工具/基础设施，非打新项目。）, @ZeroScanNet（LayerZero Zero 链区块浏览器/数据工具，属基础设施，非打新项目）, @DannyHongBlog（个人博客号，仅介绍自己与 NFT 创作经历，非项目官号）, @GIWA_by_Upbit（Upbit 旗下 GIWA 官方号，主网未上线且为基础设施，非打新标的）, @lingboweibu319（中文 KOL 行情评论号，非项目官号）, @mfanyu17（中文 KOL 行情分析号，非项目官号）, @WrappedBTC（WBTC 老项目官方号，已上线多年，非极早期）, @USDDecentralize（USDD 稳定币老项目官方号，已上线，非极早期）, @perpsly_app（Elysium 生态 perp 杠杆代币发射台，按规则 perpme/branchpoint/outrive 类硬排除）, @giwaalpha（GIWA 生态资讯/情报聚合号，非项目官号，属媒体类）, @BitGoldKnight（Tape 生态中文 KOL/推广号，非项目官号）, @TheRaptureHQ（宗教末世预言内容号，与加密打新无关，仅撞名关键词 Rapture。）, @basedsnipez（Base 生态个人 KOL 喊单号，非项目官方，无 mint、预售或参与事件。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3738)：ufNext=928, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
