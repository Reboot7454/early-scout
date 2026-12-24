# RESULT R3443

- 时间：2026-12-24 23:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.097 -> 115.088 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1763 -> 1813 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=419, bytes=2979269)

## 新收录 (4 张)

- hushmic｜INKIES (Hushmic)｜@Hushmic｜打新｜focus:false｜links.x=https://x.com/Hushmic｜官号自有 INKIES（4096 全链上 NFT）免费白名单 mint 正在开放、明日 23:30 CST 截止，另有 GIWA 测试网 mint→主网白名单，仍可参与，符合极早期官号预告收录。
- inkswapio｜InkSwap｜@inkswapio｜打新｜focus:false｜links.x=https://x.com/inkswapio｜Ink 链原生 DEX 官号（131 粉、34 推、4 fwing），尚未发币，近期连发预告（Manifesting / We made it happen / 征求下一步开发方向），属极早期仍可参与。
- dotstoreio｜dotstore｜@dotstoreio｜打新｜focus:false｜links.x=https://x.com/dotstoreio｜官号极早期（fol 39/fwing 2），自称 store & launchpad 且官方明示 12-28 前提交仍可参与（4 days to go），符合两条收录门槛。
- badgerrgb｜Honey Badger ($BADGER)｜@BadgerRGB｜打新｜focus:false｜links.x=https://x.com/BadgerRGB｜项目官方推特 @BadgerRGB 明确宣布拿下 @RGBHorse 的 DarkHorse 创世发射位，下一步是 Fair Overflow 预售（硬顶 0.15 BTC、50% 公平预售、超额退款、发射价等于预售价），目前仍可参与。

## 观察 / 拒绝

- watch (1): @SharksOfInk（官号 0 推文、12-24 新建、仅 2 粉，除简介「Five onchain baskets, one weekly arena」外无任何预告或可参与信号，列观察。）
- reject (29): @0ctochan（个人号（Kraken 品牌大使），发帖均为个人日常与 @satsumask 互动，非项目官方打新账号。）, @BlotWTF（已发币上线（$BLOT 合约公开、BLP 质押挖矿运行中），时间线无原创推文，非极早期可参与。）, @TheWaveaArt（个人艺术家号，RhNarks 合集已在 OpenSea 上线且炒作已有一段时间，属已发项目而非极早期新盘。）, @GerardGamba（个人 KOL 号，发帖为对 Solana 已上线 pump 代币的喊单与游戏行业评论，非项目官方账号。）, @Jackisnotinabox（个人号（@nadoHQ / @purpstrade / @inkonchain 成员），内容为行情闲聊与玩测试网，非项目官方打新账号。）, @stehendie（个人交易员晒单号（「Bagworker」），讨论已上线 Solana 代币与收益，无项目官号身份与任何新盘预告。）, @ethenaintra（个人中文矿工号，分享 BNT 已上线 PoW 币的产出与算力数据，非项目官方账号，也无早期可参与发行。）, @Poly_Perps（Polymarket 官方衍生品产品已上线运营（perp 交易、交易赛），非极早期打新。）, @clanker_world（Clanker 已运行超 150 万代币发行的成熟发币台，非极早期。）, @DogiDrc20（$DOGI 为 2023 年已公平铸造完成的 DRC20 老币，非极早期。）, @zodl_app（Zcash 官方团队出品的成熟钱包应用，属基础设施非打新。）, @QFEX（24/7 股票永续交易所已正式运营并有返佣计划，非极早期。）, @extendedapp（$XTEN 空投已发放并进入回购销毁阶段，打新窗口已过。）, @popdex_（Perp DEX 已正式运营并有交易赛、大使计划，非极早期。）, @kaepora（密码学研究者个人号，非项目官方打新号。）, @mintmeproject（2018 年起运营的交易所/发币平台，属老项目。）, @commonwarexyz（开源性密码学/共识基础设施库，无代币发行与参与入口。）, @Dialectic_Group（机构研究号，DeFi Bench/代币化股票已上线运营，非极早期打新项目，无 mint/预售可参与。）, @hryhorii77（个人号，自述建设 @afterbookapp（Base 代币化股票），无独立项目官号外观与打新参与窗口。）, @PairSync（配对交易数据 API/AI 数据服务，不是代币发行或可参与的早期打新事件。）, @RGBMap_（RGB 资产开放数据/注册协议，属基础设施且内容为知识科普，无 mint、预售或可参与窗口。）, @kaleidoswap（已上线产品（Extension 1.0 已在 Chrome 商店开源发布），非极早期、无代币或预售可参与。）, @Blockcastcc（加密新闻媒体号（2018 年起），非项目官号，无可参与的早期发行。）, @Cokobar（伦敦/尼日利亚活动演出推广号，与加密打新无关。）, @surfcardano（Cardano 借贷协议已上线且代币 SURF 已在流通，V2 仅在开发/测试阶段，无公开参与入口。）, @EMPEROR158519（个人号（自称 Crypto Analyst），内容为 TapeOut 社区感想与转推，非项目官号且无发行参与。）, @notveloxcity（该账号是个人账号，置顶 Bio 写着「my deploy」并附 Solana 钱包，属于自行发币拉盘，不是项目官号，也没有官网或可参与的发射安排。）, @GeeezerF（该账号是 Solana 老玩家的个人 KOL 号，内容为 NFT 寻宝活动讨论，未发布任何自有项目 mint 或预售，也不是官号。）, @Avimanyutwt（该账号是自称 founder 的个人号，主要吹 AI 模型并推广 @dotstoreio 应用商店或应用目录，并非加密代币发射台或可参与的打新发射。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3444)：ufNext=1813, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
