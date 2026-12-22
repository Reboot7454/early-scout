# RESULT R3338

- 时间：2026-12-22 16:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 80（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 2、Mentions 1 + 候选复核 36）
- GetXAPI: balance_total 118.409 -> 118.313 | spendUsdEst≈0.0780
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2747 -> 2797 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=15 nonNft=11 | keywordSentToDs=8 | nonKwSentToDs=10 (probed=29)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=352, bytes=2868889)

## 新收录 (2 张)

- tiltrxyz｜Tiltr｜@tiltrxyz｜打新｜focus:false｜links.x=https://x.com/tiltrxyz｜极早期官号（tw=3）发布产品预告视频，定位链上对冲基金工具，仍可参与。
- gmi-fun｜gmi｜@gmi_fun｜台子/Meme｜focus:false｜links.x=https://x.com/gmi_fun｜极早期官号（tw=4）发布抽卡/金库机制预告，仍可参与，符合收录。

## 观察 / 拒绝

- watch (2): @Mutationcodeapp（官网与定位清晰但官号0推文，无任何官号预告，暂列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号于 12-08 新建，粉丝 29、推文 21 条，已经上线 Starknet 主网的无许可 NFT 发射台与 Post-Quantum Genesis 系列，官方明确写着 Mint Genesis now，仍可参与。）
- reject (14): @vardek_xyz（量化研究/数据工具，非打新项目，无代币或发射计划。）, @chilipunks（2023年老NFT项目，已上线交易，非极早期。）, @hk4788（个人KOL号，非项目官号。）, @banthropicz（已发币上线Solana并上DEX，非极早期。）, @hie_crypto（个人KOL号，讨论已上线meme币，非项目官号。）, @mancomeme（个人/社区号，无项目预告，非官号发射信息。）, @SOUCATnnws（粉丝账号，讨论已上线meme币，非项目官号。）, @cultdot_fun（$CULT 已于 12-22 00:37 上线 pump.fun 并公布 CA，白名单关闭，属于已发币上线项目，不再是可参与的极早期打新。）, @BOTChain_ai（这是面向 AI Agent 的公链及基础设施官方账号（粉丝 1.7 万、推文 1800+），内容以科普和 Make 教程为主，不是极早期打新或发射台。）, @MattD18612280（EscapeHub 代币发射台已经在 Google Play 上架并运行近一个月（Base、Solana、Robinhood Chain 均可一键发币），账号注册于 2021 年，推文 1084 条，不属于极早期且已可参与阶段。）, @inkprotocolamm（Ink Protocol 已经在 Ink 上运行 94 次发射和 6 千多笔交易，$INKY 也已流通并持续销毁，属于已上线项目，不是极早期打新。）, @TheInsumerModel（InsumerAPI 是已经上线并计价（x402 0.05 美元/次）的钱包签名断言 API，属于基础设施服务，不是代币打新或发射台。）, @voutwallet（VOUT 是自 2023 年起运行并已多次迭代的比特币 RGB 钱包，本次只是新增 RGB 资产发行和 Launchpad 功能，属于成熟钱包基础设施，不是极早期打新。）, @xlayer（该账号创建于 2014 年，推文数为 0，没有官网和简介，没有官方公告，无法判断项目与参与方式。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3339)：ufNext=2797, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
