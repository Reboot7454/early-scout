# RESULT R3594

- 时间：2026-12-28 03:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.366 -> 112.364 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3079 -> 12 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=69 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2999746)

## 新收录 (6 张)

- minecatsol-x｜MINECAT｜@minecatsol_X｜台子/Meme｜focus:false｜links.x=https://x.com/minecatsol_X｜Solana 极早期猫主题项目官号，仅 2 条推文即有独立官网，粉丝量偏大、仍可参与，按极早官号收录。
- vialopods｜Vialopods｜@Vialopods｜打新｜focus:false｜links.x=https://x.com/Vialopods｜极早期 Ink 链 NFT 官号，已预告 1 月 3 日开放 1,000 个玻璃章鱼，仍可参与，无钟点也收录。
- rough-ryders｜Rough Ryders / Citizens of Ironwood｜@Rough_Ryders｜打新｜focus:false｜links.x=https://x.com/Rough_Ryders｜官号明确公告 1 月于 Robinhood Crypto 免费 mint「Citizens of Ironwood」，正收集 ETH 白名单，仍可参与。
- 404rdor｜$404 (Utility Not Found)｜@404rdor｜台子/Meme｜focus:false｜links.x=https://x.com/404rdor｜官号锁定 12-30 18:00 UK 公平发射 $404、CA 先在 Telegram 公布，零预售，前期预热活动仍可参与。
- qpegdotfun｜qPEG｜@qpegdotfun｜打新｜focus:false｜links.x=https://x.com/qpegdotfun｜官号创建当日（12-28）且仅 1 条推文，属于项目自有官方推特，公开发出 Quantum JPEG coming soon 的预告，仍处于极早期可参与阶段，按新门槛收录。
- xballfun｜Xball｜@Xballfun｜打新｜focus:false｜links.x=https://x.com/Xballfun｜官号 12-28 新建，连续发布 9 条推文说明机制并公布 CA 刚上线，仍然是极早期且可参与，由项目官号自己发声，按新门槛收录。

## 观察 / 拒绝

- watch (3): @metafrenscollab（为 @Metafrens01 的商务合作子号，0 推文无任何公告，暂列观察。）, @trygrowfun（极早期 Solana 浏览器游戏官号，仅 1 条推文称上线且明言尚未发币，无 mint 预告，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的极早期模块化发射台，Chikyū 测试网已全面开放可创建代币并以 $DOGE 交易，仍可参与。）
- reject (25): @jlambert（个人科技/AI 政策评论号，非项目官方号，无任何 mint 或代币预告。）, @botaa_24（个人 NFT 爱好者账号，内容为个人 mint 与他人互动，非项目方。）, @KyleDeWriter（个人交易教学/工具 KOL，售卖教程与 Telegram 引流，非项目官号。）, @RavoxNFT（抽奖/合作推广型 NFT KOL，只为他人项目发 GTD 抽奖，非项目官号。）, @Lucyygemk（个人 Web3 游戏测评/AI 工具作者，内容为观点与方法论，无项目发行。）, @Zorvh87（alpha/资讯搬运型个人号，汇总他人项目 mint，自身无项目发行。）, @hypurrworld（Hyperliquid 圈 3D 社交世界游戏已上线运营，无 mint、无代币发售，属游戏类不收。）, @amiasmg（QED 投资人个人号，几乎只转推与 fintech/AI 观点，无任何打新动作。）, @satflow（Ordinals 借贷与交易平台，2023 年即上线、已有代币与成熟产品，非极早期打新。）, @LuKy_ZeRo（个人号在 GIWA 测试网刷 GAMA First Firing 积分，非项目官号、互动极低，无发行。）, @Hyperliquid_ES（Hyperliquid 西班牙语资讯/活动社区号，非项目官方，无任何发行或 mint。）, @QEDInvestors（老牌 fintech 风投机构官号，只发行业研究与观点，无打新或链上发行。）, @ord_net（Ordinals 收藏与链上交易平台，产品已长期上线运营，本轮无新 mint 或预售。）, @entropyIO（这是已在 Hyperliquid 上线运营的前沿资产交易平台，已完成 $14M 融资并持续公告新上币，不是极早期的打新项目。）, @Bakxys（这是 LayerZero Labs 高管的个人账号，而 LayerZero 及其 ZRO 早已发币上线，因此不属于项目早期官号。）, @Ordinal_io（这是已运营多时的 Bitcoin Ordinals 收藏和交易市场，推文只展示成交，属于老项目，不是极早期打新项目。）, @LayerZero_Labs（这是 LayerZero 官方账号，但 ZRO 早已发币上线，而且帖子是官方从公开市场回购 ZRO 的财务公告，不属于极早期打新。）, @trygamma（这是 2021 年起运营的成熟比特币创作、发行与市场平台，推文只是内容周报和合集推荐，并非极早期项目。）, @Outcomexyz（这是已在 Hyperliquid 上线运营的预测市场，第二季 200 万美元奖励活动和多个新市场持续部署，已经成熟，不是极早期打新。）, @612ceros（这是币安、OKX 等平台的联盟 KOL，内容为比特币 ETF 和行情的科普解读，不是项目官方推特。）, @Borsa_HL（这是已在 Hyperliquid 运营多时的现货和永续合约前端，brsPoints 已分发 24 周，不是极早期项目。）, @blakecduncan（Alchemy 员工个人号，讨论基础设施与以太坊升级，非项目官号也无打新预告）, @asxn_r（Hyperliquid 研究/验证者机构号，发布年度数据报告，非极早期打新项目）, @HLglobal_（Hyperliquid 生态媒体/访谈号，内容为播客与访谈，非极早期可参与项目）, @B33Fbanks（HyperMeat 播客主持人个人号，内容为访谈与赞助，非项目官号）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3595)：ufNext=12, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
