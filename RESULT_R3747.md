# RESULT R3747

- 时间：2026-12-31 10:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.703 -> 108.703 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1378 -> 1428 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=3019062)

## 新收录 (2 张)

- enfoldgg｜Enfold｜@enfoldgg｜打新｜focus:false｜links.x=https://x.com/enfoldgg｜极早期官号（2026-12-24 建号、fwing=0、独立官网 enfold.gg）连发 coming soon / save a spot early 预告开放早鸟等待名单，符合“官号自发预告 + 极早期仍可参与”收录门槛。
- virenlp｜Viren｜@VirenLP｜台子/Meme｜focus:false｜links.x=https://x.com/VirenLP｜官号极早期（12-26创建、105粉、21条推文），$VIREN 于12-31 09:10 CST 刚上线且发射台仍在最早期，官号自述可立即参与发射与持有。

## 观察 / 拒绝

- watch (2): @degenscenes（早期低供给 NFT alpha 情报/聚合号，非项目官号，但其“coming soon on ethereum”与 ALAN mint TBA 线索值得持续跟踪。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer上极早期发射台官号，已上线代币创建与交易终端，仍处早期可参与，符合发射台收录。）
- reject (30): @Bullishboyx（NFT 圈营销/抽奖个人号，非任何项目官方推特，无自有发行或预售。）, @farmingdotfun（farming.fun 是已在运营的 MMO 游戏，官号称无代币无空投，属游戏类不收。）, @airdropfamer_（空投/研究类内容创作者个人号，非项目官号，无自有打新机会。）, @TheBlackZedef（NFT 收藏者个人号，主要转发 meme 创作与二手收藏，非项目官号。）, @Theendin_（个人 KOL 号，内容以推广 @prophubpro 抽奖与代币机制科普为主，非项目官号。）, @prophubpro（预测市场 prop firm，向用户收报名费提供挑战账户，已上线的付费交易服务，非打新/发射台。）, @zacodil（NEAR 生态研究者个人号，发安全事件分析，非项目官号也无发行动作。）, @arminbuilds（OpenAI Grove 成员个人号，谈 AI/创业投资，与加密打新无关。）, @Treggs6（个人KOL号，内容为投资观点与项目点评，非项目官号，无自身打新/发射活动。）, @hashdex（老牌加密ETF资管公司，非极早期打新项目。）, @luciaprotocol（已发币$LCI并开启Season 1空投与TGE计划，属已上线老项目，非极早期。）, @newgodev（个人安全研究员账号，开源工具与日常内容，非项目官号。）, @zksecurityXYZ（加密审计公司官号，属基础设施服务商，非打新项目。）, @Fcfsproject（已发币$FCFS并上线V3发射台，属已上线项目，非极早期。）, @0xTugg（个人工程师账号，内容为日常与pair.fund开发，非项目官号。）, @sharif_naf93022（个人KOL号，内容为TapeOut社区日常问候，非项目官号。）, @noir_wallet（隐私钱包已上线v2.3.2并持续更新，属已上线产品，非极早期打新项目。）, @wangjunjieGG（个人投研KOL号，转发/晒自己的NFT mint与测试网活动，无自有项目官方号属性，按个人号不收。）, @AtlasPool_io（已上线运营的BTC solo矿池基础设施，非极早期打新/发射台。）, @syntral_（AI agent目录产品已上线，无代币/mint、非加密打新，属应用而非发射项目。）, @AnubisLayer1（EVM L1主网已于2026年4月上线并运行，属老项目/基础设施，非极早期打新。）, @ZeroScanNet（第三方社区区块链浏览器，工具类非官方LayerZero项目，也无打新/mint。）, @gold_sharpie（大学橄榄球游戏模组个人号，与加密/打新完全无关。）, @mfanyu17（个人中文行情观点号，仅评论BTC/ZEC/SUI等，无自有项目与打新动作。）, @Qomswapdex（QOM Chain原生DEX已上主网运营，有TVL、farms与已毕业launchpad代币，非极早期新项目。）, @BruceBlue（个人KOL/AI研究者号，内容为随笔与TapeOut社区文化，非项目官方打新号。）, @Fantoumi（艺术家个人号，已有$SHIBU代币与创作者费用，账号老、非极早期打新项目官号。）, @EMPEROR158519（个人社区KOL号，非 TapeOut 官方账号，只发社区宣传文案与自制视频，无自身项目或可参与发射。）, @0x0Oda（个人投研/观点号（76粉、自述聚合CT观点），讨论 Starknet、Sky 等成熟项目，非任何项目官方账号。）, @clarkscott265（个人号（44粉，仅2条原创推文、其余全为转推，内容为橄榄球新闻与单字），无项目或官方推特属性。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3748)：ufNext=1428, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
