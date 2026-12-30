# RESULT R3697

- 时间：2026-12-30 08:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.468 -> 109.468 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1995 -> 2045 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3061581)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号显示 pre-TGE 空投 Season 1 进行中、TGE 定于 2027 Q1，仍可参与且处极早期。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上可编程代币发射台，测试网已开放可创建与交易代币，属极早期发射台。）
- reject (32): @JosephineOriak_（个人 memecoin 交易与内容创作 KOL，无自营打新项目，非项目官号。）, @cRs727（个人 NFT 藏家/艺术号，仅转发评论 #1337Skulls 等他人项目，非项目官号。）, @ParkEarth67（官网明确为浏览器 3D 多人社交游戏，属游戏类不收；仅提到未来社区 memecoin。）, @yardworktown（pump.fun 代币已孵化上线并已付费 Dexscreener，属已发币上线，不是未开盘打新。）, @TakesideDotFun（$TAKESIDE 已上线并完成 DEX 付费、dev 锁仓，且为竞猜博彩玩法，已发币上线不收。）, @PlayMintXYZ（多人游戏发行平台，其 Solana 代币六天前已上线交易，属游戏平台且已发币上线。）, @GeoApo13（个人 KOL 账号，仅在推文中点评 @peaq，非项目官号、无发行或参与入口。）, @CryptoSupport7（营销/融资/上币代理服务号，非打新项目官方账号。）, @_joeharris（个人生活账号，时间线内容与加密项目无关，无打新信息。）, @iLLAdvRoruko（个人 KOL 持有并推广 @normiesART，非项目官号，且该 NFT 已发行。）, @Alpha_scanners（已上线的付费制链上数据/聪明钱追踪平台（App+订阅），既非新项目也未处于极早期。）, @Treggs6（个人 KOL/从业者账号（Seedplex_io、Launch to Seed 评论），非项目官号。）, @OnChainGm（第三方任务/水龙头/跨链聚合平台，已上线多链，非极早期新项目。）, @ANetworkLLC（手机挖矿型 Layer1 已运行约 8 个月并已有 wANET 流通，属既有项目而非极早期。）, @CocoroShibaCoin（four.meme 上已发币上线并正在推广购买链接的 meme，非极早期。）, @SlateAgent（$SLATE 已通过 Montra 免费发射并在 Montra Markets 上线交易，属已发币。）, @ZeroScanNet（第三方社区区块浏览器/数据面板，非项目官方，也不存在打新或额度。）, @0xOBSlDlAN（个人行情/宏观资讯 KOL 账号，无自有项目与可参与额度。）, @AmericanpulseQ（美国政治新闻聚合号，与加密打新无关，仅拼接政治爆料内容。）, @dogdamassa（$DOG 持币社区/老盘宣发号，几乎全转推，无早期可参与入口。）, @ianai_lab（$DOG 内容型 KOL，日更行情与科普，非项目官号无打新动作。）, @TangoTango（零原创全转推的 $DOG 个人喊单号，无项目官号属性。）, @Jova_Beta（$DOG 个人极致喊单号，全部推文围绕已发币资产，无新发射。）, @BMCryptoSwe（比特币数据/资讯账号，追踪 $DOG 持币与交易数，非项目官号。）, @etherfuse（已运营多年的 RWA 稳定债发行方，产品已上线墨西哥，非极早期可打新。）, @Jiajia_OKX（OKX 社区大使个人内容号，做视频与直播抽奖，非项目官号。）, @agora_（日语个人闲聊/动漫吐槽号，0 关注，与加密完全无关。）, @ALGO_BRO（Algorand 生态个人喊单号，74K 推文全为 $ALGO 复读，非项目官号。）, @AstraCoreGlobal（该账号是 2023 年创建的多链钱包/DEX 项目，其官号已在推广自家产品上线，并引流第三方 Call Dog 白名单；它并非极早期仍可参与的新项目，且本轮未见自身新开盘预告。）, @cryptolution101（这是个人 YouTuber 与链上数据 KOL 账号，发布 Runes/$DOG 行情与新闻，并非项目自己的官方推特，也未提供任何可参与的极早期发行。）, @RWAFoundation_（该账号是数据科普与叙事型 RWA 媒体号，推文均为各链 RWA 市值与钱包数统计及“2027 继续科普”计划，没有自身产品或发行，也不是极早期可参与项目。）, @bitcoin2themars（这是个人 KOL 账号（火星人Ryan），推文为昆哥早报、BEM/TapeOut 相关日常及“十年之约”誓言，并非项目自己的官方推特，且没有可参与的早期 mint 或开盘。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3698)：ufNext=2045, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
