# RESULT R3565

- 时间：2026-12-27 13:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 125（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 113.034 -> 113.032 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1629 -> 1679 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=21 nonNft=20 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=34)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2977876)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的模块化发币发射台，官号宣布测试网全面开放、可立即创建并交易代币，属极早期且仍可参与。）
- reject (24): @VanishNetwork_（$VANISH 已发币上线并开放 launchpad，属已上线项目，非极早期。）, @INKYETH（已发布CA并上线交易，属已发币项目。）, @ScannyCash（已发币并持续喊单，属已上线meme/个人号。）, @Demosthenes555（个人号/KOL，非项目官号，且为老账号。）, @its_pickletime（博彩直播/个人号，非打新项目。）, @ultrapara（$SIPHON 已发CA上线交易，属已发币项目。）, @FabriqTrade（Solana LP工具/基础设施，非打新发射台。）, @playlootmine（游戏项目，按规则游戏不收。）, @BaseChain（老账号艺术/Ordinals收藏号，非打新项目。）, @playheistcity（游戏项目，按规则游戏不收。）, @silicon_exch（AI 算力资产化叙事型基础设施号，仅发观点与科普，未见任何发币、mint 或可参与的早期入场环节。）, @loaddotgame（游戏项目（load.game），官号仅两条预热，且游戏类不在收录范围。）, @RadarDexHQ（多链代币安全扫描工具，自述 no token / no CA，属工具型基础设施，无发行与打新动作。）, @ANetworkLLC（自建 L1 与挖矿 App 已长期运行、$ANET/wANET 已在交易，属已上线项目，本轮仅为钱包升级预告。）, @miningunivers3（个人/KOL 型矿机项目测评号，只转述第三方项目，自身无发行，非打新标的。）, @xiaozhanyangx（TapeOut 生态个人开发者号，发的是已上线的自研工具 TapePing，非项目方早期发行。）, @MeteoraEco（Meteora 生态官方大型成熟账号，做活动与生态推广，非极早期新项目。）, @TapeAfeng（TapeOut 生态个人布道者账号，发的是社区项目解读与个人长文，非项目官号。）, @ShihabFahim765（个人 TapeOut 建设者账号，自建开源小工具并求电路资源，非项目方早期发行。）, @misaENFP（OKX 品牌经理个人 KOL 号，内容为职场、生活及 AI 闲聊，非项目官号且无打新标的）, @Angelzw_Btc（个人开发者号，TapeTank 为 TapeOut 生态小游戏，游戏类与个人号均不在收录范围）, @EMPEROR158519（TapeOut 社区成员/分析师个人号，仅转推与评论，无自有项目官号）, @xing8047（个人 KOL 号，原创极少且内容为生活闲聊，无项目或预告）, @0x_in4nn（TapeOut 社区布道者个人号，宣传 TapeGame 等他人项目，非项目自身官号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3566)：ufNext=1679, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
