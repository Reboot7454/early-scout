# RESULT R3645

- 时间：2026-12-29 05:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.802 -> 110.801 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2512 -> 2562 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3046437)

## 新收录 (4 张)

- useswarming｜Swarm｜@UseSwarming｜台子/Meme｜focus:false｜links.x=https://x.com/UseSwarming｜极早期官号(3推/38粉)自建swarming.fun，官号宣布SWARM新币发射机制，仍可参与
- shiblaunchpad｜SHIB Launchpad｜@Shiblaunchpad｜台子/Meme｜focus:false｜links.x=https://x.com/Shiblaunchpad｜BNB Chain + Flap 原生发射台官号，12-12 新建属极早期，发射台仍可参与且平台币 CA 已公布。
- hylqfi｜Hylq｜@hylqfi｜Elysium 生态｜focus:false｜links.x=https://x.com/hylqfi｜Elysium testnet 上已实际部署 EL1Read/EL1Write 预编译实验并预告 perps coming soon，官号早期活跃可参与。
- avadaq-rh｜AVADAQ｜@avadaq_RH｜台子/Meme｜focus:false｜links.x=https://x.com/avadaq_RH｜抗量子 L1 公测网 12-29 刚开放可参与领测试币，官号 11-11 新建极早期且日更高频。

## 观察 / 拒绝

- watch (3): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化发射台，官号宣布 testnet 开放、仍可参与。）, @HumanBehindArt（官号 0 条推文、无任何预告或参与入口，仅有艺术定位官网，待官号首次发声再评。）, @inkbitsv4（12-27 新建、0 条推文，仅有 Ink 链藏品 v4 定位，无公告、官网或参与入口。）
- reject (27): @mimcoinbtc（2021年老项目，$MIM已发币上线，非极早期新盘）, @Aki_DesRois（AI动漫二创内容号，非加密打新项目）, @Big_Wealthz（KOL/推广号，非项目官号）, @Odogwu（KOL/内容创作者，非项目官号）, @EthanSunshine_（个人AI研究者号，非加密打新项目）, @euricius_（个人KOL号，仅讨论$offrouter等已发币项目）, @lilbro（个人meme交易者/内容号，非项目官号）, @RamzRiyadh（个人加密分析师号，非项目官号）, @Sumitboy_007（个人开发者号，$COURT已发币上线，非极早期新盘）, @CanaryFunds（Canary Capital 为已上线多只 ETF 的机构资管号，非极早期打新项目。）, @Oringold_（中文 MEME 叙事 KOL，仅提供角度与叙事，非项目官号。）, @CyreneAI（已上线多项目发射的 Solana 资本基础设施平台，非极早期新项目。）, @HODLonAnubis（$HODL 已上线 CoinGecko 并完成发射，属已发币老项目。）, @ethnimbus（Nimbus 为以太坊客户端基础设施团队，非打新项目。）, @AstraCoreGlobal（AstraCore 钱包已运营并支持多链，属基础设施非极早期打新。）, @Wrinkle_fun（Wrinkle 为 Ink 链上游戏，游戏类按规则不收。）, @hashdex（Hashdex 为已运营多年的加密 ETF 资管机构，非极早期项目。）, @Anubis_Labs（Anubis Labs 为 AnubisChain 生态孵化器，属基础设施非极早期打新。）, @ApexRisingio（$APEX 已在 Base 等 36 链发币上线，DEX/Perps/预测市场均为成熟产品，属已上线老项目。）, @Rocket_Swap_（2023 年创建、已上线运行的 Anubis 生态 DEX，无新发行或早期参与点。）, @KosovoWem（科索沃能源与矿业女性行业协会，现实行业组织，与加密打新无关。）, @zakk_okx（OKX 高管个人号，发布 X Layer 抗量子生态动态，非可参与的早期项目官号。）, @EMPEROR158519（TapeOut 社区成员/分析 KOL 个人号，发二创视频与玩法提议，非项目官方账号。）, @maksimmoon（个人 Doge 博主兼游戏开发者号，@DogeOS 上的游戏 DOGE MOON 已在 Chikyū 测试网上线，属于游戏或个人号，不符合极早期可参与的官方打新项目。）, @koldobika08（这是西班牙政治类个人号，推文只有 emoji 与短链，没有项目官网或官方公告，也没有任何可在极早期参与的资产。）, @DrBeanOpoly（$UFD（Unicorn Fart Dust）社区 KOL 评论号，代币已上线并运行约两年，因此不属于极早期、仍可参与的项目。）, @_itzsammy（内容全为美国政治、税改与养老话题的个人号，与加密打新无关，没有官方项目或可参与标的。）
- 404/失效 (3): @https, @Hold, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3646)：ufNext=2562, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
