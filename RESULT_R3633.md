# RESULT R3633

- 时间：2026-12-28 23:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.335 -> 111.323 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1912 -> 1962 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) err (IncompleteRead(0 bytes read)) -> fallback json_object ; flash(json_object) err (<urlopen error [WinError 10061] 由于目标计算机积极拒绝，无法连接。>) ; deepseek-chat failover ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3045595)

## 新收录 (5 张)

- purplepepeink｜Purple Pepe｜@PurplePepeink_｜台子/Meme｜focus:false｜links.x=https://x.com/PurplePepeink_｜Ink 链上极早期 meme 官号，粉丝极少且已发预告视频/图片，仍可参与。
- superqurve｜QURVE｜@SUPERQURVE｜打新｜focus:false｜links.x=https://x.com/SUPERQURVE｜X Layer 上抗量子双盘交易协议，官号已预告并上线，属极早期可参与项目。
- diggers-ink｜DEEP DIGGERS｜@DIGGERS_INK｜打新｜focus:false｜links.x=https://x.com/DIGGERS_INK｜Ink 链 NFT 项目，官号确认 4:00 PM UTC 开盘，属极早期可参与。
- onchainusers｜Onchain Users｜@onchainUsers｜打新｜focus:false｜links.x=https://x.com/onchainUsers｜以太坊全链上 CC0 NFT，官号确认 1 月 2 日 OpenSea mint，仍可申请 WL。
- mekulaunch｜MEKU｜@mekulaunch｜台子/Meme｜focus:false｜links.x=https://x.com/mekulaunch｜X Layer极早期发射台官号，$MEKU已上线且开放Open Launch，仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，测试网已开放可参与，官号持续发布功能预告）
- reject (28): @Book_of_Ink（Ink 链叙事/内容号，已发币 $BOOK，非打新发射项目。）, @ashmarkxyz（浏览器 RPG 游戏项目，按规则游戏类不收。）, @Jookiaus（个人号，做数据买卖社群，非项目官号。）, @BerkeleyRL（AI 研究机构账号，非加密打新项目。）, @ganjathang（个人号，虽在构建 perpupfun 但为个人账号，非项目官号。）, @Lotion_joe（个人 KOL 号，行情评论为主，非项目官号。）, @Oringold_（个人KOL号，只做CAS20叙事解读与行情点评，非项目官号）, @HODLonAnubis（$HODL已上线并上CoinGecko，属已发币老项目）, @ethnimbus（以太坊客户端基础设施团队，非打新项目）, @AstraCoreGlobal（已运营的钱包产品，仅推广他人代币，非极早期新发行）, @Anubis_Labs（Anubis生态孵化器/资本机构，非极早期可参与发行）, @Rocket_Swap_（已运营的DEX产品，非极早期新发行）, @OKXScreener（X Layer行情浏览器工具，非打新发行项目）, @xLayerSI（发射台已发币$XLSI并上线，属已发币项目）, @D2_Finance（已运营多年的链上衍生品基金，非极早期发行）, @Blockcastcc（2018 年运营至今的加密新闻媒体号，纯快讯搬运，无任何项目实体或参与动作）, @_itzsammy（个人号，近 20 条原创只有政经吐槽，无任何项目或发行线索）, @bitcoin2themars（个人 KOL 号，发观点文与 X Layer 生态评论，本身非项目官号）, @maksimmoon（个人 Doge 玩家号，其 DOGE MOON 为已上线的小游戏，按规则游戏不收且非新发行）, @x24seven（自述非官方的 X Layer 资讯/数据整理号，属媒体型账号，非项目方）, @Artemis_XBT（已上线隐私交易产品 unseen 的推广/成员号（自述已破 2000 万私人成交量），无新币发行或预售动作）, @pluto3003（Ordinals 个人研究/喊单号，$BTTY 为既有资产，仅做社区叙事推广）, @gmharryyy（个人号，主要发维权与行业评论；AlephTape 已部署上线且为黑客松作品，非打新标的）, @tenitoka_eth（个人研究/分析师号，只做解锁与代币经济数据拆解，非项目官号且无参与入口）, @ShadooowOnX（内容剪辑类 KOL 号，挂 pump.fun 邀请链接，无自有项目或发行）, @Leandro99613768（个人号，仅转推为主，无项目官号与可参与打新动作。）, @EMPEROR158519（个人KOL号，内容为TapeOut生态创意提案，非项目官号。）, @Ingalandia（个人KOL号，内容为Starknet科普评论，非项目官号。）
- 404/失效 (3): @https, @The, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3634)：ufNext=1962, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
