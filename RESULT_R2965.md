# RESULT R2965

- 时间：2026-12-14 21:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 3 + 候选复核 42）
- GetXAPI: balance_total 26.72 -> 26.56 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 11, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2799 -> 2849 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=96 nonNft=95 | keywordSentToDs=12 | nonKwSentToDs=9 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2859250)

## 新收录 (3 张)

- satstonedotfun｜Satstone｜@satstonedotfun｜台子/Meme｜focus:false｜links.x=https://x.com/satstonedotfun｜BNB Chain 上比特币 Runes 主题发射台，官号仅 2 条推文、19 粉，刚上线且仍可参与。
- bark-rh｜BARK (Baby Ape Robinhood Klub)｜@BARK_RH｜打新｜focus:false｜links.x=https://x.com/BARK_RH｜Robinhood 链上 5,555 枚 Baby Ape NFT，官号开放 GTD mint 合作名额，仍可参与；未给钟点不影响收录。
- rosielabs-xyz｜RosieLabs / Flop Network｜@rosielabs_xyz｜挖矿｜focus:false｜links.x=https://x.com/rosielabs_xyz｜Flop Network 公开测试网自 11-24 开放，官号发布 GPU 挖矿实测与接入教程，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (18): @stokenomic（Solana 招聘个人号，只发布岗位信息，无任何项目或 mint 预告。）, @0xave（Frachtis VC 创始人个人号，只转发投资与行业观点。）, @RyanLeeMiniMax（MiniMax 开源负责人个人号，属 AI 公司员工账号，非加密打新项目。）, @noir_wallet（隐私多链钱包已上线运行 7 个月，属基础设施非打新，且无新发行计划。）, @stayliquidshow（加密播客/访谈媒体号，非项目官号，属媒体类不收。）, @tehcscreener（K 线/打新区数据看板工具站，属数据基础设施，无自身发行。）, @icnumbrs（Robinhood Chain 上 10k 免费 mint 已于今日 mint out，不可参与且属个人号。）, @launchpad（美国非营利文化资助机构，与加密打新无关，推文停在 2021 年。）, @hamieverse（TCG 游戏 IP 已在 Comic Con 发布并持续运营，属游戏不是打新。）, @Spawn（游戏创作与分发平台，近期推 moments/mods 功能，无代币或 mint。）, @orca_build（开源 AI 编程 Agent 工具（MIT 开源），基础设施类非加密打新。）, @CHIBESTJP（第三方推广/KOL 号，带 referral 码推广 StarX、AIVON 等移动挖矿 App，非项目官号。）, @perptools（DEXTools 官方 perp DEX，已上线现货/合约与推荐返佣，非极早期。）, @CelestiaOrg（账号已迁至 @Celestia，零推文，属废弃遗留号。）, @KaspaCurrency（自称非官方 Kaspa 评论号，零推文，非项目官号。）, @exoticdotxyz（已上线 pre-IPO/全球股票敞口交易平台，非极早期打新，也无 mint。）, @blupryntco（合规区块链基础设施与代币背书追踪注册表，机构合作动态为主，非打新。）, @folio_market（Folio 是已上线的代币化股票交易平台（waitlist 已关闭、MCP 已上线），无新代币/mint/挖矿可参与，属股票类产品非打新。）
- 404/失效 (1): @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2966)：ufNext=2849, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
