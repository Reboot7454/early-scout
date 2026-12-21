# RESULT R3303

- 时间：2026-12-21 22:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 56（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 32）
- GetXAPI: balance_total 121.044 -> 120.952 | spendUsdEst≈0.0540
- smartFollow: {"calls": 17, "newHits": 7, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 997 -> 1047 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=7 nonNft=7 | keywordSentToDs=6 | nonKwSentToDs=10 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2896199)

## 新收录 (3 张)

- perpsbrokers｜Perps Brokers｜@perpsbrokers｜打新｜focus:false｜links.x=https://x.com/perpsbrokers｜官号明确发布 GTD 和 FCFS 申请链接与倒计时，项目极早期且仍可参与，按新收录门槛收录。
- thesheep-io｜The Sheep｜@thesheep_io｜挖矿｜focus:false｜links.x=https://x.com/thesheep_io｜官号定位清晰、有独立官网与 BNB Chain 挖矿机制，只用1条文章链接进行预热，仍属极早期，因此按挖矿类收录。
- riserxyz｜Riser｜@riserxyz｜台子/Meme｜focus:false｜links.x=https://x.com/riserxyz｜官号亲自宣布正在构建 Uniswap v4 发射台，下周发布文档，属于极早期发射台项目，因此按台子类收录。

## 观察 / 拒绝

- watch (4): @BlueInkDigital（只有1条预告视频推文、无官网、无参与方式或项目定位，fwing=15 未达纯视频极早期硬收条件，先列入观察。）, @mutationcode（官网和定位虽已具备，但官号 0 推文、未发出任何官方预告，因此只能列观察，不建卡。）, @qshift_ink（项目定位为 Ink 链上的发币平台，但官号 0 条原创推文、只有1条转发，没有自己发出预告，因此先列入观察。）, @xlayer（该账号零推文无简介，仅被第三方 WatchLink 提到，官号未发布任何自身定位或预告，暂列观察待核。）
- reject (9): @pgaff_digital（个人账号（O2O Capital 联创），内容是 RWA 和借贷观点评论，非项目官号，按规则不收。）, @SaikoHamster（2024 年老号、$SAIKO Runes 已上线发币的 Meme 项目，不符合极早期未开盘条件。）, @Prathama1995（个人 NFT 玩家和 KOL 账号，内容是参与他人 NFT 白名单与 Mint 的分享，非项目官号。）, @xyshimanto_og（个人 KOL 和抽奖号，大量 GTD 转发抽奖，非项目官号，按规则不收。）, @CryptoSocialsX（该账号发布 Crypto X 热门帖与传播量的数据看板，已有产品但属于媒体/数据服务，无 mint 或早期参与机会。）, @ManekiaiX（该账号是 Injective 生态的 AI 交易代理产品，已开放部署使用，属基础设施且无 mint 或早期参与窗口。）, @VibeCoinOnAnon（已发币的 Meme 营销号，长期日更狗狗币风日常贴，只有泛泛预热 @DogeOS 上线，无自身 mint 或可参与窗口。）, @INJ_Pass（该账号是在 Injective 上已上线的 AgentOS 钱包基础设施，7 月 free mint 早已结束，当前仅 Pro 原型集成，无新 mint 或早期参与机会。）, @axcess_finance（该账号是已有 DefiLlama 验证借贷数据的链上私募信贷基础设施，仅见面会后的泛泛「coming soon」，不符合早期打新标准。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3304)：ufNext=1047, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
