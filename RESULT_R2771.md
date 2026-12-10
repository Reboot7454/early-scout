# RESULT R2771

- 时间：2026-12-10 19:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 116（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 44）
- GetXAPI: balance_total 19.524 -> 19.4 | spendUsdEst≈0.1140
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2450 -> 2500 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=24 nonNft=19 | keywordSentToDs=14 | nonKwSentToDs=8 (probed=34)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=462, bytes=3583460)

## 新收录 (1 张)

- ryftcorp｜RYFT CORP｜@RYFTCORP｜台子/Meme｜focus:false｜links.x=https://x.com/RYFTCORP｜官号 12-3 自宣 Launchpad 测试网已上线，仍处极早期且可参与，符合只认官号与可参与的收录标准。

## 观察 / 拒绝

- watch (4): @bakefun_xyz（发射平台官号 12-10 刚上线固定价预售，但官方代币 $BAKE 已存在并做回购销毁，非纯净打新窗口）, @runesbiz（比特币符文 meme 项目官号但仅两条推、无任何发行预告，无法判断参与方式）, @TapprCash（Solana 一键 40x 多空应用 12-10 刚上线且代币已发（pump CA），属已发币上线，非打新窗口）, @fossilabs（GnoLand 上真实协议官号曾提 IQ 测试加 mint，但最新仅哲学推、mint 信息为年初旧帖，参与窗口不明）
- reject (17): @Armoskii（个人交易员喊单号，非项目官方号，无打新预告）, @tradeifyforex（外汇自营交易 prop firm，已运营成熟，与加密打新无关）, @0xbiswasweb3（个人链上研究员/KOL，非项目官方号）, @zihan_kalism（个人大使/空投猎人号，非项目官方推特）, @Anchorage（2018 年成立的机构级托管平台，基础设施老项目，不属早期打新）, @Quantixfinance（2023 年项目、QFI 代币已发并做过 MEXC 空投，属已上线老项目）, @Evolution_DAO（自称私募 VC 基金，官号只发一句模糊的『soon』，没产品也没发行，不是打新标的。）, @oddiyana_vc（老牌加密 VC（2021 年建号），日常只发投资组合与会议动态，自身无发行。）, @AveaiGlobal（成熟的链上行情与交易平台，已运行多年并涉及 $ALM 费用体系，不属于极早期。）, @PinetSwap（$PINE 已发币上线，12-10 只是开启质押，属已上线老项目。）, @perptools（DEXTools 官方永续 DEX，5.6 万粉、产品已成熟上线，不是极早期项目。）, @KyymYu（个人 KOL 号，只转述 TapeOut 生态内容，不是项目官号。）, @X1_EcoChain（L1 基础设施，110 万美元种子轮已完、公募 12-7 结束，测试网仅剩收尾任务，不属于极早期打新。）, @spinor_（个人号，主要在给 Montra、Elysium 及永续场所喊单，不是项目官号。）, @DX_VAI_（KOL 个人号，连续以故事体发 TapeOut 推广文案，并非官号。）, @SirYura_（这是个人 OSINT 账号，发布德语时事与生活贴，没有项目官号内容、没有预告，也没有 mint 线索。）, @EMPEROR158519（这是 KOL 个人号，持续转发宣传已发币的 TapeOut/$BEM，不是项目官号，也没有新开盘信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2772)：ufNext=2500, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
