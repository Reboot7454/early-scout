# RESULT R3311

- 时间：2026-12-22 03:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 120.449 -> 120.407 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1397 -> 1447 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2897903)

## 新收录 (1 张)

- useprink｜PRINK｜@usePRINK｜台子/Meme｜focus:false｜links.x=https://x.com/usePRINK｜Ink链上PRINK官号极早期（20推、7个关注它的聪明钱钱包），官网与合约公开，持仓分代币化股票，仍在可参与窗口。

## 观察 / 拒绝

- watch (1): @milo_labs（有独立官网但官号0条推文，无法确认项目定位、链与参与方式，暂列watch待下轮复核。）
- reject (8): @0xstanczyk（个人KOL号，只发盘面情绪和转推，没有属于自己的项目，也没有任何打新参与入口。）, @liltechnomancer（个人创始人账号，主推的 $shiit 已在 Solana pump.fun 上线流通，不属于极早期尚未开盘的打新项目。）, @pgaff_digital（O2O Capital 联合创始人个人号，只转推和评论 RWA、DeFi 行业，不是项目官方推特。）, @SuperAppInc（AI团队协作产品账号，0条推文、没有代币或预售信号，不属于加密打新范畴。）, @BlockScholes（2020年成立的加密衍生品数据分析机构，属老项目研究台，无发币或极早期参与入口。）, @twilightlabs（跨链隐私现金与抵押基础设施，2025年成立且只有1条观点推文，属基础设施且无发币或参与信号。）, @natal1e_c（VC个人号，内容为开源迷你电脑硬件DIY日志，并非项目官方打新账号。）, @LevelsCommunity（0条推文，仅Discord交易群引流，无项目实体与打新参与信号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3312)：ufNext=1447, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
