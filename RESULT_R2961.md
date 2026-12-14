# RESULT R2961

- 时间：2026-12-14 19:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 27.494 -> 27.342 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2599 -> 2649 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=98 nonNft=93 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2855678)

## 新收录 (2 张)

- hashmoles｜hashmoles｜@hashmoles｜打新｜focus:false｜links.x=https://x.com/hashmoles｜极早期免费挖矿NFT官号，官网已开放挖白名单，全部在链上铸造，可立即参与。
- hoonker-s｜Hoonkers｜@Hoonker_s｜打新｜focus:false｜links.x=https://x.com/Hoonker_s｜极早期像素风 NFT 官号（12月11日新建），已用 X 长文正式发声，仍处于可参与早期。

## 观察 / 拒绝

- watch (3): @Goatartonbsc（官号没有推文，也没有网站或公告；简介仅称是火羊年艺术项目，无法确认可参与，暂列观察。）, @Pawback_NFT（官号没有推文、没有网站，简介只称项目将在 Solana 上复活，无法确认参与方式，暂列观察。）, @Bruhersnft（账号定位为以太坊 NFT IP 项目且创建仅两天，但没有可见推文与官网，暂列观察。）
- reject (19): @stayliquidshow（加密访谈播客/媒体节目账号，非打新项目，按媒体内容号不收。）, @tehcscreener（链上图表/数据工具（@adam_tehc 旗下），属基础设施工具号，不作打新收录。）, @muddrockk（个人艺术家账号（0xMud）在推广 Golden Punks 免费 mint，按规则个人号不收。）, @successilver（pumpfun 交易员/创作者类 KOL 账号，内容为喊单视频，非项目官号。）, @bonnazhu（研究/顾问类个人 KOL 号，发布行业评论，并非项目官号。）, @MynerBtcMining（MBTC 已在 Solana/Raydium 上线交易，属已发币项目，非极早期可参与打新）, @OrdiLinkTrade（产品已主网上线并有 $ORDILINK 代币与回购销毁，属已上线项目非打新）, @fairmint（2018年成立并运营八年的股权上链基础设施公司，非极早期打新）, @interlinklabsas（2010年老账号、$ITL/$ITLG 代币已在流通挖矿，属已发币老项目）, @crypto_ninjas（加密新闻/研究媒体号，非项目官号，按规则纯新闻解读不收）, @MimboNode（2023年起的 BNB Chain GameFi 节点挖矿项目，代币与挖矿已运行，非极早期）, @pennywhaleio（PENNY 代币上线已约280天，属已发币老项目，游戏类不收）, @SpringX_Finance（已在运行的 Monad 生态收益协议，Season II 仅为机制调整，非极早期打新）, @perptools（DEXTools 官方永续 DEX 且已上线多链运营，基础设施不收；自称 LayerZero 未核验）, @NoosProtocol（NOOS 代币已流通并持续排放/销毁，项目已运营，非早期基础设施类）, @CelestiaOrg（官号已弃用，简介明确写着账号已迁至 @Celestia，且没有原创帖、粉丝极少，不是极早期可参与项目。）, @KaspaCurrency（自述为 Kaspa 无关联评论号，非项目官方号，且无任何原创内容与预告。）, @exoticdotxyz（这是一个已上线运营的代币化 pre-IPO 股票交易平台，属 RWA 交易前端而非极早期未上线打新项目。）, @blupryntco（合规区块链基础设施与注册表浏览器类项目，非打新或发射台，也无 mint/预售预告。）
- 404/失效 (1): @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2962)：ufNext=2649, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
