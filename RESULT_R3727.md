# RESULT R3727

- 时间：2026-12-30 23:47 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.017 -> 109.017 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 378 -> 428 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3065746)

## 新收录 (3 张)

- xonsfamily｜Xons｜@xonsfamily｜台子/Meme｜focus:false｜links.x=https://x.com/xonsfamily｜X Layer 上无许可发射台官号，早期访问码已开放且仍可参与，属极早期发射台。
- otomate-bot｜OTO｜@otomate_bot｜台子/Meme｜focus:false｜links.x=https://x.com/otomate_bot｜Ink 上极早期一键发币+NFT 机器人官号，仍可参与，属发射台类。
- synthaxink｜Synthax｜@Synthaxink｜打新｜focus:false｜links.x=https://x.com/Synthaxink｜Ink 上极早期项目官号，发布预告视频/图片并称 legacy begins，仍可参与。

## 观察 / 拒绝

- watch (4): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期X Layer发射台(建号11-30,仅389粉/18推)，Uniswap v4锁定流动性发射台仍可参与，按极早期发射台收录入台子/Meme。）, @HumanBehindArt（NFT艺术项目官方号0推文，创始人@DannyHongBlog在建但官号无任何mint/预告，列watch待官号放料。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期(12-26建号、9粉)抗量子L1官号，公共测试网+浏览器钱包+自动水龙头已上线，仍可参与跑节点领水）, @syntral_（AI Agent目录站已上线、12-24建号很早期，但无代币/预售/mint入口，先列观察）
- reject (27): @saxenasaheb（个人KOL/投资人账号，仅评论Base生态，无项目官号或可参与打新动作。）, @sir（个人账号，内容为政治/生活杂谈，无任何项目或打新线索。）, @sir_replicator（文学化叙事账号，无项目定位、官网或可参与动作，非打新官号。）, @Book_of_Ink（$BOOK 已发币上线并有CA与GeckoTerminal页面，属已上线老项目。）, @asanso（以太坊研究员个人号，内容为密码学研究，非项目官号。）, @HODLonAnubis（$HODL 已发币上线，属老项目 meme，非极早期。）, @bando100x（个人交易者/KOL 账号，内容为交易吐槽与持仓，非项目官号。）, @like（个人账号(GlowHQ员工)，推文停留在2016年Uber/创业旧内容，无加密项目或打新信息，拒。）, @Treggs6（个人账号(@Seedplex_io创始人)谈Launch to Seed与代币设计，非项目官号且无具体早期mint/预售可参与，拒。）, @alloco_fi（链上ETF平台已正式上线(12-30 live on BNB Chain)，属基础设施/已上线产品，非早期预售或打新，拒。）, @OnChainGm（水龙头/任务聚合平台(2025-01建号,2.8万粉)，已成熟运营且属基础设施，非早期打新，拒。）, @rCOMSDEP（加纳现实社区矿业合作组织(非加密挖矿)，与代币/打新无关，拒。）, @luciaprotocol（营销基础设施项目(2022建号,AWS/Mantle背书)，属基础设施且非极早期，虽Pre-TGE空投但不在打新范畴，拒。）, @ocelot_fi（无清算杠杆代币交易产品已上线多市场，属已上线交易产品/杠杆类(硬排除)，非早期打新，拒。）, @newgodev（Web3安全研究员个人号，开源工具/审计内容，无项目或代币打新，拒。）, @GodwinMoore22（个人号，内容为参与各类免费mint/premint的邀请与打卡，非项目官号）, @deloraprotocol（跨链资金API已上线多链并持续集成，属成熟基础设施，无新品发行或预售）, @zksecurityXYZ（密码学安全审计公司，发布基准测试研究，与打新/mint无关）, @0xTugg（个人开发者账号，以日常玩笑动态为主，非项目官号，pair.fund未见首发预告）, @OpportunityDeFi（链上期权协议已上线运营(Arbitrum USDG金库)，现招募大使，非极早期首发）, @axxel_ai（AI量化交易终端已上线并大量发10%返佣邀请链接，属成熟产品推广）, @ZeroScanNet（LayerZero Zero链社区浏览器，已长期运营并每日数据更新，非极早期首发且非官方）, @noir_wallet（隐私多链钱包已上线运营(YZi Labs背书)并办黑客松，非极早期、无首发）, @DannyHongBlog（该账号是创始人个人博客号，并非项目官方账号；项目官方账号 @HumanBehindArt 目前 0 条推文，也没有任何 mint 或预售预告，因此不建卡。）, @ImmutableSong（该账号是 Tapeout 生态的中文内容号或 KOL，并非项目官方账号，自己也没有 mint、预售或白名单公告。）, @mfanyu17（该账号是中文行情分析 KOL，有 7.6k 粉丝；它只是提到已上线的 ZEC、NIGHT、Noir 等，并非项目官方账号，不收录。）, @0xbiswasweb3（该账号是链上研究员或 alpha caller 的个人号，只是猜测 GIWA chain 与 Ink NFT 热度，并非项目官方账号，不收录。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3728)：ufNext=428, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
