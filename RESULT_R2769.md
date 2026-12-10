# RESULT R2769

- 时间：2026-12-10 18:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 19.814 -> 19.678 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2350 -> 2400 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=31 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=477, bytes=3620416)

## 新收录 (6 张)

- qpadstarknet｜QPad｜@qpadstarknet｜台子/Meme｜focus:false｜links.x=https://x.com/qpadstarknet｜Starknet发射台，$QPAD极早期已上Ekubo且有回购销毁，官方号可参与。
- blockstamptech｜Blockstamp｜@blockstamptech｜台子/Meme｜focus:false｜links.x=https://x.com/blockstamptech｜官方号今日刚在Pumpfun发币，比特币指纹防抄，极早期可参与。
- warlordcorp｜Warlord Corp｜@warlordcorp｜打新｜focus:false｜links.x=https://x.com/warlordcorp｜官方号GTD认领窗口进行中，48H极早期可参与，NFT铸造前。
- pax-gothamista｜Pax Gothamista｜@Pax_Gothamista｜打新｜focus:false｜links.x=https://x.com/Pax_Gothamista｜官方号公布铸造临近并开放Discord/白名单，NFT极早期可参与。
- project-bitz｜PROJECT BITZ (Bitzuki)｜@PROJECT_BITZ｜打新｜focus:false｜links.x=https://x.com/PROJECT_BITZ｜官号亲自推动Bitzuki NFT铸造，873/2222仍在进行、单价低于3美元，属极早期且仍可参与。
- tendiestoday｜Tendies｜@Tendiestoday｜台子/Meme｜focus:false｜links.x=https://x.com/Tendiestoday｜项目官号，基于 Raydium LaunchLab 的奖励引擎发射台，六引擎刚上线、仍处早期可参与

## 观察 / 拒绝

- watch (2): @reservelaunch（Solana反狙击发射台，极早期但尚未公布自身代币或铸造，暂列观察。）, @YourXYZHub（Solana社交发射台，$XYZHub已流通较久，非极早期新铸造，先观察。）
- reject (24): @xanai_tech（AI聚合器产品，已上线KakaoTalk/LINE，无代币发行，属基础设施非打新。）, @AtlasRWA（Robinhood Chain RWA生态内容号，仅科普与转发，无代币发行。）, @TheTanjiroK（个人行情评论号，分享观点非项目官方，非打新。）, @0xAdityaaaaa（个人builder账号，内容零散，非项目官方发行。）, @BirchHill_io（已融资400万美元且链上信贷产品在Base上线，属成熟基础设施，无任何打新或预售预告。）, @robinmarketsxyz（Robin Markets V2 已于12月9日上线，属已交付的Polymarket收益工具，无代币或铸造机会。）, @tradeonhudi（内容为交易教育与行情观点，未见自身产品打新或铸造预告。）, @___openPunt（openPunt 已在Base上线并支持交易，属已交付杠杆产品，非早期打新。）, @manyworlds_ex（自述 Live now，多元宇宙永续已上线交易，属已交付衍生品，无早期参与点。）, @Monara_Bank（面向AI代理的账户与支付基础设施，产品已可用，属基础设施类且无打新或铸造预告。）, @AveaiGlobal（老牌链上行情与交易终端，2024年起运营，产品成熟，无早期打新机会。）, @Quantixfinance（机构级链上信贷协议，QFI已空投并在MEXC交易，属已发币老项目。）, @Evolution_DAO（以转推为主的私人VC基金号，最新仅一句模糊期待，无任何打新或铸造信息。）, @oddiyana_vc（这是2021年成立的风投机构账号，不是可参与早期打新的项目。）, @baysungg（这是个人号，只发TapeOut的梗图内容，并不是项目官号发布打新预告。）, @DogiDrc20（这是2023年就已上线的DRC-20老项目，不属于极早期新项目。）, @X1_EcoChain（这属于Layer-1基础设施，公售已结束，现为测试网末段，并非新打新项目。）, @spinor_（这是个人KOL号，围绕Montra和Elysium发表观点，不是官方部署项目。）, @SirYura_（这是个人德语生活号，内容是OSINT和私人事务，与加密打新无关。）, @Xerexx4（这是个人号，替$BEM和TapeOut做宣传，不是官方项目账户。）, @Midas_Lab（挖矿App已长期运行并完成首次减半，不属于极早期可参与项目。）, @naminamiik（这是个人推广号，围绕TapeOut发布搞笑内容，不是项目官号。）, @DX_VAI_（这是KOL个人号，推广TapeOut和$BEM，不是项目官方发布。）, @EMPEROR158519（社区/KOL 账号，仅转发 TapeOut/$BEM 内容，非项目官号，无独立打新机会）
- 404/失效 (1): @bitcoin2t
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2770)：ufNext=2400, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
