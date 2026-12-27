# RESULT R3567

- 时间：2026-12-27 14:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 118（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 44）
- GetXAPI: balance_total 112.997 -> 112.994 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1729 -> 1779 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=18 | keywordSentToDs=12 | nonKwSentToDs=10 (probed=30)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=400, bytes=2977546)

## 新收录 (5 张)

- bunkerpqcfun｜Bunker PQC｜@bunkerpqcfun｜台子/Meme｜focus:false｜links.x=https://x.com/bunkerpqcfun｜Solana/ETH/BTC 后量子发射台，官号发布 Bunker Pass 白名单与 $BUNKER 预售预告，极早期仍可参与。
- giwapad-giwa｜GIWAPad｜@giwapad_GIWA｜台子/Meme｜focus:false｜links.x=https://x.com/giwapad_GIWA｜GIWA 链上发射台，官号极早期、测试网阶段仍可参与，含自有 DEX 与桥。
- gigglepadfun｜GigglePad｜@gigglepadfun｜台子/Meme｜focus:false｜links.x=https://x.com/gigglepadfun｜BNB Chain 发射台，官号明确「launching soon」且 $GPAD 尚未发行，极早期可参与。
- xrpadfun｜xrpad｜@xrpadfun｜台子/Meme｜focus:false｜links.x=https://x.com/xrpadfun｜官号处于极早期（粉丝 38），自报发射台和跨链桥已可用、即将全面上线，官方代币尚未发行；按新收录门槛的极早期标准收录。
- qpagents｜Post-Quantum Agents｜@QPAGENTS｜台子/Meme｜focus:false｜links.x=https://x.com/QPAGENTS｜项目官号极早期（2026-12-08 建号、161 粉、16 推），官号自己发帖宣布抗量子钱包和 Mua 隐私金库在 BNB 测试网上线，并附带水龙头与试用链接，因此仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS(DogeEVM) 上的极早期发射台官号，测试网已全面开放，可创建并交易代币，仍可参与。）
- reject (16): @Money_1Dollar（$1 已上线并运行两年、上 20 家 CEX，属已发币老项目，非极早期。）, @Cyberzks（个人 KOL 号，内容为 RGB 资产分析与观点分享，非项目官号。）, @playlootmine（2.5D 提取 RPG 游戏已上线可玩，属游戏类，按规则不收。）, @BaseChain（链上艺术/Ordinals 收藏项目，非打新发射或预售，且非极早期。）, @playheistcity（浏览器多人游戏已上线并已发 $HEIST，属游戏类且非极早期。）, @realworldjohn（个人号，内容为动漫/体育闲聊，非项目官号。）, @Focusd1B（个人号，仅零散评论，无项目发射或预售信息。）, @cc0company（$CC0 已发行并在 Uniswap 交易，发行平台已上线，SMOL CARDS 已铸造 900/10000、正在进行中，属于已上线项目，并非极早期。）, @miningunivers3（这是矿圈媒体或 KOL 的评测分享号，只是介绍各家手机挖矿项目，自身不是可参与的项目。）, @0xLuciferian（这是 Kaspa 社区个人 KOL 号，发布生态评论和价格观点，并代发稳定币众筹宣传，不是自有新项目官号。）, @EMPEROR158519（这是 TapeOut 生态的个人或社区成员号，仅宣传 Chipet 等第三方内容，并非项目官号，也没有新开盘。）, @xlaunchfun（$XLAUNCH 已发行并持续回购销毁，平台已上线运营多时，属于已上线项目，不满足极早期收录门槛。）, @xing8047（这是 TapeOut 社区个人号，发布日常吐槽和转发，没有项目官方身份，也没有可参与的新发行。）, @DongBnb（这是 Memecoin 交易者个人 KOL 号，内容为行情观点和信仰发言，没有官方项目，也没有新开盘。）, @0x_in4nn（这是 TapeOut 和 $BEM 生态的个人推广号，发布叙事性宣传内容，并非项目官方账号，也没有新的开盘或份额可参与。）, @MeteoraEco（这是成熟项目 Meteora 的生态号，也是已上线多年的大协议（2.99万条推、1.8万粉、2024年建号）；Shipmas 只是社区活动，不是新项目发行，已不属于极早期，因此不收录。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3568)：ufNext=1779, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
