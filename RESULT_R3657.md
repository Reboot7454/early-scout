# RESULT R3657

- 时间：2026-12-29 11:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.488 -> 110.481 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3112 -> 45 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3051347)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，测试网开放可参与，官号活跃预告）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号明确「Mainnet is closer than you think」并开放public beta，LitVM上发射台基础设施，极早期仍可参与。）, @0xOmnia（关注者颇多的人士账号（非 Elysium、Kinetiq 官方账号），披露 Elysium 测试网 precompiles alpha、Umbra 隐私集成等，但没有 mint/参与入口，因此列为 watch 生态线索。）
- reject (31): @mumpquant（体育博彩/NHL·NFL 让分模型个人号，只发投注选单，无代币发行或打新预告，不属打新雷达范围。）, @SubwayRunCoin（官号 12-29 宣布 now LIVE 并附 pump.fun CA，代币已开盘上线，属已发币上线，不再是仍可参与的极早期，不收。）, @CrabStar_io（Solana 已有 $CRAB 代币与 Telegram Oracle 工具的成熟社区项目，推文为运营和 Play free 游戏入口，非极早期打新。）, @runmoney_app（Base 上跑步 5K 存 USDC 赚息的成品应用（Aave/Strava），已收会员费，无代币发行或打新预告，不建卡。）, @CyberBu11（个人 NFT 收藏者/KOL 号（自述被裁仍买 NFT，聊 @Grimveil_nft、@hoojafun），非项目官号，不收。）, @QuestAndTrade（浏览器幻想 RPG 且 $EGGS 已开盘交易（官号称首 4 小时成交 270 万枚），属游戏类+已发币上线，不收。）, @HeyResearch（已运行 $HEY 代币与付费安全审计/建设者情报业务的成熟项目（2022 建号），非极早期发行。）, @playlumenfield（免费网页像素农场游戏 2.0，全程无代币、钱包或发行表述，游戏类不收。）, @farmingfungame（农场 MMO 官号明确「no token, no airdrop」，仅 1 条原创「Hi!」，属游戏且无发行，不收。）, @renaissCLTB（已在 Binance Wallet 运营、YZi Labs 支持的代币化卡牌平台，非极早期；12-28 仅「与 @Stoxesfun 新合作 coming」为合作预告，无发行窗口。）, @Oringold_（中文KOL/叙事解读号，非项目官号，无自身代币或发射计划）, @HODLonAnubis（已上线并达2000万美元市值，属已发币老项目）, @RGB_Pioneers（RGB生态资讯聚合媒体号，非项目官号）, @meleemarkets（已上线运营的预测市场平台，非极早期）, @AstraCoreGlobal（钱包基础设施产品，非打新标的）, @HumanBehindArt（零推文、无任何项目信息，无法判断）, @MidasHandxyz（LitVM测试网预测市场，已上线beta，非极早期打新）, @CocoroShibaCoin（已发币上线并可在PancakeSwap买入，属已上线meme）, @Anubis_Labs（Anubis生态孵化器/资本机构，非打新标的）, @inkbitsv4（官号0推文、无任何预告或可参与信息，仅bio自称onchain collectibles v4，无法确认极早期可参与。）, @bittensor（Bittensor为已上线成熟项目，非极早期打新标的。）, @clanker_world（clanker.world为已上线成熟发射台，非极早期项目。）, @Rocket_Swap_（RocketSwap为已上线DEX，非极早期打新项目。）, @brianfurryan（个人号，内容为meme币喊单与个人项目更新，非项目官号。）, @mia_okx（OKX VIP个人号，非项目官号，无打新标的。）, @DennisFurrer（个人builder号，内容为Hyperliquid/Elysium生态开发，非项目官号。）, @bitcoin2themars（个人KOL号，内容为布道与行情观点，非项目官号。）, @maksimmoon（个人builder号，内容为DogeOS上个人游戏与meme，非项目官号。）, @briann1312（这是个人开发者账号自发起的 Solana pump.fun meme 币，代币已上线并已支付 DEX 费用、执行了锁仓；它不属于项目官方账号的极早期打新，因此按“已发币上线+个人号”排除。）, @ARKofTheReaper（这是 XRPL 上的慈善捐赠/治理老项目（Ark Institute，2022 年至今），没有 mint、预售或极早期参与窗口，不符合新收录两条门槛。）, @_itzsammy（纯个人政治时评号，无项目、无代币、无参与入口，与加密打新雷达无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3658)：ufNext=45, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
