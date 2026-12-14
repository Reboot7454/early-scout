# RESULT R2979

- 时间：2026-12-15 04:25 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 119（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 5、Mentions 1 + 候选复核 58）
- GetXAPI: balance_total 23.503 -> 23.345 | spendUsdEst≈0.1170
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 382 -> 432 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=16 nonNft=16 | keywordSentToDs=20 | nonKwSentToDs=9 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2834352)

## 新收录 (1 张)

- ratsonchain｜MASKED (Ordirats)｜@ratsonchain｜打新｜focus:false｜links.x=https://x.com/ratsonchain｜这是项目官方推特，MASKED 是免费开源的比特币 RGB 钱包，并带有 mint 发射台；优先名单仍在开放，可以提前 mint，属于极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @useodall（官号 12-14 刚建但 0 推文、无任何预告，仅官网与定位，本轮列观察下轮再判。）, @xlayer（该账号 0 条推文，无简介，只被第三方（@getsarf）提及，无法确认是项目官方账号，因此列为观察，不建卡。）
- reject (26): @0xcoconutt（个人号，内容为生活与观点漫谈，无项目预告也无任何可参与入口。）, @Topj33t（创始人为已上线数月的交易工具 ThePitApp 站台，属既有产品非极早期新发行。）, @tsha444（个人号（Theta Software 联合创始人），仅 1 条原创推文，与打新发行无关。）, @kokos_p0v（个人生活号，被 Discord #alpha-1 抓取但内容全为日常吐槽，无项目信息。）, @skysupersonic（Ordinals/Runes 个人 Maxi 号，仅行情观点评论，无自有项目预告。）, @solmimie（Phantom 员工个人号，内容为生活旅行，非项目官号且无发行预告。）, @qzxcle（Sentient 增长人员个人号，仅分享公司博客与开源指标，非项目官号、无发行预告。）, @HeliusReview（加密媒体/研报站，首篇发布后量子科普文章，按规则媒体内容号不收。）, @CoinIntelOrg（Kaspa 主题内容/研报号并推广 $CANDY，属媒体+KOL，非极早期新发行。）, @Poorboyai（Base 上已发币并运营的 AI agent 项目，非极早期打新，属老项目。）, @crypto_ninjas（加密新闻媒体号，仅科普解读 CAS20 等标准，非项目官号。）, @NoosProtocol（已发币并运行主网排放的 AI agent 结算层，属已上线老项目。）, @BrotherhoodDF（独立研究/评论号，非项目官号，无自身打新。）, @implAlexeyZubok（个人号，非项目官号，无自身打新。）, @remember_511（个人 KOL 号，仅评论 $ZKAS 等，非项目官号。）, @RetiumChain（已运行测试网并推进主网的 L1 项目，非极早期打新。）, @epayelysium（$EPAY 拍卖已结束并上线，非极早期可参与。）, @FelixWu88888（TapeOut 生态个人布道号，非项目官号。）, @MELANIESBASE（歌手粉丝账号，与加密无关，撞名 Elysium。）, @TapeAfeng（这是个人身份运营的 TapeOut 社区布道者 KOL 账号，不是项目官号，且 TapeOut 属于已上线项目，因此不收录。）, @aphrodeldotme（官方账号已宣布代币上了 DEX Screener 可交易，且项目定位是 AI 支付基础设施，不再符合仍可参与的极早期打新要求。）, @xing8047（这是个人账号，用于推荐 TapeOut 游戏或发行项目，不属于新项目官方推特。）, @0xHedgehood（项目从 2023 年起持续运营，v3 已上线 Robinhood Chain，属于成熟 DeFi 收益协议，并非极早期打新。）, @DX_VAI_（这是个人 KOL 账号，内容为 TapeOut 生态视频宣传，不属于项目官方推特。）, @EMPEROR158519（这是自称加密分析师的个人账号，主要发布 TapeOut 生态二创内容，并非项目官方推特。）, @zh（这是个人软件工程师账号，内容是自建 CLI 钱包与生活分享，并非项目官方推特，也不是打新项目。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2980)：ufNext=432, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
