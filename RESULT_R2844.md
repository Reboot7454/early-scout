# RESULT R2844

- 时间：2026-12-12 08:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 7.436 -> 7.275 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2983 -> 3033 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=427, bytes=3080995)

## 新收录 (2 张)

- qmsnetwork｜QMS Network｜@QMSNetwork｜挖矿｜focus:false｜links.x=https://x.com/QMSNetwork｜抗量子L1官方账号，Testnet 2仍可参与，挖矿激励与Builder计划第二期开放
- sotto-privacy｜Sotto｜@Sotto_Privacy｜Elysium 生态｜focus:false｜links.x=https://x.com/Sotto_Privacy｜Elysium官方隐私层项目，官号处于极早期并持续交付可用产品，仍可参与

## 观察 / 拒绝

- watch (2): @pandorfsol（个人开发者与做市账号，主要在推广他人的GIWA测试网项目，自身无新发行预告）, @ZeroKnownHQ（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain 上极早期官方项目（47 粉、2026-11 建号），自建 token 工厂并筹备发行 $ZKN v2，仍处可参与阶段）
- reject (30): @0xSunRun（个人KOL号，讨论Bittensor/AI基础设施，无自有项目或打新预告。）, @kaleb0147（个人号，仅介绍/转推Perle Labs，非自有项目官号。）, @Hector001X（个人玩家号，仅参与Tosheez白名单申请，非项目官号。）, @SarahSenobari（Black Forest Labs员工个人号，AI公司无代币打新。）, @X0nderi（个人dev分析号，点评他人代币，无自有项目。）, @BarmanPalak（个人号，转发推广AskSurplus，非自有官号。）, @0xcastle_chain（Solana审计师个人号，无打新项目。）, @stagedhappen（个人号推广已上线并已staking的$DOT平台，非极早期项目。）, @bladethechamp（零原创纯转推的degen回帖号，无可审内容。）, @AeoriDewa（个人号，多为转推及抽奖，无自有项目或打新预告。）, @influencebyYe（个人KOL账号，只推广他人项目与邀请链接，并非项目官方账号）, @crypto_ninjas（加密新闻媒体站，仅报道CAS20等资讯，非项目官方账号）, @playcambria（游戏已上线且$RSGP已发币并在多所交易，属已发行项目）, @BreathOfEstova（像素MMORPG游戏Public Alpha已上线运营，属游戏类不收）, @Dogepay_DRC20（$ÐPAY为已发行的DRC-20代币，市场平台已上线，非极早期）, @tavu_app（已上线的隐私聊天App（原XchApp改名），虽有coming soon但非链上打新发行）, @rwaperp（RWA永续交易平台已上线运营，且12月11日起进入reduce-only缩减模式）, @LayerZero_Labs（LayerZero 已发币上线（ZRO），官号仅发回购公告，属成熟项目非打新。）, @caleb_banister（LayerZero 联创个人号，闲聊为主，无新项目预告。）, @arilitan（前 LayerZero COO 个人号，仅两条日常推文，无项目预告。）, @amiasmg（QED 合伙人个人号，讨论 fintech/AI，非新盘官号。）, @QEDInvestors（风投机构官号，发布行业报告与直播，非可参与新盘。）, @Bakxys（LayerZero CBO 个人号，宣传已上线产品 ATLAS，无新盘。）, @blakecduncan（Alchemy 工程师个人号，讨论抗量子签名与政策，无项目预告。）, @LoopScale（Solana 借贷协议已上线运营并遭攻击，成熟项目非极早期。）, @HalseyHuth（PayBox 建设者个人号，偏 AI Agent 讨论，非项目官号。）, @PayBox（面向 AI Agent 的钱包产品已多端上线，成熟产品非极早期。）, @flarememecoins（Flare meme 币检查/解析类媒体号，无自有发行，仅做链上事实播报）, @newonpolsia（Polsia 平台播报其上第三方 AI 应用，非加密代币发行，无打新可参与标的）, @omniriskio（AI 加密风险情报/分析类基础设施，无代币发行或 mint 预告）
- 404/失效 (3): @Kaleb, @kingprodi, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2845)：ufNext=3033, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
