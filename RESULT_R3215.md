# RESULT R3215

- 时间：2026-12-20 02:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 127.724 -> 127.566 | spendUsdEst≈0.1440
- smartFollow: {"calls": 17, "newHits": 7, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2831 -> 2881 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2945374)

## 新收录 (4 张)

- novagangst｜NOVA GANGSTER｜@novagangst｜台子/Meme｜focus:false｜links.x=https://x.com/novagangst｜建号仅 2 天的极早期官号，官号自图宣告 NOVA GANGSTER 集结并@多位打狗 KOL 与 gmgn，仍可早期参与。
- muchl33t｜l33t / Only meme（onlydotmeme）｜@muchl33t｜台子/Meme｜focus:false｜links.x=https://x.com/muchl33t｜onlydotmeme 发射台与 fomies NFT 的创始人官号，正招募合作向蓝筹 NFT 持有者免费 mint，仍在早期可参与。
- degenx-lp｜DegenX Launchpad｜@DegenX_LP｜台子/Meme｜focus:false｜links.x=https://x.com/DegenX_LP｜Solana 公平发射台，主网刚于 12-19 上线、官号极早期且免费发币仍可参与。
- felyprotocol｜Fely｜@FelyProtocol｜台子/Meme｜focus:false｜links.x=https://x.com/FelyProtocol｜极早期官方推特（tw=18）、官网已上线，Phase 0 开放 $5-250 跨链转账，可实际参与，按 LayerZero 生态桥类收录。

## 观察 / 拒绝

- watch (5): @SUCKRPUNCHD（自称性质不明，推文全是第三方口吻推广 @CorruptedPunks 与 @CC0PEHARDER，未见官方确认或自有 mint。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期一键发币发射台，官号自建官网与 TG 社区已开放、仍可参与，属极早期台子收录。）, @jpegmarketcg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（仅 3 条推文）且产品已上线，可一句话 AI 生成并发射 NFT 集合，属仍可参与的极早期 NFT 发射台。）, @spockwoz（为 Elysium 构建 DeFi 智能体群 Corpus，属基础设施工具，暂无具体 mint 或明确参与窗口。）, @BLOOPhq（官方推特仍在更新，官网与链上活动可参与，但 $Bloop 已发币上线，不属极早期新一轮，暂列观察。）
- reject (25): @Voice1258383（个人短线交易日记号，只见亏损吐槽与实盘照片/视频，非任何项目官号。）, @DeGuLa5（个人打狗交易 KOL，推文为行情吐槽与捐赠事件评论，非项目官号。）, @Jizhang00（个人实盘挑战日记号，无项目官号属性与任何开盘预告。）, @0xdeathx（个人影评与 BTC 涨跌观点号，与打新、发射台无关。）, @bokaiixu（个人 memecoin 实盘主播，推文为收益复盘、直播与 gmgn 邀请码。）, @jakaria_OG（NFT 视频解说/评测创作者（Mod 与大使），非所评项目的官号。）, @SnsorXbt（个人 KOL/合作经理号，推文为白单抽奖与他人项目推广，无自有项目。）, @parano1d_chain（后量子签名less PoW L1 已上线数月、$NOID 已上多家交易所并运行代币/NFT/发射台，不属极早期新盘。）, @perptools（DEXTools 官方永续 DEX，已长期运营并进入 Season 2 积分活动，非极早期打新项目。）, @MEFOlabs_（NFT 集合已在 Magic Eden 流通交易，MEFOSPIN 属积分抽奖玩法而非新 mint，不属极早期。）, @Sei（账号自称『Not Crypto related』且几乎只转推，与 Sei 公链无关的个人号。）, @ohalo（农业生物科技公司（杏仁/草莓育种），与加密打新无关。）, @nairaprop（尼日利亚 CFD/合成品自营交易公司，圣诞折扣与交易赛，与加密一级发行无关。）, @PrimalsNFTx（Solana NFT 项目已上线并有二级市场与质押，属老项目非极早期打新）, @Nuddies_（Solana NFT 老项目，已发币上线，非极早期）, @DecentricNFT（Solana NFT 已上线并有地板价与二级交易，非极早期）, @BattleBrosClub（NFT 项目已上线，Skrinchmas mint 为既有系列活动，非极早期新项目）, @ThePandarianz（Solana NFT 老项目，已上线，非极早期）, @SoftSyncAI（AI CRM 软件产品，非加密打新项目）, @axcess_finance（链上信贷基础设施，已上线并有 DeFiLlama 数据，非极早期打新）, @Jasmine70970（个人 KOL 号，讨论 $WKC 争议，非项目官号）, @xing8047（个人号推广 Tape 游戏，非项目官号，且游戏类不收）, @yoi_doge（个人号宣传 DogeOS 生态，非项目官号，无 mint 预告）, @speeddialtv（科技新闻播客媒体号，推文仅为赞助访谈视频，与加密打新、开盘无关。）, @EMPEROR158519（个人成员/KOL 号（自称 TapeOut 社区 Duke），仅转发推广 TapeOut Builder Camp，非项目官方推特。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3216)：ufNext=2881, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
