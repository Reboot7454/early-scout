# RESULT R3497

- 时间：2026-12-26 03:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.31 -> 114.308 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1346 -> 1396 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=27 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2992602)

## 新收录 (3 张)

- lilowiansnft｜Lilowians｜@LilowiansNFT｜打新｜focus:false｜links.x=https://x.com/LilowiansNFT｜官号首发 Ink 链 3000 枚 NFT 预告：GTD 免费 mint、公开 0.00022 ETH，12 月 27 日开铸，极早期且仍可参与（RT 抽白）。
- solg-app｜Solg｜@Solg_app｜台子/Meme｜focus:false｜links.x=https://x.com/Solg_app｜官号新建、仅27推，自宣正构建 Solana Genesis 风格自定义 bonding curve 发射台并已链上锁仓 $SOLG，属官号自己发预告的极早期发射台，按新规收录。
- bogvoyager｜Spelldrifters (Terencio)｜@bogvoyager｜打新｜focus:false｜links.x=https://x.com/bogvoyager｜官号自己宣布并已开启 Bitcoin Ordinals「Spelldrifters」mint，10,020 枚尚未打空，极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @pressinknft（官号已注册、fwing=1、Bio 自称 Ink 链 onchain pressing game 且被 Discord alpha-1 捕获，但 0 条推文、无任何视频/图片预告与参与入口，先列观察。）, @RCNouns（RoseCity Nouns 社区在 Base 免费 mint 艺术竞赛（TransientLabs）仍开放，但项目并非新首发。）
- reject (29): @Marvolo（2007 年老号，推文为骚扰/色情回复灌水，无任何项目或打新内容。）, @squinkfun（Ink 链 NFT 已发行且 $SQUINK 已开到 30m 市值，生态已被收购交接，属已上线老项目。）, @avhidotsol（ordrtrade 联合创始人个人号，内容为产品日常与个人感慨，非项目打新官号。）, @noy_cos（个人 KOL 号反复喊单 pumpfun 上的 MERS 代币，非项目官号，且代币已上线交易。）, @CryptoRo_YT（YouTube 加密 KOL，内容为 meme 币推荐和 VIP 群导流，非项目官号。）, @yogchill_（个人娱乐号，仅转推与单条生活化推文，无任何加密项目内容。）, @William_Blake（1517 Fund 联合创始人个人号，内容是哲学/创投观点，无任何代币或 NFT 发行。）, @masonbtc_（加密研究员/资讯 KOL 号，只做行情与叙事解读，非项目官号也无新发行。）, @SubnetRadar（Bittensor 数据面板已上线运行，属基础设施、工具，无打新参与入口。）, @TheCryptoPills（这是 Micha Klein 的 2021 年老牌 NFT 系列，已上线，非极早期。）, @deadpouule（这是 hookitfun 创始人个人号，非官方项目，也没有独立打新入口。）, @AnubisLayer1（Anubis Chain 主网自 2026 年 4 月已上线且规模成熟，并非极早期。）, @Zibitechfun（这是 Solana 后量子安全基础设施，代币已上线，属基础设施类。）, @clanker_world（Clanker 发射台已在 Base 成熟运行，并非极早期项目。）, @Rafacampos271（这是 $DOG 粉丝个人号，另有自制小游戏预告，但非官方项目打新。）, @Multisea_io（这是 NFT 跨链托管和聚合协议，已运行，属平台，而非打新首发。）, @MichaKlein1（这是艺术家个人号，且项目是老牌 Crypto Pills，非极早期。）, @orxyne（多链代币索引/OHLCV 免费 API 属基础设施，非打新或发射台标的，按铁律不收；仅覆盖 Elysium 索引，非 Elysium 部署。）, @Jova_Beta（$DOG 社区内容/应援号，发布圣诞祝福与 MV 宣传，属成熟老 meme 生态粉丝号，无新项目发行或 mint。）, @ThaCryptoSaiyan（个人说唱歌手/KOL 号，发布 $DOG 主题 MV 与壁纸，非项目官号、无 mint。）, @Isiramen_Gideon（个人插画师账号，推文为日常与画作；关联的 @RCNouns 免费 mint 由项目官号发布，本号不是项目官号。）, @J72MeDia（足球比赛集锦剪辑号，内容与加密无关。）, @Avimanyutwt（个人 KOL 号，内容为 Devin 免费额度分享、随机技术贴与吐槽，无自有项目、无 mint。）, @3d_punk（个人 NFT 艺术家号，仅旧项目 Phase 2 白名单（10 月）与行情随笔，非极早期新项目。）, @xing8047（个人观点 KOL 号，推文为 TapeOut 信徒抒情与游戏推广，无自有项目、无 mint/发行预告。）, @Jiajia_OKX（OKX 社区大使/品牌经理个人号，内容为直播抽奖与科普，无自有项目或 mint。）, @madebyshun（个人建设者账号，其 @quadra 代币已上线，并进入 DEX 的 AI 榜单交易，不是尚未参与的早期打新。）, @EMPEROR158519（TapeOut 社区成员的个人号，内容为抽奖、反馈与圣诞祝福，非项目官号，也无发行。）, @HandlesLink（支付类基础设施产品，已多链上线运行，无代币，也无 mint 或预售可参与窗口。）
- 404/失效 (1): @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3498)：ufNext=1396, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
