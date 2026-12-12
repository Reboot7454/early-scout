# RESULT R2865

- 时间：2026-12-12 19:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 43.826 -> 43.672 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 916 -> 966 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=434, bytes=3015081)

## 新收录 (5 张)

- pawsdogeos｜PAWS｜@PAWSDogeOS｜台子/Meme｜focus:false｜links.x=https://x.com/PAWSDogeOS｜DogeOS 上极早期 meme 发射台，有独立官网与定位、仍在测试网可参与，属台子/Meme
- flyingtesla-bsc｜Flying Tesla｜@FlyingTesla_BSC｜打新｜focus:false｜links.x=https://x.com/FlyingTesla_BSC｜官号极早期，Zealy GTD 白名单 LIVE、前1000 Model 3 免费 mint，仍可参与。
- rune-fun｜RUNEFUN｜@Rune_FUN｜台子/Meme｜focus:false｜links.x=https://x.com/Rune_FUN｜BNB 链符文卡发射台，官号预告 coming soon、合约审计尾声、mint 时间将公布，仍可参与。
- hostpay-sol｜HOSTPAY｜@HOSTPAY_SOL｜台子/Meme｜focus:false｜links.x=https://x.com/HOSTPAY_SOL｜Solana launchpad 台子，官号预告 12/27 有 AstroBuddy 上线，极早期仍可参与
- elypayfun｜Elypay｜@elypayfun｜Elysium 生态｜focus:false｜links.x=https://x.com/elypayfun｜极早期官方号（tw=2/关注53/建号次日），官宣『ElyPay later today』即将上线，仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (29): @raikucom（Solana 区块共置执行基础设施，成熟项目非极早期打新，无 mint/预售可参与）, @RaikuCN（Raiku 中文社区运营号，非项目官号打新，无 mint 可参与）, @froshonmosh（代币已上线（Token is LIVE）、已发币，按规则不收）, @Hector001X（个人 NFT 玩家号，非项目官号，无打新主体）, @morenatiyahh（拉各斯模特/艺术家个人号，与打新无关）, @yaowenjiaozi_（KOL/社区管理个人号，非项目官号，无自有打新）, @galenlowkey（个人号谈高杠杆 perps 构想，无项目主体/官网/mint，非可参与早期标的）, @CalypsoMeme（Solana 上 $CALYPSO 已发币上线并有 DEX 报价，按规则不收）, @IMDK312（个人加密交易/研究员号，叫单为主，非项目官号可打新）, @BreathOfEstova（Pixel MMORPG 游戏已 Public Alpha 上线，属游戏类且非极早期打新。）, @interlinklabsas（$ITLG 已发币的老项目区域运营号，讲质押/安全警报，非极早期打新。）, @crypto_ninjas（新闻研究媒体号，属 CAS20 等资讯解读，规则明确不收。）, @playcambria（$RSGP 已发币上线的浏览器 MMO 老项目，Prelaunch 为运营活动非打新。）, @Dogepay_DRC20（$DPAY 为已发币 DRC-20 老项目，DogeOS 钱包等为既有产品迭代，非极早期打新。）, @BulwarkScore（Robinhood Chain 上的代币安全评分基础设施，且 $BULW 已发币并回购销毁，非极早期打新。）, @lakzonevn（第三方每日 mint 日历/Alpha 汇总 KOL 号，非项目官号。）, @rwaperp（已上线运营的 RWA 永续平台，进入 reduce-only 模式，非极早期打新。）, @NoosProtocol（NOOS 已发币并运行主网 emission/DEX/burn，属已上线成熟项目，非极早期打新）, @flarememecoins（Flare 生态行情/数据播报分析号，非打新项目本身）, @ZeroKnownHQ（Robinhood Chain 代币安全基础设施，已上线 API 且已有 $ZKN，属基础设施+已发币）, @MaHaDi71Dm（个人 KOL 号，每日播报 free mint/行情，非项目官号）, @OndoPerps（Ondo 旗下 perps 平台已上线可交易，成熟项目，非极早期打新）, @TheDiamondLiss（个人号，Collab Manager 转推为主，非项目官号）, @Firelightfi（Flare 上 DeFi 保险协议，产品已上线并有收益数据，非极早期打新）, @FlareDevHub（Flare 官方开发者/基础设施账号，非打新项目）, @AmbagaKassogue（个人 Kaspa 爱好者号，转推为主，非项目官号）, @FortySaidIt（Rainbet 赞助的赌博娱乐个人号，已成熟，无新项目预告，非官方打新号）, @zakk_okx（OKX Wallet/X Layer 团队员工个人号，非极早期项目官号，已成熟）, @STARKPerps（$STARKPERPS 代币已上线 DEX/STARKPAD 并公布 CA，已发币上线非早期，且为 perps 产品）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2866)：ufNext=966, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
