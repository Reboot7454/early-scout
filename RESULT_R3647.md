# RESULT R3647

- 时间：2026-12-29 06:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.738 -> 110.73 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2612 -> 2662 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3050210)

## 新收录 (4 张)

- apecollectivex｜The Ape Collective｜@ApeCollectiveX｜打新｜focus:false｜links.x=https://x.com/ApeCollectiveX｜官号多次预告 1 月下旬在 OpenSea 开启 mint，项目极早期（关注 309），目前仍可参与，符合新门槛：无具体钟点也收录。
- wrinkle-fun｜Wrinkle｜@Wrinkle_fun｜打新｜focus:false｜links.x=https://x.com/Wrinkle_fun｜极早期账号（2026-12-28 创建，34 关注）的官方推特号宣布：@inkonchain 上 888 个可玩 NFT 的 mint 正在进行中，仍可参与。
- orbitlaunchsol｜Orbit｜@orbitlaunchsol｜台子/Meme｜focus:false｜links.x=https://x.com/orbitlaunchsol｜Orbit 是 Solana 上极早期（12-27 创建、仅有 4 条推文）的游戏发行台，官方推特号已宣布 $ORBIT 和游戏库上线，并已上架 31 款游戏，目前仍可参与发布。
- ratify-pad｜Ratify｜@ratify_pad｜台子/Meme｜focus:false｜links.x=https://x.com/ratify_pad｜该账号是 12-28 新建的 X Layer 抗量子发射台官号，已由官号亲自发出首发介绍（ML-DSA-65 签名锁定发行条款）；项目处于极早期且仍可参与，因此按发射台门槛收录。

## 观察 / 拒绝

- watch (5): @renaissCLTB（项目官方号预告与 @Stoxesfun 开启新篇章，但无时间与参与方式，且协议本体已上线运营，暂列观察。）, @FuelTheFireRH（账号有 1 关注和 0 推文，只有简介（bio）写了 Free Mint，没有官网、图片或视频，也没有任何官方预告可供核验，因此暂时无法收录。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: PAWUP 是 DogeOS 上极早期的发射台（社区 63 关注、约 90 条推文），testnet 已经全面开放，可以创建和交易，目前仍可参与。）, @HumanBehindArt（账号于 2026-12-23 新建、仅 2 个 followed_by（互关），有独立官网，但没有任何推文或官号预告，因此放入观察。）, @inkbitsv4（该账号于 2026-12-27 新建、仅 19 个粉丝，标注 Ink 链 onchain collectibles v4，但零推文、无官网、无预告，因此只能列入观察。）
- reject (25): @mimcoinbtc（项目官号但 $MIM 早已发币上线流通，最新内容只是 Ink 上的视频/teaser 预告，无新发行或参与窗口。）, @Aki_DesRois（AI 动漫跨界短片内容创作者，与加密项目、代币发行无关。）, @Big_Wealthz（KOL/推广号，内容为免费试用与返佣注册链接，无自有项目或发行。）, @Odogwu（个人 KOL/内容号，仅推广第三方研究工具 NOAH Scout，无自有项目官号属性。）, @lilbro（个人 degen 账号，只对 Pumpfun/JellyJelly 等做碎片评论，无项目官方属性与发行事件。）, @RamzRiyadh（个人研究/交易 KOL 号，输出 Base、AI 推理与 x402 长线程，不是任何项目官方号。）, @Sumitboy_007（个人开发号，$COURT（Internet Court Room）已发币上线并公开 CA，属上线后刷链，不是极早期机会。）, @SaiyanCryptoZ（个人交易/喊单号，点评 $VVV、$JTVO 等已上线代币，无自有项目或发行。）, @Kvothe_Web3（个人开发者号，主体是 Solana 执行引擎基础设施 @RattleSnake_sol，$RattleSnake 已流通，The Den 属其上币台而非新打新。）, @Oringold_（这是个人 MEME KOL 账号，只发布 CAS20 科普和叙事解读，并不是项目官号，也不存在可以参与的发行。）, @HODLonAnubis（$HODL 已在 OFTFUN 发币，并上线 CoinGecko，属于已上线运行项目，不符合极早期门槛。）, @AstraCoreGlobal（AstraCore 是已经上线运营的钱包或 DEX 基础设施（2023 年创建，800K 用户），不是可参与的极早期首发项目。）, @yakkamon_game（这是游戏项目，已经进行了多轮 early access 和第三波，并上线电视曝光，不属于打新或挖矿类的极早期项目。）, @Anubis_Labs（Anubis Labs 是生态孵化器或资本引擎，推文以建设者感悟和生态科普为主，没有可以参与的发行，也不是极早期打新项目。）, @Rocket_Swap_（已在运营的 on-chain swap DEX，推文都是功能宣传与社区问答，没有新发行或可参与窗口，属于基础设施。）, @RonkeOnRon（账号简介中已给出 $RONKE 与 $RONKESTR 两个已发币 CAs，项目已上线交易，因此属于 meme 老项目，不是极早期打新。）, @farmricochet（该账号是 Ronin 上的浏览器免费休闲 RPG 游戏官号，因此属于游戏类，按规则不收录。）, @OSP_TD（该账号是 OSP 塔防游戏宇宙的官号，Beta 已上线、可免费游玩，因此属于游戏类，按规则不收录。）, @fab2（该账号是半导体晶圆厂/芯片公司（已融 $500M A 轮、估值 $3.7B），因此不属于加密打新项目。）, @trapdaddyvoss（该账号是 2011 年建立的艺术家个人号，当前 1/1 拍卖在第三方平台进行，#RXPUNKS 只有 teasing，没有时间窗口，因此不收录个人号。）, @zakk_okx（该账号是 OKX Wallet/X Layer 官方员工号，推文都在宣传大公司基础设施与抗量子升级，因此不是可参与的早期发行。）, @PlayChickenSaga（该官号是 Ronin 上已上线运营的斗鸡游戏，持续更新玩法与 RONKE 联名活动，没有 mint 或预售，也不属于极早期可参与打新。）, @8thproject1（该官号是知名当代艺术家的个人项目号，2021 年已成型，4 月第二波 Mint 属于长期作品发售，并非极早期新项目。）, @DennisFurrer（该官号是 Hyperliquid 个人开发者号，发布 SDK 与交易工具，没有打新动作，也没有在 testnet 上部署 Elysium 的证据。）, @maksimmoon（该官号是 Doge 爱好者与个人开发者号，内容以梗图与 DOGE 情绪为主，DOGE MOON 已在测试网运行，没有新的 mint 或预售窗口。）
- 404/失效 (2): @https, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3648)：ufNext=2662, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
