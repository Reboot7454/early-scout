# RESULT R2781

- 时间：2026-12-11 00:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 123（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 17.826 -> 17.704 | spendUsdEst≈0.1210
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2950 -> 3000 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=25 nonNft=18 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=36)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=452, bytes=3510354)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @CalamariDEX（官号零推文，仅 Otomate 提到集成已上线，先列观察不建卡。）
- reject (26): @StevenGMaik（个人社媒增长营销号，内容为运营心得与行情段子，无任何项目预告或打新入口。）, @Chrisjjosephs（Autopilot 联合创始人个人号，产品已成熟运作，无非新打新动作。）, @TollyLabs（$TOLLY 已发币流通并持续销毁，项目7月即上线，不满足极早期仍可参与。）, @ej__rogers（4RC 联创个人号，时间线20条全为转推，无原创内容或项目预告。）, @lerassalazar（个人 KOL/CMO 号，内容为会议与生活社交，无项目预告或打新动作。）, @BrandonNeal（个人投资人/NGO 号，内容为宏观与 AI 讨论，无项目或预售线索。）, @0xburga（Gondi 联创个人号，Gondi 为已上线老项目，无新打新动作。）, @cornergirl999（电竞选手个人生活号，内容为日常与周边，无任何项目预告。）, @stateroot（时间线20条全为转推，无原创内容，属个人投资号。）, @RootwalletHQ（Solana 自托管钱包已于12月1日正式上线，属基础设施且无 mint/预售可参与。）, @wearejpegfrens（JPEG Frens 集合已上线，当前只是二级燃烧拍卖，不属于新项目打新。）, @instinct_xyz（Instinct 的交易产品已上线，没有 mint/预售信号，不属于极早期打新。）, @Sizemet（空号，无简介、无推文、无项目信息，无法判断。）, @HollowedNFT（Hollowed 已 sold out 并进入二级，不是仍可参与的极早期 mint。）, @Quotrons404（Quotrons 的 ERC-404 集合已上线并有二级成交，不符合极早期新收录。）, @Nodemonkes（NodeMonkes 是 2023 年老 Ordinals 项目，不属于极早期打新。）, @perptools（PERPTools 是 2024 年老项目且产品已上线，不属于极早期打新。）, @DX_VAI_（个人 KOL 号，主要发布 TapeOut/BEM 推广内容，不是项目官号。）, @otomate_trade（Otomate 发射台已上线并有集成，不是极早期的新发行项目。）, @EMPEROR158519（个人KOL账号，只转发和推广TapeOut/$BEM，不是项目官号，也没有自身可参与的早期铸造。）, @contractclaus（$CLAUS代币已上线并在持续销毁，NFT也已发行；Octopus Row只是给老持有人的入住权益，不属于早期可参与的打新。）, @Duskfallheroes（$RISE代币已在pump.fun上线，且属于游戏项目，按规则游戏与已上线代币不收。）, @blmario669（中文加密KOL个人号，只做行情与事件评论，没有自身发行的早期项目。）, @gldstnonchain（Goldstein基金已上线多只产品，TVL近200万美元，收入近10万美元，属成熟台子，不是极早期项目。）, @ixsfinance（2021年创建的老项目，$IXS与金库产品已在Robinhood链上线运行，不属于极早期可参与。）, @JunFengHuang5（个人号，内容为Ordinals老项目喊单，没有自身可参与的早期铸造。）
- 404/失效 (1): @SizemetApp
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2782)：ufNext=3000, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
