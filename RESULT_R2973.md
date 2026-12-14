# RESULT R2973

- 时间：2026-12-15 01:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 11、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 3 + 候选复核 42）
- GetXAPI: balance_total 25.025 -> 24.843 | spendUsdEst≈0.1320
- smartFollow: {"calls": 11, "newHits": 0, "errors": 7}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 82 -> 132 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=69 nonNft=65 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=21 | dsFallback=false
- docsSynced: true (candidates=380, bytes=2836877)

## 新收录 (6 张)

- bnbfarmers｜BNB Farmers｜@BNBFarmers｜打新｜focus:false｜links.x=https://x.com/BNBFarmers｜官号新建仅2条推文，明确白名单已开放并收 EVM 地址，极早期可参与
- startuposx｜StartupOS｜@StartupOSx｜台子/Meme｜focus:false｜links.x=https://x.com/StartupOSx｜Robinhood Chain 上的 AI 原生发射台，官号仅 3 推/54 粉且未开盘，极早期可参与
- eyedlabs｜Eyed Labs｜@EyedLabs｜打新｜focus:false｜links.x=https://x.com/EyedLabs｜官号仅 1 条视频推文、19 粉、独立站点 ai.eyed.to 已上线，符合极早期官号预告必收
- multirunes｜MultiRunes｜@MultiRunes｜台子/Meme｜focus:false｜links.x=https://x.com/MultiRunes｜官方账号 12-14 新建、仅 2 条推文，具备独立官网；Base 发射台当天上线，属于极早期台子，仍可参与发币。
- inballpit｜Ballpit｜@inBallpit｜台子/Meme｜focus:false｜links.x=https://x.com/inBallpit｜官方账号 12-13 新建、仅 3 推，有独立官网；Ballpit 于 Solana 主网当日上线，属于极早期发射台，仍可参与注册。
- bigtide-fun｜Tide｜@BigTide_Fun｜台子/Meme｜focus:false｜links.x=https://x.com/BigTide_Fun｜官方账号 12-14 新建、仅 4 推，有独立官网；Tide 发射台与 $TIDE 当日上线，属于极早期台子，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (29): @kokos_p0v（纯个人生活/TikTok 日常号，与加密项目无关）, @cryptobrutal（2020 年僵尸号，0 粉、最后活跃在 2020 年，无项目）, @BioStone_chad（交易 KOL/个人号，只发市场观点与喊单，非项目官号）, @christiant5r（Bitpanda 联合创始人个人号，成熟公司高管，非极早期项目）, @dahaozi130（中文 AI/量化内容 KOL 号，仅转载开源工具，非项目官号）, @samanfarid（机器人公司 Formic 创始人个人号，非加密打新项目）, @imsharonw（Web3 营销 KOL 个人号，内容为 AI 工具评测与生活随笔，非项目官号）, @Riyad_X1（个人 KOL 号，只推广 TapeOut/$BEM，并非项目官方账号。）, @crypto_ninjas（加密新闻研究媒体账号，仅发新闻解读与 CAS20 科普，不属于项目官方账号。）, @Spawn（游戏创作平台，粉丝 2 万的老项目，属于游戏而非打新，不收。）, @SazidOnX（空投推广类个人账号，代发 Tria 大使推广，无官方项目身份。）, @orca_build（开源 AI Agent 客户端工具，属于基础设施和工具类，并非加密打新。）, @SSMEcosystemNPC（南非乡镇零售慈善/经济倡议，非加密项目，也无代币发行。）, @NoosProtocol（NOOS 代币已主网发行并持续释放，属于已上线的较成熟项目，非极早期。）, @Borsa_HL（已运营成熟的 Hyperliquid 交易终端（brsPoints 已发放到第 22 周），产品早已上线，既不是极早期项目，也不是打新机会。）, @NoosProtocol（NOOS 早已发币并持续运行主网排放（已销毁超 300 万枚、ACN 产出多期），属于已上线老项目，不在极早期打新范围。）, @crypto_ninjas（加密新闻媒体号，只做新闻与标准解读（含 CAS20），按规则不收录媒体、KOL。）, @Spawn（游戏创作平台（spawn.co）官方号，属于游戏产品，按规则游戏类不收录。）, @orca_build（AI 编程 Agent 工具（开源 CLI 和桌面端），并非加密打新或发射台项目，不在收录范围。）, @SSMEcosystemNPC（南非乡镇零售和 FMCG 的实体扶持项目，与加密打新无关，通过 BackaBuddy 众筹资金。）, @Riyad_X1（个人社区建设者号，主要在推广 TapeOut/BEM 社区内容，不是项目官方号。）, @SazidOnX（空投、返佣推广类个人号，主要为 Tria 等做邀请营销，不是项目官方号。）, @BioStone_chad（个人交易 KOL 号，发言内容为行情吐槽与自述，不是项目官方号。）, @christiant5r（Bitpanda 联合创始人兼联席 CEO 的个人号，发布公司业务和宏观观点，不是早期项目。）, @dahaozi130（中文 AI、安全技术类个人博主，只做项目科普和 GitHub 搬运，不是加密项目官方号。）, @samanfarid（机器人公司 Formic 创始人个人号，纯实体机器人产业内容，与加密打新无关。）, @imsharonw（个人 Web3 营销和 AI 内容博主，以生活与行业随笔为主，不是项目官方号。）, @kokos_p0v（个人生活类 TikTok 和 X 账号，内容与加密完全无关。）, @cryptobrutal（2020 年即停更的僵尸号，仅 7 条推文，无任何项目信息。）
- 404/失效 (3): @CelestiaOrg, @cronos_chain, @KaspaCurrency
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2974)：ufNext=132, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
