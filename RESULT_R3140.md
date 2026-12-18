# RESULT R3140

- 时间：2026-12-18 13:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 133.942 -> 133.781 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2198 -> 2248 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=92 nonNft=82 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=425, bytes=2922032)

## 新收录 (1 张)

- takkarapp｜TAKKAR｜@Takkarapp｜打新｜focus:false｜links.x=https://x.com/Takkarapp｜官号明确 Coming soon 并开放 waitlist（takkar.pk），账号极早期仍可参与，按新门槛收录。

## 观察 / 拒绝

- watch (3): @nftsupply（新建号 0 推文、10 关注，除名称外无官网、无项目定位、无任何官号预告或媒体内容，无法确认是可参与项目，仅列观察。）, @boboboro_roboto（2026-12-14 刚建的极新号，但 0 推文、无简介、无官网、无预告图片/视频，项目定位不明，只能列观察。）, @orisondev（有独立官网 orison.dev 与 @OrisonLabs 背书的官方开发号，但号内 0 推文、无预告也无 waitlist/mint 入口，参与方式未确认，先列观察。）
- reject (30): @snibbu_the_crab（Snibbu 是 2024 年就已上线的 Solana meme 币官方号（1675 条推文），并已推出 chop 终端，属已发币老项目，不在新收录范围。）, @RiolaAdri58499（个人生活号（3 条推文，内容是春晚红包视频），无项目定位、无官网、无任何打新线索。）, @MazeOfGains（Maze of Gains 是已运营多期、由玩家烧钥匙参与的链游（迁移 Ink 重开），属游戏/老项目，按规则不收录。）, @ivanidze404（Kate Ivanova 个人号，内容是旧金山转租、生活吐槽与 AI 心得，无项目主体与任何打新信息。）, @jsmarr（Joseph Smarr 是 Anthropic Claude Code 团队工程师的个人职业号，非项目官方打新账号。）, @SuperteamSG（Superteam 新加坡是 Solana 建设者社区与黑客松主办方，做活动和内容，不是可参与的早期打新项目官号。）, @ginnyxlo（Ginny Lo 是拼图品牌 Odd Pieces 创始人的个人商业分享号，与加密打新无关。）, @RamsesExchange（多链 DEX 老项目，已发币运行至 Epoch 56，非极早期、无新开盘可参与。）, @perptools（DEXTools 官方永续 DEX 已上线并登陆 LayerZero ATLAS，产品已运营、非极早期。）, @apeitwallet（已有成熟钱包 App、Launchpad 与交易比赛，2019 年老号，非极早期新项目。）, @crypto_ninjas（纯新闻资讯媒体号，报道行业事件，无自身项目或早期发行，CAS20 类纯解读不收。）, @robtmb1（个人主播/KOL 号推广已开盘的 meme（$CHILDREN、$Bear），非项目官方新发行。）, @caleb_banister（LayerZero Labs 联创个人号，更新零散，无早期新项目或可参与发行信息。）, @Bcrypto00（个人 KOL/喊单号，自述 dev 的 BABYCATE 等 meme 已开盘，非极早期项目官号。）, @arilitan（前 LayerZero COO 的个人号，内容为转推与生活分享，无早期项目或发行信息。）, @DogiDrc20（$DOGI 自 2023 年即已发行，持币 1.1 万+，属老项目，非极早期。）, @faceofsol（该账号是个人/KOL 账号 RaRa，不是项目官方账号；它虽然发布了「COMING SOON」，但指向的 mihao pfps 归属与参与方式都不明确，因此不符合官方账号预告的收录条件。）, @DEFADE_（该账号是已上线约两周的 Solana/EVM 信号与风险扫描工具，属于已发布产品，不是新的打新或挖矿机会。）, @0rxbt（该账号是 aixbt 创始人 rxbt 的个人账号，aixbt 是已上线老项目，因此不是新项目官方账号，也不是打新机会。）, @amiasmg（该账号是 QED Investors 合伙人 Amias 的个人账号，内容为 fintech/AI 讨论，与打新无关。）, @QEDInvestors（该账号是投资机构 QED Investors 的机构账号，发布 fintech 研报和播客，没有新代币发行或可参与入口。）, @Bakxys（该账号是 LayerZero CBO Simon Baksys 的个人账号，宣传已上线的 ATLAS，不是新项目，也不是极早期机会。）, @LayerZero_Labs（该账号是 LayerZero 官方机构账号，但只发布 ZRO 二级市场增持公告；ZRO 已上线，属于老项目，不是极早期新打新。）, @blakecduncan（该账号是 Alchemy 工程师 Blake Duncan 的个人账号，讨论 EIP、量子安全和账户抽象等基础设施话题，不是项目官方账号，也不是打新。）, @dumbnamenumbers（该账号是 Tom Lehman 的个人账号，他是 Facet 联合创始人、EIP-8182 作者；内容为隐私和以太坊升级讨论，Facet 属基础设施，不是极早期打新。）, @fiveoutofnine（该账号是个人开发者或研究员账号，内容为个人生活与数字趣谈，没有项目发行或可参与的早期机会。）, @punk4464（个人 KOL 号（vapeape.eth，Nouns DAO 玩家），只聊行情与治理，无项目官号预告、非早期可参与资产。）, @LoopScale（Loopscale 为已上线 Solana 借贷协议（2021 建号、app 已运营），属成熟项目而非极早期打新。）, @tarrence（Cartridge 联合创始人个人号，推文为生活与技术闲聊，非项目官号也无打新预告。）, @HalseyHuth（个人号（Moonpay 构建 AI、Superteam USA Ranger），内容为推荐与行业评论，无项目官号预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3141)：ufNext=2248, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
