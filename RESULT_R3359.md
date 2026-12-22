# RESULT R3359

- 时间：2026-12-23 03:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.54 -> 116.538 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 680 -> 730 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2885434)

## 新收录 (2 张)

- classicorexyz｜CLASSICORE｜@classicorexyz｜台子/Meme｜focus:false｜links.x=https://x.com/classicorexyz｜Solana Classic 生态免许可永续市场发射台，官号创建于 12-22 共 2 条推文，测试链已可交互、$CCORE CA 将公布，仍可参与。
- sealnetchain｜SealNet Chain｜@sealnetchain｜挖矿｜focus:false｜links.x=https://x.com/sealnetchain｜公平发射 KAWPOW PoW L1 官号，0 预挖仍可 GPU 挖矿，$SLNT 首个现货市场明日开盘，官号仅 10 粉极早期。

## 观察 / 拒绝

- watch (1): @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上免许可 NFT 发射台官号，主网已上线且 Genesis 集合可用 STRK 铸造，官号仅 31 粉、创建 9 天，仍可参与。）
- reject (31): @jbrukh（这是 CoinFund 创始人的个人观点号，不属于项目官方账号，也没有任何新项目发行或参与预告。）, @DrewAustin（这是 RedBeardVC 投资人的个人日常生活号，没有任何项目官方预告或打新可参与动作。）, @ChrisJourdan（这是 Coffee with Captain 节目主持人的个人号，内容为 Space 节目和日常观点，不是项目官方号，也没有发行预告。）, @dev0xx_（这是开发者兼交易员的个人评论号，内容为 AI 行业吐槽与个人日常，没有项目官方预告或可参与的早期发行。）, @IamSonnyPhiri（这是关注 LitVM 生态的个人小号，并非项目官方号，也没有项目或代币的正式发行预告。）, @00GabrieI（这是个人空投分析号，近期推文为足球和旧项目测算，既不是项目官方号，也没有新的可参与发行。）, @nevershamimg（这是以互关互动和刷分内容为主的个人号，虽提到 Vistara Labs，但并非该项目官方账号，也不存在官号确认的发行动作。）, @mino_147（这是 Web3 教育者和交易博主的个人号，近期内容以心态、生活和交易日常为主，没有项目官方发行预告。）, @maude1x（这是年轻创始人的个人号，推广的是想法算法站点 goDiverge，与加密打新或代币发行无关。）, @kestreltrade（这是 Solana 自主交易代理平台的项目官方号，但 $KESTREL 已上线交易，并已经有 CoinGecko、钱包支持和回购销毁，不再属于极早期可参与发行。）, @SigilCatZec（已发币上线并持续运营的ZEC生态meme游戏，非极早期可参与项目）, @velumcheck（Robinhood Chain隐私永续终端，已发币上线且属perp类硬排除）, @perptools（DEXTools官方perp DEX，成熟老项目且非极早期）, @100（营销/机器可读性概念号，无代币或开盘预告，非打新标的）, @CubaneSpace（企业级加密执行基础设施，属基础设施类硬排除）, @Sextus_Sensus（机器人数据采集DePIN，已发币$SENSE并回购销毁，非极早期）, @Testnetly（测试网聚合媒体/工具号，非项目官号，属媒体类不收）, @RollAMate（EVVM虚拟区块链基础设施，属基础设施类硬排除）, @Pallnetwork（Web3教育平台，内容为泛泛宣传，无具体代币或开盘信息）, @xyz_pingan（个人KOL/段子手号，非项目官号，属个人号不收）, @dusklithq（$DLIT 已在 Robinhood Chain 上线并公布 CA，且属 AI 模型 API 基础设施，按“已发币上线／基础设施”不收。）, @hackhackai（Solana AI 审计服务（Colosseum 获奖），无代币、mint 或早期额度入口，属基础设施类。）, @usebido（B2B 采购软件公司（获 Colosseum 支持与 25 万美元投资），无代币、mint 或早期参与入口。）, @QRLedger（2017 年创建的老牌量子抗性 L1，主网运行多年，非极早期。）, @bittensor（TAO 为知名大市值老项目，官号近期 0 条原创仅转推，非极早期。）, @PQabelian（Abelian 为 2022 年创立的量子抗性 L1，$ABEL 已主网上线多年，老项目。）, @QANplatform（2019 年创立的量子抗性 L1，主网与 TestNet 已运行，仅审计/维护进展，老项目。）, @cellframenet（2018年成立的老牌量子抗性L1，近期仅发布节点5.8升级与文档更新，属已上线老项目，无可参与的新mint/预售。）, @quranium_org（2024年成立的机构向量子安全L1，官号仅为品牌宣发与「大迁移」口号，无具体mint/预售/白名单可参与。）, @The_ant_miner（Solana上Zcash挖矿主题meme，已于2026-09-17上线并运行95天、公布流通量，属已发币项目，非极早期且无可参与窗口。）, @bitcoin2themars（个人KOL号（火星人Ryan），非项目官方推特，内容为布道 $BEM/#tapeout 与日常言论，不属官方打新源。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3360)：ufNext=730, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
