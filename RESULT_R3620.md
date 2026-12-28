# RESULT R3620

- 时间：2026-12-28 16:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.732 -> 111.72 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1262 -> 1312 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=437, bytes=3033582)

## 新收录 (8 张)

- lazyfuri-nfts｜Lazy Furi｜@lazyfuri_NFTs｜打新｜focus:false｜links.x=https://x.com/lazyfuri_NFTs｜12-24 新建极早期 NFT 项目，命名与资料位均直接标注 FREE MINT，仍可参与。
- asterainkchain｜ASTERA｜@AsteraInkchain｜打新｜focus:false｜links.x=https://x.com/AsteraInkchain｜官号 12-28 宣布白名单开放并在 OpenSea 放有限免费 mint 名额，极早期仍可参与。
- frank3nnft｜FRANK3N｜@Frank3nNFT｜打新｜focus:false｜links.x=https://x.com/Frank3nNFT｜NFT 项目官号预告 coming soon 至 Robinhood 生态，合作申请开放中且尚未 mint，属可参与早期预告。
- freedaohome｜FREEDAO Life｜@FreedaoHome｜打新｜focus:false｜links.x=https://x.com/FreedaoHome｜官号发布 $CORAL 通过 FLAP 公平发射的官方 IDO 预告，CKEY 空投与早期社区仍可参与，符合新收录两条标准。
- heronprotocol｜Heron Protocol｜@heronprotocol｜GIWA｜focus:false｜links.x=https://x.com/heronprotocol｜GIWA 生态极早期项目，官号仅 12 推且入选 GASOK Phase 3，BARO 尚未正式上线，仍可参与。
- satoshismom｜CC0mon Trainers (Satoshi's Mom)｜@SatoshisMom｜打新｜focus:false｜links.x=https://x.com/SatoshisMom｜官号确认 CC0mon Trainers 免费 mint 的 WL 时间（12/28 14:00 ET），每地址限 1 个，仍可参与。
- curbdotxyz｜Curb｜@curbdotxyz｜台子/Meme｜focus:false｜links.x=https://x.com/curbdotxyz｜GIWA 上发射台，官号预告 Coming soon to GIWA，仍可参与。
- vanegiwa｜Vane｜@VaneGiwa｜GIWA｜focus:false｜links.x=https://x.com/VaneGiwa｜GIWA 上 $VANE 官号预告 soon on GIWA，极早期仍可参与。

## 观察 / 拒绝

- watch (4): @HumanBehindArt（官号 0 推文，仅由 Discord alpha-1 捕获，官号自身未发任何预告，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模块化代币发射台，测试网已开放可参与，官号持续发布产品预告。）, @Hanok_io（GIWA 生态积分/情报层，白名单已开放但主网未上线，官号近期无新预告。）, @tokeun_xyz（GIWA 上发射台，官网存在但官号零推文，无官号预告。）
- reject (22): @Lotion_joe（个人交易观点 KOL 号，仅点评已上线代币，非项目官号也无发行预告。）, @Bandit_IRL（社区吹捧第三方已上线代币 dphnAI 的个人号，非项目官号、无自有打新。）, @unredacted_org（501(c)(3) 非营利互联网基础设施组织，明确未发行任何代币，非打新机会。）, @SolanaVikingsIO（Solana 链游，RAID 代币与游戏已于 12-27 同步上线，属已发币游戏项目。）, @kubo_studios（非加密 MMORPG 游戏开发日志号，无代币/mint 线索，游戏类不收。）, @_malahn_（cosplay 个人账号，内容与加密打新完全无关。）, @amiasmg（个人账号（QED 合伙人）的创投/金融观点推，非项目官方打新号。）, @612ceros（行情/新闻聚合 KOL 号，已非早期，无官方项目或参与入口。）, @ethnimbus（以太坊客户端基础设施团队的版本发布号，属基础设施且非打新项目。）, @Tokenized99（Pi/手机挖矿推广个人号，推文全是拉人头邀请码返利，非项目官号且已上线。）, @Oringold_（中文 meme KOL 个人号，只发观察/叙事与合约地址，非官方项目号。）, @QEDInvestors（全球 VC 投资机构的 fintech 与行业观点号，属投资机构，非打新项目。）, @CallPutApp（已上线的期权交易应用（Base 上成交额达 5.9 亿美元），不属于极早期打新，也无新增参与入口。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，且 ATLAS 已上线。）, @LayerZero_Labs（LayerZero 官方机构号，已发币上线，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，非项目官号。）, @SuperWalk_（Move-And-Earn 老项目，已发币上线，非极早期。）, @LoopScale（Solana 上借贷协议，已上线运营，非极早期打新。）, @HalseyHuth（个人号（0xHalsey.eth，MoonPay/PayBox 员工），推文均为 AI、x402 行业评论，官号无 mint、预售或开盘预告。）, @PayBox（AI Agent 钱包产品号，已在 iOS、Android、Web 上线，属基础设施，官号无代币、mint 或预售钟点，不收。）, @kleffew94（个人号（x402 合著者、前 Coinbase、Replit），推文为 agent 界面与 x402 观点，无项目发行或 mint 预告。）, @caleb_banister（LayerZero Labs 联合创始人个人号，仅零散互动与表情帖，无新项目 mint 或预售预告。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3621)：ufNext=1312, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
