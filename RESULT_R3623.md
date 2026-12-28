# RESULT R3623

- 时间：2026-12-28 18:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 111.668 -> 111.66 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1412 -> 1462 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=33 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3043245)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态官方号，粉丝仅 64 极早期，Chikyū 测试网已全面开放可创建交易代币，仍可参与）
- reject (30): @leverage_layer（已发币并上线杠杆交易，属已上线项目非极早期）, @sterlingaixyz（RWA 收益层已上线并运行积分计划，非极早期打新）, @Onchainhuntz（NFT 收藏/alpha 聚合号，非项目官号且非打新发射）, @Glen_Ignix（个人号，非项目官号，无打新发射）, @SahalElmi_（AI 基础设施个人号，非加密打新项目）, @perpimons（已发币 $PERPI 并上线交易，非极早期）, @mountkoya_（影视资源分享号，与加密打新无关）, @nicholasjgannon（AI 研究个人号，非加密打新项目）, @0xRajeev（安全研究员个人号，非打新项目）, @tD_0101（链上分析个人号，非项目官号）, @Oringold_（个人中文 MEME 博主，仅转发 CAS20 代币合约地址做喊单式解读，非项目官号）, @ethnimbus（以太坊客户端老牌基础设施团队，2019 年至今，发布客户端版本更新，非打新）, @extendedapp（已上线 Perp DEX 且 XTEN 代币已空投并销毁，属已发币成熟项目）, @sakirudeen01（个人建设者账号，日常互动与转发为主，无项目官方预告）, @ahmcryptopriest（个人加密/时政评论号，内容为新闻闲聊，无项目官方预告）, @cbspears（媒体人个人号，做 Bitcoin Runes 日历小工具，非代币发行项目官号）, @mobilerun_ai（移动 AI Agent 云基础设施，属基础设施类且无任何代币/mint 线索）, @D2_Finance（2023 年即上线的链上多策略衍生品基金，成熟产品无新发售）, @rintxx（个人时政/成长类账号，无加密项目或发行线索）, @_itzsammy（个人吐槽号，无项目、无打新线索）, @EMPEROR158519（个人KOL，仅讨论TapeOut生态，非项目官号）, @maksimmoon（个人Doge爱好者号，DOGE MOON已上线，非极早期新项目）, @ShadooowOnX（内容剪辑/媒体号，非项目官号）, @BTCTerminal_（BTC浏览器工具已上线，属基础设施非打新）, @xing8047（个人情绪吐槽号，无项目线索）, @zakk_okx（OKX官方高管号，非极早期项目）, @0x_in4nn（个人KOL，仅推广TapeOut/$BEM，非项目官号）, @SkewTrade（交易产品已上线运营，非极早期打新）, @tenitoka_eth（个人研究/分析号，非项目官号）, @Ingalandia（个人KOL号，仅转发/评论Starknet L1与宏观内容，无任何官方打新/mint/预售预告，且账号2013年老号非极早期项目。）
- 404/失效 (2): @https, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3624)：ufNext=1462, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
