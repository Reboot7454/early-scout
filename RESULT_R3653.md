# RESULT R3653

- 时间：2026-12-29 09:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.56 -> 110.56 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2912 -> 2962 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3053587)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @HumanBehindArt（新官号极早期且有官网，但无任何推文/预告，暂列观察。）, @inkbitsv4（极早期新官号且定位链上收藏品，但零推文无预告，先观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化发射台官号，测试网已开放可参与。）
- reject (31): @InkHubHQ_（Ink 链资讯/行情聚合媒体号，非项目官号，无自身打新或发射。）, @SubwayRunCoin（$RUN 已正式上线并给出 pump 合约，属已发币项目，非极早期。）, @CrabStar_io（Solana 上已有 $CRAB 代币与成熟社区/游戏运营，属老项目非极早期。）, @runmoney_app（Base 上已运营的储蓄/跑步产品，非打新发射项目。）, @CyberBu11（个人 NFT 收藏/KOL 号，非项目官号。）, @QuestAndTrade（浏览器 RPG 游戏且 $EGGS 已上线交易，属游戏类已发币项目，按规则不收。）, @renaissCLTB（Renaiss 生态已上线 Binance Wallet 的成熟协议，非极早期。）, @SaiyanCryptoZ（个人行情/叙事 KOL 号，非项目官号。）, @Kvothe_Web3（个人开发者号，提及的 launchpad 属其个人项目且非官方独立官号，按个人号不收。）, @akilress（韩语资讯/新闻聚合 KOL 号，非项目官号。）, @clanker_world（成熟 Base 发射台，已长期上线且非极早期，不满足新收录门槛。）, @Oringold_（个人 MEME/KOL 解读号，非项目官号，按规则不收。）, @HODLonAnubis（已发币上线、上 CoinGecko 且市值达 $20M，非极早期。）, @RaccooonForge（个人开发者号，内容为 TapeCircle 功能更新，非项目官号。）, @AstraCoreGlobal（2023 年已上线的钱包/DEX 基础设施，非极早期项目。）, @Anubis_Labs（2022 年已成立的 Anubis 生态孵化器，非极早期打新项目。）, @bittensor（成熟 AI/挖矿网络且已发币上线，非极早期。）, @Rocket_Swap_（RocketSwap 的兑换协议已上线运行，具备 V2/V3 池和 Range Limit；推文只是社区问卷和功能宣传，没有 mint、预售等早期参与入口。）, @terencechain（以太坊核心研发者个人号，只发布后量子 devnet 等技术进展，不是项目官方账号，也没有任何打新或参与入口。）, @curb_marketx（X Layer 上的产品已上线，$BOXCAT 也已发行和交易（官方账号自称 live），属于已发币上线项目，没有早期参与空间。）, @andrealopezuria（零粉丝个人账号，只转发 Telegram 账号年龄赚 $AGE/$GRAM 的推广和已发行的 Base 小币，不是项目官方账号，也没有早期机会。）, @SoloFNF（交易员个人号，内容为 meme 交易吐槽和新开个人 TG 频道，不是项目官方账号，也没有项目方公告。）, @BillDemirkapi（安全研究者个人账号，只讨论 AI 网络安全能力，与打新无关，也没有链上参与入口。）, @DennisFurrer（Hyperliquid/Elysium 生态开发者个人账号，发布 SDK 和 Atlas X10 等产品进展，不是初期项目官方账号，也没有 mint 入口。）, @maksimmoon（个人 Doge 生态开发者账号，其 DOGE MOON 游戏已在 DogeOS Chikyū 测试网上线，属于游戏类个人作品，不收录。）, @_itzsammy（政治/社会议题个人账号，内容与加密项目、打新完全无关。）, @0xOmnia（Elysium/Kinetiq 关联创始人账号，推文为生态进展（预编译 testnet alpha、Umbra 接入）和股权回购，不是极早期项目官方账号，也无 mint/参与入口。）, @sahif727664（个人KOL/内容创作号（自称KOL @BitgetWallet），发布的是对TapeOut生态（$BEM/$TAPE/TapeLiquid）的解说与二创视频，并非项目官方推特，也没有自家预告或可参与窗口。）, @UmbraPrivacy（已是部署运行的隐私基础设施协议（主网可用、谈BN254迁移与合规隐私），属基础设施/成熟项目，无任何 mint、预售或极早期参与窗口。）, @pluto3003（个人 Ordinals/BTTY 喊单博，主推的 $BTTY 为 2023 年 5 月已上线 BRC-20 老币，非极早期项目官号，也无 mint 或预售可参与入口。）, @bitcoin2themars（个人KOL号，内容以行情感悟、励志语录与转述 TapeOut 梗为主，未发布任何项目官方预告或可参与窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3654)：ufNext=2962, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
