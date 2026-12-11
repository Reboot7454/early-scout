# RESULT R2819

- 时间：2026-12-11 19:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 12.563 -> 12.403 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1733 -> 1783 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3203861)

## 新收录 (5 张)

- seekeroracleapp｜Seeker Oracle｜@SeekerOracleApp｜打新｜focus:false｜links.x=https://x.com/SeekerOracleApp｜官号明示 Season 2 快照即将开启、每日可免费领取 ORAX，仍可参与且属早期。
- launchsafesol｜LaunchSafe｜@LaunchSafesol｜台子/Meme｜focus:false｜links.x=https://x.com/LaunchSafesol｜Solana 迷因发射台官号，devnet 测试中、持币奖励机制，极早期仍可跟进参与。
- swhale-kas｜Silver Whale ($SWHALE)｜@SWhale_Kas｜台子/Meme｜focus:false｜links.x=https://x.com/SWhale_Kas｜Kaspa KCC20 文化币官号，联合曲线仅约 49% 未毕业，属早期仍可参与。
- aivon-network｜Aivon Network｜@Aivon_Network｜挖矿｜focus:false｜links.x=https://x.com/Aivon_Network｜官号仅 5 条推、今日官宣全球启动且测试网挖矿与邀请奖励正可参与，符合极早期官号收录。
- bobbookofblob｜Book of Blob｜@BOBBookofblob｜Elysium 生态｜focus:false｜links.x=https://x.com/BOBBookofblob｜官号 12-11 当天新建、仅 5 条原创，即公布 $BOB 合约与 AscendLaunch/pump.fun 购买链接，属 Elysium 极早期仍可参与标的。

## 观察 / 拒绝

- watch (2): @DuneFennec（账号零推文、无简介无官网，无任何官号预告或可参与入口，仅留观察。）, @DeVinci__Bot（本质是喊单/扫描 bot，自建 launchpad 仍停留 testnet 未开放参与，暂列观察。）
- reject (27): @qwerky8888（个人KOL账号，仅分享挖矿与截图，无项目官号预告或可参与打新信息。）, @MuseByMonday（艺术家个人号，发布Pharos概念图，非项目官方推特，无mint或上线预告。）, @petertherock（个人数据分析师账号，内容为Monad链上数据与研究，无项目打新预告。）, @carolinwend（个人创始人账号推广Pantessa，项目官号为@askpantessa，且无本轮新上线或mint预告。）, @dawidsnyders（Kamino团队成员个人号，项目已上线且非极早期，内容为转推与产品说明。）, @parkonchain（个人账号，讨论链上数据与工具，非项目官方推特，无打新预告。）, @0xbenito_（个人账号，分享行业观点与推荐链接，非项目官方推特，无打新预告。）, @kartojal（Polymarket开发者个人号，讨论AI与硬件，非项目打新官号。）, @nick_pennie（Helius联合创始人个人号，Helius为Solana基础设施且成熟，非极早期打新项目。）, @0xSehaj（Veranta创始人个人号，项目已发币并有费用收入，非极早期，也非项目官号。）, @Dogepay_DRC20（DRC-20 代币与交易市场早已上线多轮迭代，属成熟老项目，非极早期新盘。）, @FireblocksHQ（机构级托管基础设施巨头，非极早期项目，无任何 mint 或预售入口。）, @crypto_ninjas（新闻资讯媒体号，只做 CAS20 等标准解读，非发行方。）, @flarememecoins（独立行情与安全核查分析号，无自有发行与 mint，不属打新项目。）, @BitcoinPuppets（2022 年老牌 BTC NFT 社区号，无新 mint 或预售，仅发布艺术内容。）, @NoosProtocol（已发币上线并调整主网排放、撤出 DEX 流动性，非极早期项目。）, @newonpolsia（AI 建站平台的用户公告号，无代币、无铸造或白名单入口，非打新项目。）, @lakzonevn（第三方 NFT 铸造日历与 KOL 群，属聚合媒体号而非项目官号。）, @Qsantabald（Starknet 上的 $QSANTA meme 币已发币上线并长期挂 CA，不符合极早期未开盘。）, @medialane_io（Starknet 上的 NFT 平台已上线运营一年余，无新的早期发行可参与。）, @Rocky_exchange（Canton 上交易与钱包产品已上线运营，无早期发行或白名单窗口。）, @Frogtoshi_（Bitcoin Frogs 创建者个人号，项目早已成熟，无新发行。）, @Firelightfi（Flare 上的链上保险/收益产品已于 10 月上线，非极早期发行阶段。）, @ConnorSullie（Firelight CSO 个人号，非项目发行官号，无参与入口。）, @DX_VAI_（个人 KOL 账号，仅转发推广 TapeOut/$BEM，并非项目官号，没有自身可参与的早期发行。）, @ZORI4354（Normies 已上线 NFT 的 Agent 叙事号，描述已有 Pixel Market 手续费与对战，没有新的 mint 或参与入口。）, @SKY_UPz（游戏内容创作者账号，发 GTA6/红色沙漠资讯，与加密打新无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2820)：ufNext=1783, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
