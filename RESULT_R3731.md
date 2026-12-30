# RESULT R3731

- 时间：2026-12-31 01:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.957 -> 108.954 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 578 -> 628 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=440, bytes=3054806)

## 新收录 (1 张)

- launchonzonk｜ZONK｜@launchonzonk｜台子/Meme｜focus:false｜links.x=https://x.com/launchonzonk｜Solana上ZEC计价发射台，官号极早期且已上线可参与

## 观察 / 拒绝

- watch (7): @Chain0xs（是创始人个人号，官号 @LitedotFamily 未自己发布预告；LTC launchpad 仍处测试阶段（zkLTC 免费测试），先列入 watch。）, @InkBoundsNft（新建 NFT 项目官号（1,000 枚「Inkbound」），但 0 推文、无任何 mint 或预售预告，待官号发声后按新规收录。）, @BoomtownBarons（极早期（10 关注、5 条全为转推）的「Wirehouse production」项目号，官号自己没有发布任何原创预告，先列 watch。）, @Treggs6（个人KOL号，推广Launch to Seed但非项目官号）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer上Uniswap v4发射台，官号极早期仍在建设可参与）, @HumanBehindArt（NFT艺术项目官号0推文，无任何预告内容）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期抗量子 L1，官号宣布测试网/水龙头/钱包上线，仍可参与）
- reject (26): @zacodil（个人研究号（前 NEAR 核心成员），发的是 Bittensor 攻击复盘，非项目官号的打新预告。）, @apoorveth（这是以太坊钱包与 EIP 工具开发者的个人号，属于基础设施，没有代币或 NFT 的打新预告。）, @gokiaeth（这是 NFT 收藏者（degen）的个人号，反复转引 @inkysoulsArt，没有自己官号的预告或发行信息。）, @atomictessellat（这是一家关键矿产、材料科技实体公司的官号，属于非加密、非打新项目。）, @johnhenderson（这是 Airtree 风投合伙人的个人号，讨论 AI 产品和会议，不是打新项目账号。）, @Mzhr_XBT（这是交易行情 KOL 的内容号，发布价格分析与 BTC、黄金行情，没有项目官号的发行预告。）, @saxenasaheb（这是 Base 生态投资与建设者的个人 KOL 账号，发的是观点长文，不是项目官号预告。）, @leftclickbuynft（成熟NFT艺术家/项目方，非极早期打新，无新发行预告）, @alloco_fi（ETFT平台已正式上线，非极早期打新）, @luciaprotocol（已发币LCI并有TGE计划与空投，非极早期）, @ocelot_fi（杠杆代币平台已上线多市场，非极早期打新）, @newgodev（个人安全研究员号，非项目官号）, @deloraprotocol（跨链桥接基础设施已上线多集成，非极早期打新）, @zksecurityXYZ（安全审计/研究服务商，非打新项目，无发行或参与入口）, @0xTugg（个人号，内容为日常与 pear 梗，非项目官号）, @axxel_ai（已上线交易产品，非极早期打新，且属交易台/基础设施）, @syntral_（AI agent 目录工具，已上线，非加密打新项目）, @ZeroScanNet（LayerZero Zero 链区块浏览器，基础设施非打新）, @noir_wallet（隐私钱包已上线多版本，非极早期打新，属基础设施）, @DannyHongBlog（个人艺术家账号，非项目官号，无打新信息）, @GIWA_by_Upbit（Upbit 旗下 GIWA 官方号，主网未上线但属已知大机构基础设施，非极早期新项目）, @rei_labs（AI 研究实验室，发布模型论文，非加密打新项目）, @mfanyu17（中文行情与个人生活吐槽号，非项目方官号，无任何自有项目或发射/参与入口，不构成极早期标的。）, @giwaalpha（GIWA 生态第三方资讯/情报聚合号（官方为 @GIWA_by_Upbit），自身不发币、不做发射台，属媒体号不收。）, @EMPEROR158519（个人分析师/社区成员号，内容为转推与宣传 @TapeOutWorld 视频及 TapeTape，非 TapeOut 官方账号，个人号不收。）, @Fantoumi（2020 年起的 Shibu Doge Puppets 艺术家 IP 号，$SHIBU 已发币上线，属老项目/个人创作者，非极早期可参与标的。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3732)：ufNext=628, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
