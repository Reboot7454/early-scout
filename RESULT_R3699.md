# RESULT R3699

- 时间：2026-12-30 09:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.423 -> 109.419 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2095 -> 2145 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=450, bytes=3063897)

## 新收录 (3 张)

- itsinkmaxis｜InkMaxis｜@Itsinkmaxis｜GIWA｜focus:false｜links.x=https://x.com/Itsinkmaxis｜极早期Ink链NFT官号，明确Free Mint预告并开放GTD/白名单
- vantinkxyz｜Vantink｜@Vantinkxyz｜GIWA｜focus:false｜links.x=https://x.com/Vantinkxyz｜极早期Ink链NFT官号，明确WHITELIST OPEN并开放合作
- gloozyonink｜GLOOZY｜@GloozyOnInk｜GIWA｜focus:false｜links.x=https://x.com/GloozyOnInk｜Ink链极早期NFT，官号明确GTD开放、free mint、snapshot soon，仍可参与

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，testnet开放可参与，属发射台类型）, @InkBoundsNft（Ink链NFT项目但官号0推文无任何预告，无法确认仍可参与）
- reject (29): @uihssn（个人设计师接单/作品展示号，无代币或打新预告，属个人号，因此不收录。）, @cRs727（NFT艺术家个人号发1337Skulls艺术图，官号未发布白名单或mint开放预告，属个人号，因此不收录。）, @ParkEarth67（浏览器3D多人游戏demo为主，仅口头提到未来或接入社区meme币，没有具体发行预告，并按规则游戏类不收录。）, @yardworktown（代币已上线交易（pump地址已在bio、已付Dexscreener），非极早期仍可参与阶段。）, @TakesideDotFun（$TAKESIDE已在Solana开盘，首轮竞猜已派奖，DEX已付费，非极早期仍可参与。）, @PlayMintXYZ（自带代币经济游戏平台，$PLAYMINT已上线6天且bio挂CA，属已发币上线并涉及游戏类，因此不收录。）, @PippinwareLLC（游戏开发引擎Alliance Engine厂商号，无代币、mint或空投预告，属游戏或基础设施类，因此不收录。）, @GeoApo13（个人KOL账号，仅发表对@peaq的看涨观点，无自有项目或发行预告，因此不收录。）, @CryptoSupport7（Web3营销与交易所上线代理服务商，自身非打新项目，因此不收录。）, @_joeharris（纯个人生活账号，推文与加密无关，无项目或发行信息，因此不收录。）, @stepmineapp（健康健身App已正式上线，非打新/发射台，且无代币或mint预告）, @Treggs6（个人号，讨论代币经济观点，非项目官号）, @UmbraPrivacy（隐私协议已成熟运营，Elysium存款开放属既有产品，非极早期打新）, @OnChainGm（多链faucet/桥接聚合工具已上线运营，非极早期打新）, @zerdexmarket（$ZDX已发币上线并主网上线质押，属老项目）, @luciaprotocol（已进行TGE前空投与Season 1，非极早期新打新）, @singularity_bly（个人号，讨论数学/AI突破，非项目官号）, @ANetworkLLC（已上线挖矿App并进入CertiK测试网阶段，属老项目非极早期打新）, @ZeroScanNet（LayerZero Zero链第三方区块浏览器，属基础设施非打新）, @SlateAgent（AI代理工具已发币$SLATE上线Montra，非极早期打新）, @0xOBSlDlAN（个人KOL行情资讯号，非项目官号）, @Yanagibashi1106（日本媒体记者个人号，非加密项目）, @solv_ch（Solv华语社区老项目已发币，非极早期）, @dogdamassa（$DOG社区老项目，非极早期打新）, @ianai_lab（$DOG社区KOL个人号，非项目官号）, @TangoTango（个人 $DOG 社区 KOL，时间线 20 条全为转推无官号原创，$DOG 早已发行且 mint 关闭，属老币社区喊单，非极早期新项目官号。）, @Jova_Beta（连续原创推文均为 solana 桥接 $DOG（dog1viwbb…）喊单，属已上线老币社区推广，非极早期未发行项目。）, @BMCryptoSwe（BTC 数据分析/资讯号，逐条播报 $DOG 持有数与交易量等静态数据，非项目官号也无任何新发行或预售信息。）, @AmericanpulseQ（美国政治新闻搬运号，全部内容为时政爆料，与加密打新无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3700)：ufNext=2145, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
