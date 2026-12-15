# RESULT R3007

- 时间：2026-12-15 18:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 16.252 -> 16.063 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1782 -> 1832 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=42 | keywordSentToDs=20 | nonKwSentToDs=8 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2809053)

## 新收录 (1 张)

- qubitfun｜QubitFun｜@qubitfun｜台子/Meme｜focus:false｜links.x=https://x.com/qubitfun｜官方号极早期，Season 1积分空投QUBIT进行中，可创建/交易Starknet meme代币。

## 观察 / 拒绝

- watch (4): @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布在 Bitcoin signet 上线 Tolly RGB v1.3，并推广 Bitcoin 原生代币发射台，仍可通过测试币参与，属极早期官号预告。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 由 @DogeOS 支持、DogeOS Chikyū 测试网上的代币发射台，官号仅 2 条推文并发布预告视频称已就绪，属极早期仍可参与，按发射台收录。）, @GIWA_by_Upbit（Upbit 官方 OP Stack L2，测试网（Karst 硬分叉）进行中但官号明确主网未启动、无代币或 mint 入口，暂列观察。）, @xlayer（官号0推文无简介，仅第三方WatchLink提及，无法确认官方与可参与性。）
- reject (23): @yubotHQ（AI 助手产品，非加密打新/发射台，无代币或 mint 线索。）, @0xpips_（个人号，无官号原创内容，非项目方。）, @nova_popstar（个人音乐人账号，pump.fun 代币为个人歌曲融资，非项目方打新。）, @havelaw11（韩语 KOL/交易员个人号，内容为行情与空投解读，非项目方。）, @adam__xyz（ghost 创始人个人号，内容为观点与个人动态，非打新项目官号。）, @valuedotmarket（0 推文、0 关注、无官网无简介，无任何可核实信息。）, @abitzamines（个人号推广 BloxBroker NFT mint，非项目官方账号。）, @explabsai（YC S26 AI 网关基础设施，非加密打新/发射台。）, @hammerminer（矿机硬件厂商，非打新/发射台，无代币发行。）, @goldenwhale2026（已上线运营的 meme 发射台，非极早期，且原生代币尚未部署。）, @vesuxyz（Starknet 上已主网上线的成熟借贷协议，非极早期、无打新或 mint 入口。）, @DiscoveryAlert（澳股矿业公告 AI 提醒订阅服务，属股票行情类，非加密项目打新。）, @crypto_ninjas（加密新闻媒体/KOL 资讯号，只做新闻解读，非项目官号，也不具备可参与的打新环节。）, @pantheonvaults（Solana 上创作者指数金库产品已上线运营 90+ 个金库，属成熟 DeFi 收益产品，非极早期打新，也非 Elysium 生态。）, @EkuboProtocol（Starknet 上老牌 AMM/DEX，已主网上线多年、2.3 万关注，非极早期打新项目。）, @trovesfi（Starknet 上已上线运行的 BTC 收益策略协议且曾发生攻击，属成熟项目，无打新窗口。）, @perptools（DEXTools 旗下永续 DEX，5.5 万关注、已上线多链，属成熟产品，非极早期打新。）, @Re7Labs（老牌DeFi金库/风险管理项目，非极早期打新，无新币或可参与额度。）, @Frogtoshi_（老NFT/艺术创作者个人号，非项目官方打新，且无新mint预告。）, @xing8047（个人KOL账号，非项目官号，推文以个人观点和拉群推广为主。）, @DX_VAI_（个人KOL/推广号，非TapeOut官方，内容为社群视频与返佣推广。）, @EMPEROR158519（个人分析师/社区KOL，非TapeOut官方，发布生态解读与视频。）, @HandlesLink（支付基础设施产品，已上线多链，非极早期代币打新/可参与额度。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3008)：ufNext=1832, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
