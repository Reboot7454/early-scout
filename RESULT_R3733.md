# RESULT R3733

- 时间：2026-12-31 02:50 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.939 -> 108.935 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 678 -> 728 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=436, bytes=3049382)

## 新收录 (3 张)

- keeplinnetwork｜Keeplin Network｜@KeeplinNetwork｜挖矿｜focus:false｜links.x=https://x.com/KeeplinNetwork｜极早期项目官号（仅5推），Base 节点 NFT/车队 OBD 质押机制仍可参与。
- gengaonink｜GENGA｜@gengaonink｜打新｜focus:false｜links.x=https://x.com/gengaonink｜极早期官号仅2推，明确发布 Ink 上 Free mint 预告并开放 GTD 钱包登记。
- xlayersi｜X Layer Super Intelligence (xLayerSI)｜@xLayerSI｜台子/Meme｜focus:false｜links.x=https://x.com/xLayerSI｜这是极早期 X Layer 发币台官号：12-28 建号，39 关注、11 条推文；一笔交易发币、LP 永久锁定、创作者留 95% 手续费，仍可参与。

## 观察 / 拒绝

- watch (2): @Qubit_protocol（抗量子 L1 处于测试网阶段，官号仅发测试网钱包与 SDK 更新，未见明确 mint/空投/白名单等可参与预告。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Dunamu/Upbit 官方 GIWA 链官号，明确主网尚未上线、测试网仍在运行，属极早期且仍可参与。）
- reject (29): @yalamega（个人 KOL/社区经理账号，推文为社区合作与抽奖，非项目官方推特。）, @dadson_smart0（个人开发者/内容写作者，推文为日常与科普，无项目官方预告。）, @bol3x_art（个人像素艺术创作者/接单号，非项目官方推特。）, @Shinemoore1（个人 Web3 社区经理账号，推文为个人参与与评论，非项目官号。）, @saxenasaheb（个人 Base 生态 KOL 账号，推文为观点与社区内容，非项目官方推特。）, @ehsan_3（个人 ZigFinance 生态增长账号，推文为个人观点与项目宣传，非独立项目官号。）, @vikdevs（West Kite 创始人个人号，项目官方推特应为 @westkitedotcom，个人号不收。）, @ncsgy（以太坊基金会个人研究员/密码学账号，非项目官方推特。）, @Treggs6（个人号，内容为投资观点与项目推广，非项目官号。）, @alloco_fi（ETFT 产品已正式上线 BNB Chain，属已上线项目，非极早期。）, @caissonone（X Layer 发射台已上线运营并提交 CoinGecko 上币，属已上线项目。）, @HumanBehindArt（官号零推文，无任何预告或可参与信息。）, @luciaprotocol（已发币 LCI 并开启 Season 1 空投，TGE 定于 Q1 2027，属已上线项目。）, @ocelot_fi（杠杆代币产品已上线多市场，属已上线项目，非极早期。）, @newgodev（个人安全研究员账号，内容为开源工具与个人动态，非项目官号。）, @deloraprotocol（跨链桥接 API 已上线多链并有多项集成，属已上线基础设施项目。）, @zksecurityXYZ（密码学安全审计公司账号，属基础设施服务商，非打新项目。）, @0xTugg（个人工程师号（pair.fund 建设者）以日常闲聊为主，非项目官号也无 mint/预售或空投可参与。）, @noir_wallet（产品已上线并持续迭代到 v2.3.2（钱包客户端），无 mint/预售价/代币分发可参与，非打新标的。）, @axxel_ai（AI 交易终端已上线并在推注册返利链接，属成熟产品获客内容，无 mint/预售等极早期参与点。）, @syntral_（12-24 新号但定位是已上线的 AI Agent 目录工具（基础设施），无 mint/白名单/代币分发，按铁律基础设施不收。）, @ZeroScanNet（LayerZero Zero 链的社区区块浏览器（第三方工具号），输出链上数据为主，非项目官号也无 mint/空投可参与。）, @DannyHongBlog（个人博客式账号（自我介绍+创作心得），非项目官号；关联的 @HumanBehindArt 亦无任何推文与发行信息。）, @mfanyu17（中文行情 KOL 个人号，内容为 BTC/ZEC/NIGHT 复盘与个人琐事，无项目发行信息。）, @AndrewChalm（个人故事/段子账号，内容为纽约生活叙事与互动提问，与打新毫无关系。）, @giwaalpha（GIWA 生态资讯/情报媒体号（非官方），只播报测试网项目数据，按规则纯新闻科普解读号不收。）, @ibrahimopl（账号是 KOL 或空投猎人，转推 AlphaX、nextbay 和 TapeOut 来赚取费用，不是项目自己的官号，也不是极早期可打新标的。）, @Fantoumi（这是个人艺术家账号，$SHIBU 已在 Solana 上线，属于老项目；Shibu World dapp 只是生态动向，不符合“极早期未开盘的打新项目”。）, @Chinedux8ia（这是尼日利亚本地生活或财富话题类个人账号，时间线里没有任何加密项目、代币发行或打新线索。）
- 404/失效 (3): @https, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3734)：ufNext=728, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
