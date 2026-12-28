# RESULT R3621

- 时间：2026-12-28 17:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.692 -> 111.688 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1312 -> 1362 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=443, bytes=3041902)

## 新收录 (7 张)

- inkpunks-net｜ink punks｜@inkpunks_net｜打新｜focus:false｜links.x=https://x.com/inkpunks_net｜极早期NFT项目官号，官网已上线，官号预告mint soon并开放免费mint抽奖，仍可参与
- 212dead｜212 DEAD｜@212dead｜打新｜focus:false｜links.x=https://x.com/212dead｜Ordinals 极早期 NFT，官号宣布 192 枚免费 mint 即将开启、2 每钱包，仍可参与。
- wizhooksa｜WIZHOOKSA｜@WIZHOOKSA｜打新｜focus:false｜links.x=https://x.com/WIZHOOKSA｜Robinhood Chain 极早期 NFT，官号确认 12/30 7:00 PM UTC 开 mint，GTD/WL 仍可参与。
- hanok-io｜Hanok｜@Hanok_io｜GIWA｜focus:false｜links.x=https://x.com/Hanok_io｜GIWA 生态极早期项目，官号开放白名单与 HANOK Intelligence，仍处主网上线前。
- scrap-rh｜SCRAP｜@Scrap_RH｜打新｜focus:false｜links.x=https://x.com/Scrap_RH｜Robinhood 链上极早期 NFT 官号，明确发布 Coming soon 预告并已对多个 NFT 社区开放白名单 mint，仍可参与，粉丝仅 3 说明极早期。
- tokeun-xyz｜Tokeun｜@tokeun_xyz｜GIWA｜focus:false｜links.x=https://x.com/tokeun_xyz｜GIWA(GIWA_by_Upbit) 上极早期发射台官号，官网 Tokeun.xyz 已上线并招募项目上线，仍可参与，无推文但定位明确。
- notos-launchpad｜Notos Launchpad｜@notos_launchpad｜台子/Meme｜focus:false｜links.x=https://x.com/notos_launchpad｜官号为 BNB L1 原生发射台，仅 5 粉、10 推，处于 Devnet 阶段且尚未主网开盘，符合极早期发射台收录条件。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeEVM/DogeOS 极早期发射台，测试网已开放可创建代币，仍可参与。）
- reject (26): @tD_0101（链上数据分析KOL，无项目官号或打新预告，属个人号）, @kex_pet（AI代币评论/研究个人号，非项目官号，无打新预告）, @Jookiaus（数据经纪个人号，建私人群，非加密打新项目）, @LuminaBench（AI新闻/评论媒体号，非项目官号，无打新）, @BerkeleyRL（AI研究实验室账号，非加密打新项目）, @ganjathang（个人号，虽在构建perpupfun但非项目官号，无打新预告）, @TinyHumansAISol（已发币上线meme项目，非极早期）, @leverage_layer（已上线杠杆协议，V2合约已部署，非极早期）, @sterlingaixyz（RWA收益协议已上线积分活动，非极早期）, @xCryptoParadise（加密媒体/KOL 号，$SEAL 已上线并公开合约，老项目，非极早期打新。）, @CallPutApp（已上线的链上期权产品（Base 等），基础设施类且非新盘打新，仅 S1 空投。）, @ethnimbus（老牌以太坊客户端开发团队，属基础设施，无打新要素。）, @PulseTGC（PulseChain 老项目，$PTGC/$UFO 已上线交易，非极早期。）, @Oringold_（个人 KOL/叙事解读号，非项目官号，谈 CAS20 meme 却不发盘。）, @extendedapp（已上线的 perp DEX，基础设施类，XTEN 空投签署期临近结束，非新打新。）, @VouchLSD（已上线运行的 PulseChain 流动性质押/MEV 中继基础设施，属已发币老项目，非极早期打新。）, @RSITOKENPLS（$RSI/$SHADOW 已在 PulseChain 上线交易，属已发币老项目搞抽奖与喊单，非极早期。）, @SuperWalk_（已运营 30 万用户的 Move-and-Earn 游戏项目，属老项目且为游戏类，不在收录范围。）, @Yuri_NTS_dev（个人开发者账号，$SCADA 已在 PulseChain 发币并运行，属老盘不是新发射。）, @LiquidLibertyio（2025 年即已完成审计并上线 Vault 的老项目，当前推文多为闲聊，非极早期打新。）, @0xBaalRock_FINK（$FINK 已在 PulseChain 发币交易，账号以喊单晒图为主，属已上线 meme 非新盘。）, @FupaFinance（$FUPA 已在 PulseChain 流通，主打验证者回购销毁，属已发币老 meme 项目。）, @Pittbull_PLS（$PITTBULL/$BULLY 已在 PulseChain 上线交易，官号主要转发与喊单，属已发币老项目。）, @Shiblaunchpad（平台币已经上线，主网发行也已经关闭，推文以 CAS20 科普和界面问答为主，不属于仍可参与的极早期发射台。）, @KryptoniteShow（这是每日加密行情节目和 YouTube 媒体账号，不是项目方官号，也没有打新、预售标的。）, @Jackie1101081（这是个人创始人号，内容为 AI 游戏、游戏美术和 vibe coding 讨论，不是项目官号，也没有打新或预售可参与。）
- 404/失效 (2): @https, @VersaVaultio
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3622)：ufNext=1362, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
