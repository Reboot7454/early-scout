# RESULT R2962

- 时间：2026-12-14 19:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 27.311 -> 27.137 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": ["World of Meme (@WomeOnRH)", "Traveling Takoyaki (None)"], "le2hHits": []}
- ufCursor: 2649 -> 2699 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=135 nonNft=124 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=390, bytes=2857413)

## 新收录 (5 张)

- muddrockk｜Golden Punks (poppunks)｜@muddrockk｜打新｜focus:false｜links.x=https://x.com/muddrockk｜官号自行发布 BNB 上 Golden Punks 免费 mint（poppunks.fun/golden），并向 Chainworks 持有者发 1090 钱包白名单快照，仍可申请参与。
- tcashcoin｜TCASH｜@tcashcoin｜挖矿｜focus:false｜links.x=https://x.com/tcashcoin｜官方主网12-13刚上线、无预挖无开发者基金，任何人可自挖/进0%手续费矿池，属极早期仍可参与的PoW挖矿打新。
- tileongiwa｜TILE (기와)｜@TileOnGIWA｜GIWA｜focus:false｜links.x=https://x.com/TileOnGIWA｜GIWA生态极早期meme币官号，官宣Coming soon仍可参与
- gaejuki-giwa｜Gaejuki｜@Gaejuki_Giwa｜GIWA｜focus:false｜links.x=https://x.com/Gaejuki_Giwa｜GIWA生态极早期meme币官号，持续发布预告视频仍可参与
- tilesongiwa｜Tiles (기와) Community｜@tilesonGIWA｜GIWA｜focus:false｜links.x=https://x.com/tilesonGIWA｜该账号是 GIWA 生态极早期文化币 $TILES 的官号，已有独立官网和社区，并自述将在节后以公平发射方式开放；虽然没有具体钟点，按新门槛仍予收录。

## 观察 / 拒绝

- watch (6): @Goatartonbsc（BSC 新号（20 粉、0 推文），简介仅称以艺术延续山羊精神，官号尚未发布任何 mint 或参与预告，暂列观察。）, @Pawback_NFT（Solana NFT 新号（10 粉、0 推文），简介称「coming back to life on Solana」，官号尚未发布任何 mint 预告，暂列观察。）, @Bruhersnft（以太坊 NFT 新号（23 粉、仅 2 推文），简介称打造最大 IP，但官号未发布任何 mint 或参与预告，暂列观察。）, @GiwaCat_（GIWA链首个猫NFT官号，但5,555只已在Sepolia测试网全部铸造、暂无新参与入口，且为旧号被封后重启，先列观察。）, @interlinklabsas（免费挖矿与质押仍开放、ITLG/ITL尚未上所，但账号2010年、推文4500+且刚披露通知系统被黑，需再核真实阶段。）, @Deoksangi（GIWA吉祥物形象号，无明确发行/参与动作，列观察）
- reject (23): @stayliquidshow（加密访谈播客节目号，内容为采访与直播，非打新/发射项目，无任何 mint 或参与机会。）, @tehcscreener（已上线运行的图表/数据看板工具（含视频实验室），属工具类产品而非可参与的极早期打新或发射台。）, @bonnazhu（ForgD 研究员/顾问的个人观点号，长文分析为主，非项目官号，无 mint 或参与机会。）, @lulu70191243（Monad 大中华生态负责人个人号，生态宣传与大会内容，非独立打新项目。）, @MoneyStack9（韩国 Web3 内容创作者/大使个人号，科普与活动推广为主，无项目发行信息。）, @isiain（个人开发者账号，原创极少（1 条代码吐槽），其余为转推，无项目或 mint 信息。）, @OrdiLinkTrade（产品与$ORDILINK代币均已在主网流通并有回购销毁，无早期mint/预售入口，不属于极早期可参与打新。）, @fairmint（2018年起的股权上链合规公司，属RWA/证券基础设施成熟项目，非极早期打新。）, @NBcoin_Official（账号自2015年、已有区块浏览器与钱包生态，属长期运行老项目，口号式宣传无法核实早期性。）, @SnowBullCoin（pump.fun 上已发币上线，时间线混入多条他人pump.fun推荐与无关推广，非早期打新。）, @crypto_ninjas（媒体新闻号，仅科普报道CAS20等标准与行情新闻，按规则不收媒体/KOL。）, @MynerBtcMining（MBTC已在Solana/Raydium流通，同文案反复刷屏并称2027年上所，属已上线的meme/矿币盘。）, @MimboNode（2023年起的BNB Chain GameFi节点挖矿项目，代币与挖矿站均已上线运行，属游戏类老项目不收。）, @perptools（已上线运营的perp DEX，非极早期打新项目）, @LayerZero_Labs（LayerZero Labs官方公司号，非打新项目）, @MintAura（长期免费NFT铸造台，非极早期新项目）, @renaissCLTB（已上线Binance Wallet的成熟卡牌项目，非极早期）, @caleb_banister（LayerZero联合创始人个人号，非项目号）, @arilitan（LayerZero前高管个人号，非项目号）, @amiasmg（QED投资人个人号，非项目号）, @QEDInvestors（该账号是全球金融科技 VC 的机构号，被误标为 LayerZero，既没有代币，也没有任何打新预告。）, @Bakxys（这是 LayerZero Labs CBO 的个人号，不属于项目官号，也没有打新预告。）, @SuperWalk_（SuperWalk 是 2022 年上线、拥有 30 万用户的 Move-and-Earn 老项目，现仅进行活动奖励发放，并非极早期打新。）
- 404/失效 (1): @Maksae_GIWA
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2963)：ufNext=2699, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
