# RESULT R3695

- 时间：2026-12-30 07:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.491 -> 109.491 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1895 -> 1945 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=32 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3061269)

## 新收录 (3 张)

- crackeddev｜Inkuverse / inkulecat｜@CrackedDev｜打新｜focus:false｜links.x=https://x.com/CrackedDev｜Ink 链 Inkubator 上 @inkulecat 项目官号，自述 building on ink!，极早期仍在 giveaway 拉新，仍可参与。
- castellafun｜castella.fun｜@castellafun｜台子/Meme｜focus:false｜links.x=https://x.com/castellafun｜BNB Chain 上的 CAS20 发射台，官号极早期（334 粉 / 103 推，12-17 建号），上线 16h 仍属极早期可参与。
- zeccacash｜Zecca｜@zeccacash｜打新｜focus:false｜links.x=https://x.com/zeccacash｜极早期官号（tw=2、fwing=0），官号自述在 Zcash 上铸造、Solana 上交易并已发 $ZECCA 合约，属可参与的新币首发。

## 观察 / 拒绝

- watch (2): @Treggs6（个人号（Seedplex 创始人），内容为 Launch to Seed 观点与项目点评，非项目官号，暂不建卡。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期可编程发射台，官号明确 testnet 已开放、可创建与交易代币，仍可参与。）
- reject (29): @JosephineOriak_（个人 memecoin 交易/内容账号，无自有项目官号与开盘线索，仅市场评论与互相 shill。）, @cRs727（个人 NFT 艺术家号，仅推广自有 #1337Skulls 作品，非极早期打新项目官号。）, @ParkEarth67（浏览器 3D 多人游戏项目（游戏类按规则不收），仅口头称未来接入社区 memecoin，无代币与开盘。）, @jessexai_（AI/科技资讯大号，内容为机器人、模型安全等新闻，非项目官号亦无打新线索。）, @GeoApo13（个人 KOL，仅喊单 @peaq，非项目官号且无新盘可参与。）, @CryptoSupport7（Web3 营销与交易所上币代理服务号，非项目官号，无自有打新标的。）, @_joeharris（个人生活账号，推文为旅行与日常，无任何项目或打新内容。）, @iLLAdvRoruko（个人 KOL/holder 号，仅宣传 @normiesART Agent NFT 与会议，非新盘官号。）, @OnChainGm（已上线多链的 Web3 日常/水龙头聚合平台，属成熟基础设施，非极早期打新。）, @luciaprotocol（已进行 Season 1 空投与 Pre-TGE，TGE 定于 2027 Q1，属已发币/临近 TGE 项目，非极早期。）, @SlateAgent（已在 Elysium 通过 Montra 免费发射 $SLATE 并上线交易，属已发币项目，非极早期。）, @MeteoraEco（Meteora 生态官方账号，属成熟发射基础设施与生态资讯号，非极早期新项目。）, @ZeroScanNet（LayerZero Zero 链的第三方区块浏览器/数据号，属基础设施与数据媒体，非打新项目。）, @0xOBSlDlAN（个人加密/AI 市场情报与宏观资讯号，非项目官号，无 mint 或参与入口。）, @BoomBotsOnSui（Sui 上已上线运营的游戏/NFT 项目（$BOOM 已流通、Creator Studio 上线），属游戏类且已发币，不收。）, @agora_（日文个人生活吐槽号，0 关注、无任何加密项目或打新内容。）, @dogdamassa（$DOG 相关已上线老项目，官号仅 1 条原创、多为转推，无新发行可参与。）, @ianai_lab（$DOG 日更内容与 BTC/Runes 科普的 KOL 号，非项目官号且代币已上线。）, @TangoTango（全部为转推的 $DOG 喊单个人号，无原创预告与可参与项目。）, @Jova_Beta（$DOG 推广型个人号，代币已上线，无任何早期打新信号。）, @BMCryptoSwe（Ordinals/Runes 数据追踪媒体号，非项目方，也无早期发行。）, @etherfuse（已运营多年的 RWA 稳定债券公司，产品已上线墨西哥虚拟账户，非极早期发射。）, @Jiajia_OKX（OKX 官方社区大使个人内容号，做视频科普与抽奖，无独立项目可参与。）, @ALGO_BRO（Algorand 生态喊单 KOL 号，$ALGO 早已上线，无早期发行窗口。）, @UNDERLIFEweb3（极早期但属游戏项目，按规则游戏不收；虽有 500 个免费角色 whitelist，仍不建卡。）, @Numpayapp（跨境支付应用已上线，$NUM 已流通并回购销毁、开启手续费，属已发币上线项目，非极早期可参与机会。）, @AstraCoreGlobal（已上线多链钱包/DEX 产品，仅推广他人项目打新（Call Dog 白名单、$CA），非自身极早期项目。）, @cryptolution101（个人 YouTuber/KOL 新闻数据号，播报 $DOG、Runes 与行情，无自身可参与打新或预售。）, @RWAFoundation_（内容为 RWA 行业数据、科普与 2027 计划，无代币/预售/白名单，非极早期可参与项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3696)：ufNext=1945, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
