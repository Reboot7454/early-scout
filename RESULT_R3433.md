# RESULT R3433

- 时间：2026-12-24 18:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 115.239 -> 115.237 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1263 -> 1313 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=55 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=403, bytes=2955898)

## 新收录 (4 张)

- casefilebot｜CaseFile｜@CaseFileBot｜台子/Meme｜focus:false｜links.x=https://x.com/CaseFileBot｜官号两日前新建的极早期代币研究工具项目，产品与 $CASEFILE 刚完成 bonding 上 DEX，仍处极早期且信息完整。
- draftsfun｜Drafts.Fun｜@DraftsFun｜台子/Meme｜focus:false｜links.x=https://x.com/DraftsFun｜极早期真钱选秀竞技台刚开放 $1-$100 入场与锦标赛，官号活跃、仍处早期可参与。
- dogcowclarus｜Clarus the Dogcow ($CLARUS)｜@dogcowCLARUS｜台子/Meme｜focus:false｜links.x=https://x.com/dogcowCLARUS｜上线仅两天的 Solana 极早期 meme（tw=10、fwing=5），官网与 CA 齐全，属极早期官号进行中项目。
- snowbagsol｜$SNOWBAG | Run coins with a market maker｜@snowbagsol｜台子/Meme｜focus:false｜links.x=https://x.com/snowbagsol｜Solana 极早期发射台官号（tw=2，fwing=45，官网+CA），任何人仍可参与发射

## 观察 / 拒绝

- watch (2): @merscovsol（疑似 MERS 疫情叙事 meme 号（聪money 追踪），但官号只发疫情新闻，无 CA、官网或参与方式。）, @dotstoreio（极早期应用商店/应用发布台（官网 dotstore.io，粉丝仅 39），12-28 前仍可提交应用，但无代币、无 mint/预售，暂列观察。）
- reject (19): @deepenfi（Ink 上的 LP 协议已发行 $DEEPEN 并开始交易与回购销毁，属已发币上线的基础设施项目。）, @mastern0de3（个人交易者号，仅口头谈要做 AI 交易代理平台 cauli，无官号项目、官网或代币预告。）, @wh7nft（NFT 铸造/翻卖个人 KOL 号，内容为年度战绩总结与行情闲聊，非项目官号。）, @mcquonalds（$MCQ 已在 Sentry 发射台发行百天并完成 930 地址空投，属已上线运营项目。）, @FuzzyBull（个人号闲聊并询问该在哪个发射台发币，无官号项目、官网或代币预告。）, @luke__2020（2012 年老个人号，内容为 NFT 图片与「否认关联」声明，无项目、官网或发行信息。）, @zodl_app（Zcash 官方钱包已成熟上线（3.24 版本），属老项目/基础设施，非极早期打新）, @HypedLaunches（Hyperliquid NFT 市场+行情数据号，17k 推文的老号，非极早期打新）, @kaepora（密码学家 Nadim Kobeissi 个人号，发博客/审计/解谜游戏，非项目打新）, @commonwarexyz（区块链 Rust 底层库/基础设施项目，非极早期打新，推文仅短链）, @SOCKETProtocol（跨链路由基础设施老项目（2021 创建，4.7 万粉），已成熟上线，非极早期）, @mayan（跨链桥 Mayan 老项目（2022 创建，3.5 万粉），非极早期，无发行预告）, @TacBuild（TAC 链主网已上线且桥被黑事件处置中，属老项目/基础设施，非打新）, @nodemonkes（Bitcoin Ordinals 首个 10k 系列，2023 年老收藏品，二级市场交易中，非打新）, @bitcoin2themars（个人 KOL 号（火星人Ryan），吹 $BEM/Tape，非项目官方号且无发行预告）, @JackieWupimc（中文哲思/励志杂谈个人号，无项目、无官网、无任何 mint 或参与入口，非项目官号。）, @CryptoFrogCalls（KOL 喊单号（自称前 CMO），推文多为 $ANTS/$KUTTLE/$WANTED 等二级喊单，非项目官方号。）, @Cokobar（英国线下演出/活动推广号（2009 年创建、5 万粉），与加密、链上打新无关。）, @nodemonkesbot（NodeMonkes 二级成交播报机器人，NodeMonkes 为 2023 年老项目，无新 mint、非新收录对象。）
- 404/失效 (1): @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3434)：ufNext=1313, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
