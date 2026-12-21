# RESULT R3309

- 时间：2026-12-22 01:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 48（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 120.555 -> 120.508 | spendUsdEst≈0.0460
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1297 -> 1347 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=371, bytes=2900206)

## 新收录 (2 张)

- qdaonbase｜QDA | AI Agent Swarm｜@Qdaonbase｜打新｜focus:false｜links.x=https://x.com/Qdaonbase｜Base 上极早期 Agent Swarm 项目，官号自宣免费 mint 并秒罄，质押与接单仍可参与，#alpha-1 捕获。
- inkcursion｜Inkcursion｜@Inkcursion｜打新｜focus:false｜links.x=https://x.com/Inkcursion｜官号自宣 Ink 链 5,000 个 NFT 白名单开放 FCFS，属极早期仍可参与，#alpha-1 捕获。

## 观察 / 拒绝

- watch (2): @K1N0_art（官号 0 推文无任何预告，仅有独立站点 k1n0.art 与 Discord #alpha-1 线索，待官号发声再建卡。）, @qshift_ink（定位 Ink 链一键发币加 DeFi 的发射台，但官号无原创推文仅 1 条转推，按规则列观察不建卡。）
- reject (8): @eliasmufa（Collide Capital 投资人个人号，只发 AI 与投资观点，无项目、无 mint 线索。）, @pgaff_digital（O2O Capital 联创个人号，只发 RWA/DeFi 观点，非项目官号且无发行入口。）, @SuperAppInc（AI 多人协作应用官号，0 推文且无代币、白名单任何线索，应用类不作收录。）, @BlockScholes（2020 年成立的机构级加密衍生品数据研究平台，老项目且无发行，不收。）, @twilightlabs（跨链隐私支付与抵押基础设施项目，官号仅 1 条引言，无任何发行或参与线索。）, @natal1e_c（个人号，日常记录硬件 DIY 与 hackathon，非项目官号且无发行线索。）, @zguard_rhc（Agent 支付守卫与 zk 证明校验属安全验证基础设施，官号只更新产品功能上线，无 mint、预售、白名单或代币激励入口，因此按基础设施不收。）, @0xkEvinC（个人 KOL 号，主要用中文转述 TapeOut/TapeAI 生态动态，并附交易所返佣链接；不是项目官号，也没有自身可参与的打新入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3310)：ufNext=1347, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
