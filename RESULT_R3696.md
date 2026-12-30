# RESULT R3696

- 时间：2026-12-30 08:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.478 -> 109.473 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1945 -> 1995 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=25 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3061455)

## 新收录 (1 张)

- underlifeweb3｜UNDERLIFE｜@UNDERLIFEweb3｜打新｜focus:false｜links.x=https://x.com/UNDERLIFEweb3｜官号推文仅15条、粉丝6个，属极早期，含实机预告视频；已发白皮书，500个免费角色 mint 白名单未关闭，仍可参与。

## 观察 / 拒绝

- watch (2): @ParkEarth67（极早期官号（tw=6）有独立官网，但主体为浏览器 3D 社交游戏，仅口头预告未来集成 memecoin，无 mint/代币机制。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期可编程发射台，官号宣布testnet已开放可创建代币，仍可参与。）
- reject (31): @GencoLaw（个人 KOL 号，官号原创 0 条，无任何项目/代币预告。）, @JosephineOriak_（个人 memecoin 交易/写作 KOL，内容为点评他人项目而非自有项目预告。）, @cRs727（个人艺术家号，发 #1337Skulls 个人作品，无官方项目/开盘机制。）, @yardworktown（pump.fun 代币已于 12-30 05:04 上线并支付 Dexscreener，属已发币上线，不在未开盘阶段。）, @TakesideDotFun（$TAKESIDE 已发 CA 并开放下注交易、DEX 已付费，属已发币上线。）, @PlayMintXYZ（平台已上线 6 天并有 Solana 代币 CA，属已发币上线阶段。）, @GeoApo13（个人 KOL 号，仅转推与评价 @peaq，无自有项目预告。）, @CryptoSupport7（营销/募资/上币服务中介，非新项目官号，且明示收费推广。）, @_joeharris（个人生活账号，推文与加密无关、浏览量为 0。）, @Alpha_scanners（已上线运营的链上数据/信号分析平台，非极早期打新项目，属基础设施工具。）, @Treggs6（个人KOL账号，讨论Launch to Seed等话题，非项目官方号。）, @OnChainGm（已上线的多链水龙头/桥接平台，成熟产品非极早期打新。）, @CocoroShibaCoin（BNB Chain meme币已fair launch上线并已发CA，属已发币项目。）, @luciaprotocol（已运行多季空投、有TGE计划的营销基础设施项目，非极早期。）, @SlateAgent（AI协作工具类项目，已通过Montra在Elysium发币上线，非打新且属AI工具。）, @ZeroScanNet（LayerZero Zero链的第三方区块浏览器/数据看板，属基础设施非打新。）, @BoomBotsOnSui（Sui上已上线运营的NFT游戏项目，属游戏类且已发币，不收。）, @0xOBSlDlAN（个人KOL账号，发布宏观与行情资讯，非项目官方号。）, @AmericanpulseQ（这是美国政治新闻搬运号，无任何加密项目或发行线索，与打新无关。）, @dogdamassa（这是已成型的老 $DOG 生态项目（DOG CITY），并非极早期新发行，无法参与。）, @ianai_lab（这是 $DOG/Bitcoin 内容型 KOL，持续科普与行情，并非项目官号。）, @TangoTango（这是 $DOG 个人信仰号，原创推文为 0，内容全为转推，并非项目官号。）, @Jova_Beta（这是 $DOG 老币的推广和信仰号，围绕已上线代币喊单，并非新项目。）, @BMCryptoSwe（这是 Bitcoin Runes 和 $DOG 的数据播报号，属于内容媒体性质。）, @Simon7394466717（这是 TapeOut 社区个人建设者号，发布参与心得，并非项目官号。）, @Jiajia_OKX（这是 OKX 官方社区大使和品牌经理的个人 IP 号，发布内容与行情和话题视频有关。）, @agora_（这是日文个人日常号，内容为动漫和生活吐槽，没有加密相关内容。）, @ALGO_BRO（这是 Algorand 行情和信仰 KOL 号，围绕 $ALGO 价格以及生态新闻，并非新发行官号。）, @AstraCoreGlobal（2023年创建的钱包+DEX基础设施账号，主要推广 $CA/$CALLDOG 的第三方预售，并不是极早期新项目。）, @cryptolution101（2.5万粉的 YouTube/数据 KOL 个人号，只研报 $DOG 与 Runes，不是项目方官号。）, @FelixWu88888（个人号，是 TapeOut 社区 KOL 和线下活动主理人，TapeOut 已发币并开展 PoB 挖矿，非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3697)：ufNext=1995, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
