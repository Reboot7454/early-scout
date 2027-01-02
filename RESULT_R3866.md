# RESULT R3866

- 时间：2027-01-02 21:49 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 3 + 候选复核 66）
- GetXAPI: balance_total 94.867 -> 94.105 | spendUsdEst≈0.1360
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1094 -> 1144 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=21 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=394, bytes=3022694)

## 新收录 (3 张)

- apy-rip｜APY｜@apy_rip｜打新｜focus:false｜links.x=https://x.com/apy_rip｜极早期官号（tw=2、fwing=2），有独立官网 apy.rip 与「Apes pay you on @Uniswap」定位，连发两条预热视频，被聪明钱追踪捕获，符合极早期官号预告收录条件。
- censusscreener｜Census Screener｜@CensusScreener｜台子/Meme｜focus:false｜links.x=https://x.com/CensusScreener｜官号明确「Launching soon on X Layer」，极早期代币筛选器，仍可参与。
- decisionlabhq｜Decision Lab｜@decisionlabHQ｜打新｜focus:false｜links.x=https://x.com/decisionlabHQ｜官号确认 $DCLAB 于 X Layer 的 Xeno 发射台 14:00 UTC 开盘并附免费 Genesis NFT mint，极早期可参与。

## 观察 / 拒绝

- watch (7): @Supertake（官网 supertake.com 已上线运营的金融 Agent 产品官号，但官号全篇为产品演示与内容迭代，未见代币、白名单或额度等参与机制，暂列观察。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号预告 Tolly RGB 发射台与 Tolly Fast，仍处 signet 测试、主网未上线，可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上后量子发射台，官号称已上线主网、可立即创建代币，属极早期发射台。）, @eidoschain（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 Genesis Sale 已开放（ETH/BTC/SOL 认购）且主网 Genesis 定于 2027-02-01，仍可参与。）, @XScope_Space（已发 $XSCOPE 代币并上线运行，属已发币工具项目，非极早期打新。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号确认后量子 NFT 市场已在 X Layer 上线并开放 1,111 只企鹅免费 mint（含代付 gas），极早期可参与。）, @scout_sensei（账号没有任何推文、0关注，仅有官网和产品发布榜定位，属于 SEO 和投票型看板，不涉及加密打新；没有官号预告，因此先列观察。）
- reject (23): @OceanSkyio（OceanSky 为成熟 NFT 平台，$OCN 已在 LBank/BingX/KuCoin 上线，Ocean Spark 属老项目 NFT 增发，按「已发币上线、老项目不收」排除。）, @olxlekan（纯 WL/GTD 抽奖转发 KOL 号，自己不是项目方官号，不构成极早期项目收录。）, @smart_leco（Web3 KOL 账号，仅发布 @inkrillaz、@wirelingsonink 等他方项目白名单抽奖，非项目官方推特。）, @Leco（个人生活号（加利西亚语日常推文），与加密打新无关。）, @Dylanbtc1（中文行情/时评 KOL 个人号，无自有项目、无 mint 或额度参与机制。）, @jiaodu668（「每日角度」为 meme 角度挖掘 KOL 号，只推荐他人素材角度，非项目官号且无自有发行。）, @0xwindy7（个人生活号（深圳，碎碎念与日常），无项目发布或打新参与信息。）, @MintsOnchain（Web3 社区联盟号，仅发布与其他社区的合作与 Discord 抽奖预告，无自有项目或可参与首发的代币/NFT。）, @DogiDrc20（2023 年已发币的 DRC20 老项目，非极早期。）, @luciaprotocol（已发 $LCI 并开启 Season 1 空投，TGE 定 Q1 2027，非极早期。）, @patientzero_sol（代币已在 Solana 上线并有交易量，非极早期未开盘。）, @PawpularApp（2014 年成立的老项目，已发 NFT 与代币，非极早期。）, @interlinkAg（大使/社区账号，项目已发 $ITL/$ITLG 并运行挖矿，非极早期。）, @Spawneth（AI 游戏项目，按规则游戏类不收。）, @nftcirclexx（NFT 合作/alpha 聚合号，非项目官号，无自身打新。）, @xboundai（开源 AI agent 工具/基础设施，无代币或发射预告，属基础设施不收。）, @CoinbellAI（AI 行情预测/数据分析号，无代币或发射预告，属行情分析类不收。）, @pac_computer（个人 AI agent 云电脑产品，无代币或发射预告，属基础设施/产品号不收。）, @OrdDropz（Ordinals 发射/市场平台，官号原创仅 1 条且为转述他人拍卖，无自身发射预告。）, @Fire_Goat_Ember（$FGOAT 已于 12-29 发币上线，属已发币 meme/游戏项目，不收。）, @CalledItgame（预测类游戏 App，仅 waitlist，无代币或发射预告，游戏类不收。）, @xlayer（这是 0 关注、0 推文、没有简介的 X Layer 撞名号或占用号，WatchLink 指向 @XLayerOfficial，并非官方账号，也没有任何预告。）, @learn（每日科普历史、NASA 与数学冷知识的个人科普号，非加密项目、无 mint 或链上参与线索。）
- 404/失效 (1): @Algogun_fun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3867)：ufNext=1144, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
