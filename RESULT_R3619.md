# RESULT R3619

- 时间：2026-12-28 16:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.759 -> 111.755 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1212 -> 1262 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=3025389)

## 新收录 (6 张)

- ploketh｜Plok (ERC-417)｜@PlokETH｜打新｜focus:false｜links.x=https://x.com/PlokETH｜12-27 新建极早期官号，简介自述为「首个 ERC-417」反向收益 ERC-20（下跌时买入用 ETH 分给持币者），概念新且尚未见合约或开盘。
- krakooink｜Krakoo｜@KrakooInk｜打新｜focus:false｜links.x=https://x.com/KrakooInk｜Ink 链 2,000 个免费 mint 小章鱼 NFT，官号宣布 WL 登记已上线、200 个 GTD 名额先到先得且满额自动关闭，极早期且仍可参与；无确定 mint 钟点不影响收录。
- hushtowerhq｜Hushtower｜@hushtowerhq｜台子/Meme｜focus:false｜links.x=https://x.com/hushtowerhq｜极早期官号（tw=14、fwing=1），官网 hushtower.com，连续发布 Coming soon 预告，Ink 链隐私 AI 项目仍可参与。
- eave-official｜Eave｜@eave_official｜Elysium 生态｜focus:false｜links.x=https://x.com/eave_official｜极早期官号（tw=73、fwing=18），官网 eave.pro，明确在 Elysium testnet 部署 V2，符合 Elysium 生态收录。
- siliconzerolab｜SiliconZero｜@SiliconZeroLab｜Tape/电路｜focus:false｜links.x=https://x.com/SiliconZeroLab｜极早期官号（tw=81、fwing=49），官网 siliconzero.xyz，X Layer 链上晶圆厂先锋季主网启动，仍可参与。
- roundusk｜Roundusk｜@roundusk｜台子/Meme｜focus:false｜links.x=https://x.com/roundusk｜官号12-28宣布平台正式开放，可自建交易对/发行代币并分手续费，仍处极早期可参与

## 观察 / 拒绝

- watch (3): @acegiwa（新建账号，0 推文、无简介无官网，只有 Discord alpha-1 线索，无法确认项目内容，暂列观察。）, @HumanBehindArt（0 条推文、仅官网与「Keep art human」定位，看不出是否发 NFT 或如何参与，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台（tw=89、fwing=20），testnet 已开放可参与，符合发射台收录。）
- reject (25): @ace（个人科技或相机评测博主，内容全是 Insta360、无人机等消费电子，与加密打新无关。）, @unredacted_org（501(c)(3) 非营利互联网基础设施组织（FreeSocks），明确表示未发也不背书任何代币，基础设施类不收录。）, @SolanaVikingsIO（Solana 部落游戏，官方宣布 RAID 代币已于 12-27 上线 pump.fun 并开盘，属已发币上线加游戏，不收录。）, @kubo_studios（独立 MMORPG「SideQuest Online」开发日志号，属游戏项目，无代币或铸造机制，游戏类不收录。）, @_malahn_（cosplay 个人账号，内容为 Cosplay 图片与维权贴，与加密打新无关。）, @LynnWWins（个人 KOL 账号（Superteam Vietnam 负责人），发的是活动、行程与社区动态，非项目官号。）, @Tokenized99（Pi Network 手机挖矿推广/返佣 KOL，非项目官号，无新发射或可参与打新。）, @Oringold_（MEME 叙事 KOL，仅讨论他人合约地址，非项目官号。）, @612ceros（BTC 行情新闻搬运 KOL，非项目官号，无打新。）, @ethnimbus（以太坊客户端基础设施老项目，非打新标的。）, @extendedapp（已发币 XTEN 的成熟 Perp DEX，非极早期。）, @FreedaoHome（已发币并开启 IDO 的 RWA/MEME 老项目，非极早期。）, @cbspears（比特币播客/媒体人个人号，发Runes日历与访谈内容，非项目官号）, @D2_Finance（链上多策略衍生品基金，2023年即上线、多期epoch与XTEN已发币，非极早期）, @_itzsammy（个人号以政治言论与转推为主，与加密打新无关）, @btc1668899（中文KOL/写手，转述TapeOut生态与SiliconZero动态，非项目官方账号）, @maksimmoon（个人builder号，所推DOGE MOON为DogeOS测试链游戏，游戏类不收）, @ShadooowOnX（个人剪辑/KOL号，转发访谈片段，非项目官方账号）, @EMPEROR158519（个人社区成员提出 TapeWiki Quest、Chipet 等构想，非项目官号）, @Berry03311（个人KOL喊单 X Layer 抗量子铭文与meme，非项目官方账号）, @BTCTerminal_（比特币浏览器终端已上线且pump.fun代币已列出CA，属基础设施+已发币，不收）, @xing8047（这是个人KOL观点号，不是项目官号，也没有发行或可参与的早期入口，因此不收录。）, @SkewTrade（产品已上线运营：0HTE已Live，并有积分与返佣活动，这属于已上线存量交易台，不是仍可参与的极早期发行。）, @0x_in4nn（这是个人内容号或博主号，21条推文中有17条是转推，主要为BEM/TapeOut生态宣传，既不是项目官号，也无新发行。）, @AltQuickCOM（这是2022年就已运营的中心化交易所，属于老平台，且当前只发布行情和订单簿播报，没有极早期可参与的发行入口。）
- 404/失效 (2): @https, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3620)：ufNext=1262, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
