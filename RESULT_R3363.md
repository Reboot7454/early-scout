# RESULT R3363

- 时间：2026-12-23 05:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.41 -> 116.407 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 880 -> 930 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2883091)

## 新收录 (1 张)

- railway-idle｜Railway Dynasty Idle｜@Railway_idle｜打新｜focus:false｜links.x=https://x.com/Railway_idle｜极早期官号（85 粉、22 推）明确公告 $RAIL 于 12-23 18:00 UTC 公平发射、无预售，创始人白名单开放，仍可参与。

## 观察 / 拒绝

- watch (7): @abdullababakre（创始个人号推广 Jarvis AI 手机壳，$99 首批预售已开，但非加密产品，官号为 @jarvisshop_。）, @quackle_io（极早期 AI 助理互通官号，产品可试用但属 AI 基础设施、无代币或发行线索，暂列观察。）, @IamSonnyPhiri（仅 8 关注，是 LitVM 生态的粉丝或路人号，并非项目官号，且主网上线再度推迟，暂列观察。）, @RicpBkk（本人为主角的 build-in-public 个人号（RustMine），仅记录 agentic 团队日常，没有代币或发行线索。）, @botduel（12-21 新建的 AI 交易机器人竞技场官号，0 推文且无任何预告与参与方式，暂列观察待有动态再判。）, @LibertySwapFi（$DEX/$PCOCK 等代币早已上线流通，本轮仅预告 1 月首周质押平台，不属极早期新发行。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号 2026-12-08 新开、粉丝极少，自建 Starknet 无许可 NFT 发射台并开放 Genesis 3,333 付费 STRK mint，极早期仍可参与。）
- reject (26): @DrNickA（Jito 治理负责人的个人观点号，只谈 DAO 与 AI，无任何项目发行或参与线索。）, @neham_jain（MeshyAI 员工个人号，发的是开源 Soccer Arena 与日常感想，非项目官号亦非加密。）, @antonzoi（Quackle 联合创始人个人号，内容为产品用例心得，属个人号而非项目官号。）, @moonxfi（$MNX 已在 Base/bankrbot 上线流通并公布 CA，属已发币上线项目，不再符合极早期要求。）, @rushb_game（Solana 浏览器游戏且已发行代币并上线运营，按规则游戏类项目不收录。）, @perptools（DEXTools 旗下已上线永续 DEX，$TOOLS 已发币并运营中，属已上线老项目，非极早期。）, @100（讨论 AI 可读性与营销话题，无代币、无 mint、无预售或任何可参与发行动作。）, @Testnetly（自身为测试网/空投教程聚合站点，只报道别人的测试网，不是极早期可参与的新发行项目。）, @Peplord（PulseChain/HEX 行情与社区话题个人 KOL 号，非项目官方发行方。）, @CrusherHODL（PulseChain 个人分析师/YouTuber 号，仅转发评论，非项目方也无发行。）, @QRLedger（2017 年建链的老项目，$QRL 早已上线，当前仅为节日活动与科普，非极早期。）, @bittensor（Bittensor 为已成熟上线的大市值 AI 网络，该账号仅转推，非极早期新卡。）, @PQabelian（2022 年老项目，$ABEL 已上线，推特均为叙事输出，无新 mint 或预售。）, @QANplatform（2019 年成立的量子抗性 L1 基础设施，已有代币与审计进程，属成熟老项目而非极早期打新。）, @cellframenet（2018 年成立的老牌量子抗性链，当前只是节点 5.8 稳定版更新，无新开盘或可参与打新。）, @quranium_org（2024 年成立的量子安全 L1，已有代币，近期只有品牌宣传与口号推文，无新开盘或可参与入口。）, @dr_pegger（个人 PulseChain 分析师/KOL 账号，非项目官方号，属个人号硬排除。）, @VexicanHexican（个人 Hex/PulseChain 社区 KOL 账号，无项目官方属性与打新动作。）, @DeFiTriggs（个人 PulseChain 交易 KOL，纯行情喊单与晒收益，非项目官方号。）, @yourfriendSOMMI（YouTube 加密 KOL 个人账号，发布行情与新闻简报，非项目官方。）, @WrappedBTC（WBTC 为 2019 年上线的大型成熟资产，只有 DeFi 集成与机构合作新闻，非极早期打新。）, @USDDecentralize（USDD 为已上线稳定币项目，近期仅存款挖矿与利率活动，非极早期可参与打新。）, @anza_xyz（Solana 核心开发团队（Anza）官方号，属基础设施组织，无代币发行或极早期可参与窗口。）, @multisig（Squads 是 Solana 上成熟的 Multisig 基础设施且已发币运营，非极早期新盘。）, @blueshift（Blueshift 是 Solana 开发者培训教育平台，非打新项目，且无任何 mint 或预售线索。）, @topblastlol（TON 上已上线运营的 meme 发射/交易台，v2 已运行并累计百万美元成交额，非极早期、无新参与窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3364)：ufNext=930, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
