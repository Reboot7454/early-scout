# RESULT R3581

- 时间：2026-12-27 21:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.668 -> 112.666 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2429 -> 2479 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2976648)

## 新收录 (3 张)

- igninu｜IGNINU｜@IGNINU｜台子/Meme｜focus:false｜links.x=https://x.com/IGNINU｜今日新建的 X Layer meme 官号，仅 2 条推文即公布合约地址，仍处极早期，可参与。
- layerpaddotfun｜LayerPad｜@LayerPaddotFun｜台子/Meme｜focus:false｜links.x=https://x.com/LayerPaddotFun｜X Layer 上 AI 发射台官号，今日首推、尚未开盘，属极早期发射台且仍可参与。
- blackmintapp｜BlackMint｜@BlackMintApp｜打新｜focus:false｜links.x=https://x.com/BlackMintApp｜官方明确 BlackMint 代币将于 12-28 发射（由 12-27 延期），极早期仍可参与打新。

## 观察 / 拒绝

- watch (4): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期代币发射台，官号宣布测试网已全面开放可创建/交易代币，仍可参与）, @epayelysium（$EPAY 已于 12-22 在 Uniswap v4 上线交易，非未开盘窗口，但 Elysium 上的 neobank 部署可跟踪。）, @myrenfinance（关注量极低的早期支付官号，仅有产品预览，无代币或可参与打新入口。）, @VoidSwapApp（极早期隐私 swap 官号宣称 Coming soon，但无代币或明确参与入口，暂列观察。）
- reject (27): @CuanAirdropCom（印尼空投教程KOL号，只整理/转发他人项目教程，非项目官号且无自身可参与发行）, @Airdropinsider_（空投资讯/教育媒体号，汇总第三方项目信息，非项目官号，按规则纯媒体号不收）, @0xShvkes（个人加密研究员/KOL，推文以AI/DeFi深度内容和SleuthIntel推广为主，非项目官号）, @Eliteonchain（个人DeFi教育者/研究员，内容为行情与项目分析，非项目官方推特）, @Whisper__7（个人内容创作者、Injective社区大使，非项目官方号，无自身可参与发售）, @Money_1Dollar（$1 meme币社区推广号，该项目已上线交易且推广超两年，属已发币老meme）, @KarstenPalmer（17岁个人AI开发者，发布humanizer/font等AI项目，非加密打新项目官号）, @FardeemM（个人开发者，推文以AI研究、播客与创业日常为主，非加密打新项目官号）, @ArcanusNetwork（去中心化隐私基础设施项目（VPN/Phone/Mail/Messenger/Browser），正申请Arc/Circle grant，无代币发售或可参与入口，按规则基础设施不收）, @zkpawky（Doodles社区个人号/内容创作者，非项目官方推特，无自身可参与发行）, @miningunivers3（挖矿项目测评/信息分享类KOL号，非项目官号，不属打新对象）, @SingulantChain（AI Agent安全基础设施项目，非打新/发射台，且无代币发行预告）, @paskywallet（已发币($Pasky pump CA)的钱包产品，非极早期打新）, @voutwallet（已上线主网的RGB比特币钱包，基础设施类，非极早期打新）, @Pq402dev（Solana后量子支付基础设施，非打新/发射台，无代币发行预告）, @unseendotmoney（已上线并已发币的隐私交易协议，非极早期）, @extendedapp（已发币XTEN的Perp DEX，老项目，非极早期）, @OpalDeskApp（Solana Devnet上的私密报价室工具，基础设施类，无代币发行预告）, @EaglyFi（Hyperliquid上的自营交易平台(prop firm)，已上线运营，非打新）, @kineticwallet（钱包属基础设施，官号自 3 月起已停更，非极早期新项目。）, @ThalerFinance（私募 beta 的 SOL 中性收益策略产品，官方明示无代币，无打新节点。）, @upochtech（AI 代理 checkpoint 属基础设施，官方 bio 已带合约地址、已发币上线，无打新环节。）, @Avimanyutwt（个人 KOL 号，自述 stealth 中，无官方项目与打新入口。）, @BitGoldKnight（个人KOL号（2013年老号），内容是 Tape 生态科普评论与自建开源小工具，非项目官方号，也无任何首发/可参与活动。）, @maksimmoon（个人开发者号，主推已上线 DogeOS 测试网的游戏 DOGE MOON，游戏类且已上线，不符合极早期可参与打新门槛。）, @voxelemon（个人 NFT 艺术家号，1/1 艺术品拍卖已在 Transient Labs 开卖，属个人创作者而非项目方打新。）, @arun_14159（个人 degen 交易员号，内容为吐槽与零星 meme 币喊单，无官方项目或任何首发可参与信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3582)：ufNext=2479, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
