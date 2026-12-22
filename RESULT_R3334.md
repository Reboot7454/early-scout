# RESULT R3334

- 时间：2026-12-22 14:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 80（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 2、Mentions 1 + 候选复核 40）
- GetXAPI: balance_total 118.803 -> 118.718 | spendUsdEst≈0.0780
- smartFollow: {"calls": 17, "newHits": 6, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2547 -> 2597 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=19 nonNft=11 | keywordSentToDs=10 | nonKwSentToDs=10 (probed=32)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2869920)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @mancomeme（官号仅1条原创且无任何预告用语，无媒体预告，暂列观察下轮重判）, @kitto_fi（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 建号2天极早期官号，有官网与预告视频，官宣Coming soon on @RobinhoodCrypto）, @inkprotocolamm（Ink 链独立代币发射台，已上线 94 个发行并流通 $INKY，最早参与期已过，先列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方账号自述：Starknet 无许可 NFT 发射台已在主网运行，只需支付 STRK 即可 mint，仍可参与。）
- reject (16): @hie_crypto（个人KOL评论号，仅点评已上线的$総 meme，非项目官号，无参与窗口）, @SOUCATnnws（$総 粉丝社区号，代币已带合约在pump上线，非项目官号）, @SAFEMARSMISSION（已带合约与DexScreener池子，且是老SafeMoon/SafeMars品牌翻新）, @twxapi（纯Twitter/X数据API基础设施服务，无代币或打新机会）, @appllamaio（AI应用设计工具/基础设施，无代币、无mint或预售线索）, @theinkucat（$INKU 已带合约上线DexScreener并申请CoinGecko，属已发币）, @anandx（个人创始人号，仅发SkyPhone产品更新，与打新无关）, @sloptokme（平台已上线运营多月，仅旗下AI agent代币$SONA已发币，无自有预售或mint窗口）, @cultdot_fun（$CULT 已按官方预告于 12-21 在 pump.fun 上线并发币，属已上线项目，非新打新窗口。）, @wacky_ville（2025 年起的老 NFT 合集，二级已成交多笔，无新 mint 或预售价段可参与。）, @MattD18612280（个人主账号（bio“Just do it”），EscapeHub 发行工具已上线并有 App，无新开盘。）, @TheInsumerModel（这是已商业运营的钱包条件签名 API 服务（x402，每次 $0.05），属于基础设施，并非打新标的。）, @voutwallet（VOUT 是 2023 年起已成熟的 BTC RGB 钱包（含 Lightning 与发行功能），属于基础设施类老项目。）, @TrenchesRune（$TRENCHES 已经上线，Rune 名称市场已经开放 580 个名称挂单，因此不属于尚未开盘的极早期打新。）, @silentguyy66（是个人 AI 研究者的 KOL 账号，只发 GPT 模型演示，没有项目官号或代币。）, @xlayer（该账号 0 推文且无简介，仅被 @TapeLaunch 关注，无法核实其是否为项目官方账号或是否存在开盘。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3335)：ufNext=2597, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
