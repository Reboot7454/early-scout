# RESULT R2967

- 时间：2026-12-14 22:50 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 26.021 -> 25.858 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2899 -> 2949 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=70 nonNft=66 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2845222)

## 新收录 (2 张)

- ryleyoh｜ChatEVM｜@RyleyOh｜打新｜focus:false｜links.x=https://x.com/RyleyOh｜ChatEVM 项目官号（Art Blocks 工程师 ryley-o 主号）：L1 免版税免费 mint 已售罄，刚部署 Base/Arbitrum/Robinhood，并预告将用 minter swap 放出 500 个公开 mint，仍可参与。
- verdantfrogsnft｜Verdant Frogs｜@VerdantFrogsNFT｜打新｜focus:false｜links.x=https://x.com/VerdantFrogsNFT｜官号自宣 Robinhood Chain 上 1,000 供应 NFT，明确 12/18 free mint，GTD 白名单与抽奖均在开放中，符合极早期+仍可参与两条门槛（未公布具体钟点不影响收录）。

## 观察 / 拒绝

- watch (3): @icnumbrs（ChatEVM Glyphs 免费 mint 已于 12-14 售罄，官号仅更新官网，当前无法参与，故列观察。）, @James_Gets_It（The Republic（Legion）建设者官号，每日放 Robinhood Chain 早期免费 mint 的 GTD/FCFS 抽签，仍可参与但平台已成熟运营、非极早期，列观察。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号确认Genesis免费mint 12-18 13:00 UTC，WL开放，极早期Robinhood Chain发射台）
- reject (20): @PopVaxIndia（印度 mRNA 疫苗生物科技公司官号，只有科研与招聘内容，无任何代币或 mint 动作。）, @0xave（Frachtis 风投创始人个人号，只发行业观点与投资公告，无自营项目打新。）, @crypto1000x17（19 条全是转推、0 条原创，无官网、无项目定位与任何 mint 预告。）, @chubbicorn206（旧 NFT 社区（Chubbicorns/$CETS）个人收藏号，最新原创停在 9 月，无新 mint。）, @midcurver（个人炒币号，只有 $purr 喊单与邀码，非项目官号。）, @trueteller88（中文 meme 行情解读 KOL，日更市场复盘，无任何首发或 mint 预告。）, @memobinali（0 条原创、20 条转推，无官网、无项目信息与任何 mint 线索。）, @defloptensor（去中心化GPU算力基础设施，非打新/发射台，且已上线产品）, @Mermailapp（已发币上线并有CA、流动性锁定，属老项目）, @crypto_ninjas（新闻科普媒体号，非项目官号）, @Spawn（游戏平台，规则明确不收游戏）, @TheNFTColl（NFT合作/alpha聚合KOL号，非项目官号）, @OrdiLinkTrade（已上线交易产品并有手续费/回购机制，非极早期打新）, @orca_build（AI agent桌面工具，基础设施非打新）, @nftcirclexx（NFT合作/alpha聚合KOL号，非项目官号）, @PerpsFun_（已发币上线并有回购/交易数据，非极早期打新）, @GuanacoFi（BCH 原生 DEX 已上线数月并持续迭代（v1.4.0 仅新增 Launchpad 功能），属成熟基础设施产品，非极早期、无 mint/预售可参与。）, @NoosProtocol（NOOS 主网代币已上线并持续排放、销毁与节点调仓，ACN 网络已累计 500 万+ 积分，属中后期老项目，非极早期可参与。）, @KaspaCurrency（自述为 Kaspa 非官方评论号，历史推文为 0 条，仅有一条搜链链接，既非项目官号也无任何打新动作。）, @a_g_e_n_c（AgenC 是 Solana 上 AI Agent 任务/结算基础设施与开源桌面工具，未提及代币发售、mint 或白名单，属基础设施类，不予收录。）
- 404/失效 (3): @perptools, @CelestiaOrg, @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2968)：ufNext=2949, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
