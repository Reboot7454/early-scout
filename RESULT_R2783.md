# RESULT R2783

- 时间：2026-12-11 01:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 123（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 17.557 -> 17.435 | spendUsdEst≈0.1210
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3050 -> 3100 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=22 nonNft=16 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3492375)

## 新收录 (1 张)

- fossilabs｜FOSSIL / HISTORIA｜@fossilabs｜打新｜focus:false｜links.x=https://x.com/fossilabs｜Gno.land 上极早期项目官号，自述需通过 IQ 测试进入 Academy 才能获得 mint 资格，虽无具体钟点仍按极早期收录。

## 观察 / 拒绝

- watch (1): @hapecorp（官号 0 条推文、无任何预告，仅由 Discord #alpha-1 捕获，先观察不建卡。）
- reject (23): @syrupsid（Maple Finance CEO 个人号，项目已上线并有代币，不属于极早期打新。）, @dark_dot_bio（基因组硬件/隐私计算基础设施项目，无代币或 mint 计划，不收。）, @StevenGMaik（个人增长/营销号，内容为流量与赌博话题，非项目官号。）, @hhhuuunnn333yyy（Livepeer 开发者个人号，非项目官方，无打新预告。）, @covacut（OpenAI 创作者个人号，硬件手工内容，与打新无关。）, @zihan_kalism（空投大使型个人号，仅为他人项目做推广，非项目官号。）, @0xbiswasweb3（链上研究员/喊单个人号，介绍别人家的 mint，非项目官方。）, @tradeifyforex（外汇自营交易公司营销号，与加密打新无关。）, @MaestroBots（2021 年即已存在的成熟多链交易机器人，产品已上线运营，不属于极早期新项目。）, @wearejpegfrens（JPEG Frens 藏品的已上线项目，本轮只是二次销毁拍卖，并非新 mint。）, @Sizemet（0 关注、0 推文、无简介亦无官网，没有任何可核实信息。）, @HollowedNFT（官号已宣布 12-06 全部 mint 售罄，只能二级接盘，不可参与。）, @Quotrons404（ERC-404 藏品已在 OpenSea 大量成交并跑积分活动，属已上线项目。）, @Nodemonkes（2023 年首批 Ordinals 万枚老项目，早已无 mint，不收。）, @dedust（0 推文 0 关注同名个人号，与 TON 上 DeDust 无关。）, @leandirectory（Solana 程序形式化验证工具与赏金，属基础设施，无 mint 或代币发行。）, @stabledash（稳定币赛道访谈直播媒体，2024 年即运营，非早期发行项目。）, @DX_VAI_（个人 KOL 推广号，替 TapeOut/$BEM 做内容，非项目官方推特。）, @contractclaus（$CLAUS 已发币并持续销毁，Claus NFT 也已发行，属于已上线项目而非极早期可参与标的。）, @EMPEROR158519（自称 Crypto Analysts 的个人 KOL 号，内容为喊单 TapeOut/BEM，并非项目官号。）, @cryptolution101（YouTuber/链上调查员个人号，内容为行情与研报评论，非项目官号且无打新动作。）, @blmario669（中文加密 KOL 个人号，内容为行业长文与观点，无项目首发或可参与入口。）, @JunFengHuang5（自述 web3 韭菜的个人号，内容为持有 Ordinals NFT 的感受，无项目官方预告。）
- 404/失效 (1): @SizemetApp
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2784)：ufNext=3100, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
