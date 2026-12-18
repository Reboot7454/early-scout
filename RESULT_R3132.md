# RESULT R3132

- 时间：2026-12-18 09:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 135.407 -> 135.256 | spendUsdEst≈0.1370
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1798 -> 1848 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=90 nonNft=79 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=433, bytes=2929326)

## 新收录 (1 张)

- solanazaplabs｜Zap Labs｜@solanazaplabs｜台子/Meme｜focus:false｜links.x=https://x.com/solanazaplabs｜Solana 无钱包连接 LP 策略/AMM 项目官号，主网 Beta 刚上线、仍处在可参与阶段，账号极早期。

## 观察 / 拒绝

- watch (3): @nftsupply（官号 0 推文、无官网、仅 Discord #alpha-1 捕获，自己尚未开口，按门槛暂列观察不建卡。）, @Yucagg（官号已发声且有官网 yuca.gg，但仅发布 Solana MEV 分析看板（黑客松作品），无 mint/白名单/参与入口，属工具类，先列观察每轮重判。）, @WithPNL（0 推文、bio 空白，仅凭域名 withpnl.com 无法确认定位，官号未开口，列观察。）
- reject (30): @jsmarr（Anthropic 工程师个人号，内容是入职自述与行业闲聊，无任何项目/发射行为。）, @RiolaAdri58499（中文个人营销号，内容为红包/被封号闲聊，非项目官方账号。）, @clipsbyaditi（播客切片剪辑号，转载 AI/金融科技访谈，属媒体/KOL 型账号，非项目方。）, @kboysen（科技公关顾问个人号，内容为职场/生活随笔，与加密项目无关。）, @griffinjack（VC 投资人个人号，只发表观点评论，无项目官方预告。）, @VieiraWarg（零原创推文、仅转推的 KOL 型账号，无任何项目自述或参与入口。）, @jareddk（Anthropic 联合创始人个人号，发的是 AI 科研进展，与加密打新无关。）, @Tokenized99（Pi 社区个人推广号，反复刷多家手机挖矿 App 邀请码，非任何项目官号，也不是可参与的新发行。）, @DEFADE_（已上线约两周的多链代币扫描/信号工具，属分析平台而非可参与的新发行项目。）, @perptools（DEXTools 官方永续 DEX，已上线运营到 Season 2，粉丝 5.5 万，非极早期打新。）, @MynerBtcMining（MBTC 已在 Solana/Raydium 发币上线，靠重复营销话术招揽买盘，风险极高。）, @crypto_ninjas（加密新闻媒体账号，只做新闻聚合解读，非项目官方推特。）, @pandorfsol（个人 dev 账号，内容主要是 GIWA 测试网刷分推荐链接，不是项目官方推特。）, @robtmb1（KOL 的 $children 等 meme 已上 Pumpfun 发币并付 DEX，现推返佣码，非早期项目官号。）, @caleb_banister（LayerZero Labs 联合创始人个人号，长期零散闲聊，无任何新项目或打新预告。）, @influencebyYe（个人打新 KOL 号，转发 GIWA 测试网/BNB 免费 mint 等他人项目链接，非项目官号。）, @Bcrypto00（个人meme币开发者/KOL，代币已在Pumpfun上线并发CA，非新项目官号。）, @arilitan（LayerZero前COO个人生活号，无新项目或可参与发行。）, @DogiDrc20（DOGI为2023年首发的DRC-20老项目，已上线交易，非早期打新。）, @faceofsol（个人KOL号，meme言论加自有pfps，非可参与新发行官号。）, @0rxbt（aixbt/ubik个人开发者号，产品已上线，无新mint或早期发行。）, @amiasmg（QED合伙人个人号，VC观点内容，无项目发行。）, @QEDInvestors（老牌fintech风投机构官号，内容为行业报告，与打新无关。）, @Bakxys（LayerZero CBO个人号，LayerZero已发币成熟基础设施。）, @LayerZero_Labs（LayerZero Labs企业号，ZRO已上线，属成熟基础设施，非早期打新。）, @blakecduncan（Alchemy工程师个人号，技术讨论，非项目官方发行号。）, @dumbnamenumbers（个人号（0xFacet 联创、EIP-8182 作者）谈隐私与以太坊路线，非官号发新或早期 mint，属个人号口径不收。）, @fiveoutofnine（纯个人生活/技术闲聊号，无项目官号定位、无任何预告或可参与早期机会。）, @punk4464（NFT/KOL 个人号（nounsdao 支持者），推文为观点吐槽，无官号预告与极早期参与入口。）, @LoopScale（Solana 订单簿借贷协议，产品与多金库已上线运营（SMB、DAWN、Hylo 等），属已上线老项目，非极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3133)：ufNext=1848, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
