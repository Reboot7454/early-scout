# RESULT R3591

- 时间：2026-12-28 02:17 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.422 -> 112.419 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2929 -> 2979 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2989759)

## 新收录 (6 张)

- foodchainink｜FOOD CHAIN｜@foodchainink｜打新｜focus:false｜links.x=https://x.com/foodchainink｜12-27新建的官号，官网foodchain.ink已上线；这是Ink链上4,000只怪兽吞噬进化NFT的极早期项目，也是仍可参与的NFT发行，符合只看官号是否极早期、是否仍可参与这两条收录条件。
- ginkoink｜Ginko｜@GinkoINK｜打新｜focus:false｜links.x=https://x.com/GinkoINK｜12-27新建的官号，项目定位明确：@inkonchain上的7,777枚NFT，早期播种可获利，属极早期仍可参与的新发行。
- hoocatink｜Hoocat｜@hoocatink｜台子/Meme｜focus:false｜links.x=https://x.com/hoocatink｜Ink 链极早期代币发射台，官号 12 月新建且仍在构建、可参与，符合极早期台子收录。
- hook-deployx｜Hook Deploy｜@Hook_deployX｜台子/Meme｜focus:false｜links.x=https://x.com/Hook_deployX｜X Layer 首个 Uniswap v4 hook 发射台，官号今日新建、仍可参与，属极早期台子应收录。
- layerpadx｜LayerpadX｜@Layerpadx｜台子/Meme｜focus:false｜links.x=https://x.com/Layerpadx｜X Layer 链上极早期发射台，官号今日新建并公布合约，仍可参与，属应收录台子。
- usemeroapp｜Mero / MeroPad｜@UseMeroApp｜台子/Meme｜focus:false｜links.x=https://x.com/UseMeroApp｜2天极早期新号官号，官宣多链发射台 MeroPad 并预告 $MERO 将上线 pumpfun、roadmap 即将公布，仍可参与。

## 观察 / 拒绝

- watch (2): @xlaunchfun（X Layer 首个发射台，XLaunch 2.0 刚上线，但 $XLAUNCH 已发币，属产品升级非新开盘。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台官号（63 粉），官号自宣 testnet 全面开放可创建/交易代币，仍可参与。）
- reject (26): @Houdini_Ai（$HOUDINI已在AscendLaunch发币上线并有链上回购销毁、文档与产品已落地，属已上线基础设施项目，不是极早期打新。）, @SupremeKeyz1（仅为低关注量KOL式喊单账号，转发并推销$UBI/$SAIRI/$SPACEXCOIN等meme，属个人号不是项目官方号。）, @yalamega（项目合作经理和抽奖类KOL，内容为GTD抽奖与他项目合作推广，属个人号不收。）, @eaziofweb3（内容全为@inkgoons/@Bulldog_RH等项目的GTD和FCFS抽奖转发，属个人抽奖KOL，不是项目官号。）, @SodiumL2（没有官网也没有自有产品，推文仅为“探索”@Nylum_xyz/@ciborro等他人项目，属无自有内容的推荐号。）, @botaa_24（个人NFT玩家号，内容为自己mint、晒图和闲聊，不是项目官方号。）, @0xArkane（6,600关注的增长顾问号，内容是X算法/涨粉指南，属个人服务号，不是项目官号。）, @Lies88888（中文内容写作与KOL号，长文点评@termix_ai/@primus_labs等他人项目，属个人媒体号，不收。）, @hypurrworld（3D 社交世界游戏，官网已上线并跑活动，无 mint/预售参与入口，游戏类不收。）, @satflow（2.6 万粉成熟 Ordinals 交易/借贷平台，产品已上线，老项目非极早期。）, @LuKy_ZeRo（个人号，仅个人在 GIWA testnet 刷任务打卡，非项目官方推特。）, @mcquonalds（$MCQ 已在 Sentry 发射台发行并空投，属已发币上线项目。）, @Hyperliquid_ES（西班牙语社区资讯/活动号，非项目官方推特。）, @extendedapp（$XTEN 已上线并空投、回购销毁，成熟 Perp DEX，非极早期。）, @ord_net（Ordinals 收藏/交易平台已上线运营，属成熟平台非极早期打新。）, @normiesART（NFT 画布与 Agent 竞技游戏已多轮运行并发放代币奖励，属成熟项目非极早期。）, @PlayMintXYZ（Solana 链游戏发射平台，$PLAY 已发币上线并持续运营销毁，属游戏赛道且非极早期。）, @entropyIO（Hyperliquid 上代币化资产/前市交易平台，已完成 $14M 融资且市场已上线，非极早期。）, @Ordinal_io（2023 年成立的 Ordinals 市场/收藏平台，老项目且近期无更新。）, @trygamma（2021 年成立的比特币创作发射/市场平台，老项目且非极早期。）, @Outcomexyz（Hyperliquid 上预测市场平台，已运行至 Season 2 且规模大，非极早期。）, @612ceros（KOL/行情新闻账号，只做比特币行情解读，非项目官方号。）, @Borsa_HL（Hyperliquid 现货/永续前端平台，已运行至第 24 周积分，属成熟前台非极早期。）, @asxn_r（2023 年老牌 Hyperliquid 数据研究/验证基础设施号，非极早期打新项目或发射台。）, @HLglobal_（Hyperliquid 生态访谈/媒体社区内容号，非极早期打新项目或发射台。）, @B33Fbanks（2019 年个人播客主持号（HYPERMEAT），Hyperliquid 生态内容，非极早期打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3592)：ufNext=2979, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
