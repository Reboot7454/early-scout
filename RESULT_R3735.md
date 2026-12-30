# RESULT R3735

- 时间：2026-12-31 04:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.903 -> 108.901 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 778 -> 828 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=434, bytes=3046815)

## 新收录 (1 张)

- aboycalledgltch｜A Boy Called Gltch｜@ABoyCalledGltch｜打新｜focus:false｜links.x=https://x.com/ABoyCalledGltch｜极早期项目官号（2026-12 新建、tw=7/fwing=2），有独立官网并发布 Coming soon 预告，符合官号预热收录门槛，仍可参与。

## 观察 / 拒绝

- watch (5): @oryn_io（Base 上代币化资产情报层，2026-10 新建、仍处极早期，但官号只宣传产品上线，暂无可参与的发售/白名单，列观察。）, @BaseChain（1337 Skulls 系 2022 年起的老牌 NFT 项目，但当前 1337 Remix 免费 mint 仍余约 500 名额可参与；非极早期账号，列观察并持续跟踪。）, @HumanBehindArt（官号零推文，仅个人号提及，无官号预告）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期抗量子L1官号，官网与测试网钱包/水龙头已上线，仍可参与测试网。）, @giwaalpha（面向GIWA生态的第三方情报/新闻号，非GIWA项目官号（官号为@GIWA_by_Upbit），按规则不建卡，仅作GIWA测试网生态情报源观察。）
- reject (28): @GENIC0N（个人感悟/引用类账号，无项目主体，也无任何打新或可参与线索，并非项目官号。）, @NatCompute（AI Agent 开发工具与安全评估基础设施公司（Allen 运行时/SentryTower），无代币发行或打新参与入口。）, @gpixelsfam（个人 NFT 爱好者/Mod 账号，以转发与 LFG 刷屏为主，无自有项目发行。）, @albertbogoraz（个人 NFT 玩家号，内容为抽奖转发与交易吐槽，非项目官方账号。）, @123_capital（迪拜做市/量化机构的研究号，发布订单簿深度周报，无打新或可参与发行。）, @Bullishboyx（NFT KOL/抽奖营销号（Bio 即 Marketing & community），为他人项目分发名额，无自有项目发行。）, @ehsan_3（个人账号（@ZIGFinance 生态增长成员），内容为 T-99 倒计时与个人观点，$ZIG 已发币，非项目官号。）, @Treggs6（个人号，非项目官方推特，且无新项目打新线索）, @alloco_fi（ETFT产品已正式上线BNB Chain，属已上线项目非极早期）, @caissonone（X Layer发射台已运营、已提交CoinGecko上币，属已上线基础设施）, @XScope_Space（X Layer 3D浏览器工具，已发$SCOPE代币，属已上线工具非打新）, @luciaprotocol（已启动空投Season 1并公布TGE Q1 2027，属已上线项目）, @ocelot_fi（杠杆代币平台已上线多市场，属已运营产品非极早期）, @newgodev（个人安全研究员账号，非项目官方推特）, @deloraprotocol（跨链桥接API已上线多链并集成多个应用，属已运营基础设施）, @zksecurityXYZ（安全审计公司账号，属基础设施服务非打新项目）, @0xTugg（个人号，内容为日常与对pair.fund的零散提及，非项目官号。）, @noir_wallet（隐私钱包已上线运营并有多版本更新，属已发币/成熟产品，非极早期打新。）, @axxel_ai（AI交易终端已上线运营并持续推功能，属成熟产品非极早期打新。）, @syntral_（AI agent目录已上线，属工具类产品，非打新/发射台。）, @ZeroScanNet（LayerZero Zero链社区浏览器，属基础设施工具，非打新项目。）, @DannyHongBlog（个人博客号，介绍个人与NFT创作，非项目官号。）, @GIWA_by_Upbit（GIWA为Upbit旗下测试网项目，官号明确主网未上线，属基础设施非打新。）, @WrappedBTC（WBTC为成熟封装比特币项目，非极早期打新。）, @USDDecentralize（USDD稳定币已上线运营，属成熟项目非极早期打新。）, @mfanyu17（中文行情分析KOL个人号，非任何项目官号，无打新/预售价事件，按规则个人号不收。）, @AliHamza3389（Robinhood Chain DD打分KOL号，非项目官号，推文为第三方评分+买币链接，按规则媒体/KOL号不收。）, @Fantoumi（艺术家人设个人号，$SHIBU已在Solana上线且为老项目，仅顺带提到在DogeOS建Shibu World dapp，无新发行或可参与白名单，按老项目/个人号不收。）
- 404/失效 (3): @https, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3736)：ufNext=828, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
