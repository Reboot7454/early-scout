# RESULT R3117

- 时间：2026-12-18 01:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 138.061 -> 137.899 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1048 -> 1098 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2925443)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @use_cubs（已发币 $CUBS 并提交 CMC/CoinGecko 收录，属已发币上线，不符合极早期打新门槛。）, @duplexbits（Solana 上 AI agent 权限网关，主网产品已上线，无代币/mint，属基础设施。）, @SKYLRK（潮流品牌/音乐周边，与 Target 联名发售，非加密项目。）, @DROPALPHAA（全为转推、无官号原创，属 KOL/搬运号，非项目官号。）, @RiolaAdri58499（中文个人号，内容为红包/日常，无项目或打新信息。）, @ReemarhRee（NFT 玩家/Mod 个人号，整理每日 mint 清单，非项目官号。）, @Hasdot313（KOL/抽奖号，仅转发 @DustBunnies_RH FCFS 抽奖，非项目官号。）, @staycloakedxyz（隐私钱包/转账扩展已上线运营，基础设施产品，无代币或 mint。）, @freesystemslab（斯坦福 AI 政治经济学研究机构，非加密项目。）, @amyxlu（个人账号，AI 生物研究员，非加密项目。）, @perptools（DEXTools 旗下永续 DEX 已上线并进入 Season 2，属已上线老产品，非早期可参与打新。）, @longbowlend（Robinhood Chain 上的借贷协议已上线运营，无代币发射或早期参与机会，属 DeFi 基础设施。）, @crypto_ninjas（加密新闻媒体/研究频道，非项目官号，属媒体号不收录。）, @robtmb1（个人主播/KOL 号，主要推广 memecoin 与开卡活动，属个人号不收。）, @DogiDrc20（$DOGI 为 2023 年已发币上线的老 DRC20 项目，持币上万，属已上线老项目。）, @choplogsapp（$CHOP 已于 10 月 7 日公平发射并在 Robinhood Chain 运行 9 周，属已发币上线。）, @Bcrypto00（个人/喊单频道号，推广 pumpfun memecoin，属个人 KOL 不收。）, @ixsfinance（$IXS 为 2021 年起的老 RWA 项目，TVL 超 1 亿美元并已上线，属已发币老项目。）, @faceofsol（个人账号（RaRa），推文为闲聊与个人项目预热，非项目官方号，属个人号。）, @UpochTech（AI 智能体基础设施（检查点/恢复），且已挂出代币合约地址，属基础设施+已发币，不收。）, @0rxbt（个人号时间线 20 条全为转推、无原创预告，bio 指向已上线的 aixbt 与 ubik_gold，非极早期新项目官号。）, @dumbnamenumbers（Facet 联创个人号，发 EIP-8182 隐私讨论与 AMA，项目已上线，无 mint 或预售。）, @fiveoutofnine（开发者个人号，内容为数字怀旧与生活随感，无项目载体、无 mint 或预售预告。）, @punk4464（Nouns DAO 圈内个人号，最后发文为 5 月，无新项目、无铸造或预售预告。）, @tarrence（Cartridge 联创个人号，推文为日常与产品随想，无新项目 mint 或预售信息。）, @wighawag（开发者个人号仅一句「Conquest coming soon」，属自治世界游戏类且无 mint/参与方式细节，按规则游戏与个人号不收。）, @weretuna（个人号自述做游戏并发布自制小游戏站点，属游戏/个人号类别，无代币发行或铸造。）, @peripheralist（Juicebox 生态开发者个人号，为已上线旧协议筹审计费，无新项目发行预告。）, @w1nt3r_eth（BasePaint 开发者个人号，推文围绕已上线产品与个人工作流，无新项目或铸造预告。）, @ponderware（已上线全链 NFT 项目 @codelawless 的旧号，最后发文 7 月，属老项目非极早期。）, @Hashlipsnft（2021 年的老牌创作者和教程品牌；当前推送的是 World of Dias 世界观日志，没有新代币或 mint 预告，不属于极早期打新项目，因此不收录。）, @cruelhandeth（该账号是 Ink 团队成员的个人号，只谈及稳定币和 IPOs 观点，并转推推广内容，没有任何新发行，也没有官号预告。）, @orenyomtov（该账号是安全研究员的个人号，发布 1Password、S3 漏洞和 PQB 研究文章，与打新或早期参与完全无关。）, @raphjaph（这是比特币开发者的个人号，仅发布 bip322 漏洞披露，没有项目官号、早期募资或 mint 活动。）
- 404/失效 (1): @0xacme
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3118)：ufNext=1098, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
