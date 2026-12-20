# RESULT R3262

- 时间：2026-12-21 02:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 48（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 124.099 -> 124.052 | spendUsdEst≈0.0460
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2064 -> 2114 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=12 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2914683)

## 新收录 (3 张)

- magepadfun｜Mage｜@Magepadfun｜台子/Meme｜focus:false｜links.x=https://x.com/Magepadfun｜Solana 全新发射台，官号在 12-20 上线当天自行预告并开放发币，属台子/Meme 类极早期可参与项目
- wildriftink｜Wildrift｜@Wildriftink｜打新｜focus:false｜links.x=https://x.com/Wildriftink｜官号发布了免费 mint 预告和完整时间表（12-21 OpenSea），正处于白名单申请和积分活动期，符合极早期条件且仍可参与
- shortyperps｜Shorty｜@shortyperps｜打新｜focus:false｜links.x=https://x.com/shortyperps｜官号 2026-12-20 新建仅有 2 条推文，自己宣布 Shorty 即将发射，且正在公开征集上哪个发射台；仍可参与，按新收录门槛收录。

## 观察 / 拒绝

- watch (2): @WhenXInk（官号预告 Forecasters NFT 即将在 Ink 上 mint，但 $WHENX 代币已上线交易，而且 mint 没有时间或白名单细则，暂列观察）, @shortyperps（12-20 刚创建的极早期官方账号称 launching soon，但尚未选定发射台，永续合约产品也仍要观察，因此先列观察）
- reject (9): @kobler_official（Bitget EU 高管的个人账号，只转发和点评新闻，不是项目官方推特）, @ecstacyxyz（Afro House 音乐活动线下票务号，无任何加密项目或打新要素）, @DogOfInk（$DOG 已于早前上线并涨了 176%，生态成熟，属于已发币老项目）, @duckingnator（1.1 万粉的个人交易与 KOL 账号，只点评 Ink、Base 和 Elysium，不是项目方）, @SolRanch（Solana 上的 Play-to-Earn 游戏，RANCH 已上线并持续举办赛事，按规则游戏类不收录）, @Kraktardio（$KRAKTARDIO 已在 7-8 月发行，官号自 8 月起停更，属于已上线老 meme）, @LooperLands（2023 年已上线、有上万条推文的老牌像素游戏；正在进行 NFT 抽奖，属于游戏类且并非新项目）, @nadochain（抗量子 PoW L1 已运行至 75 万+区块、挖矿与设备注册均已上线，属于既有项目，并非新发行）, @nadochain（主网长期运行（已到区块 75 万+)的 PoW 公链基础设施，早已发币上线，不属于极早期打新，且推文多为行业新闻点评。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3263)：ufNext=2114, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
