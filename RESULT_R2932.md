# RESULT R2932

- 时间：2026-12-14 04:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 32.728 -> 32.563 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1149 -> 1199 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2852923)

## 新收录 (3 张)

- trychaosapp｜chaos｜@trychaosapp｜Elysium 生态｜focus:false｜links.x=https://x.com/trychaosapp｜Elysium上无需许可代币发射台，官号极早期且发布预告视频与限500地址、两小时关闭的参与窗口
- baphometmeme｜Baphomet Meme｜@Baphometmeme｜台子/Meme｜focus:false｜links.x=https://x.com/Baphometmeme｜官号自宣“准备发射”，RothSol 首个 meme，极早期仍可参与，有独立官网
- brilhante-art｜Brilhante｜@Brilhante_art｜打新｜focus:false｜links.x=https://x.com/Brilhante_art｜官号极早期，Freemint 申请已开启，699 枚免费 mint soon，符合早期官号发预告即收

## 观察 / 拒绝

- watch (1): @makinafun（机器人链上市场项目极早期，但官号仅行业分析无mint/上线预告）
- reject (30): @lanceyyan（个人AI安全研究者账号，无任何项目打新或代币预告）, @Temi_eo（摄影师个人号，仅参与他人mint与抽奖，非项目官号）, @edeyow（ZyperLabs成员个人号，讨论他人mint，非项目官号）, @zorkary（Dragonfly招聘负责人个人号，无项目打新内容）, @matto__matto（艺术家个人号，无项目打新预告）, @j_mart（前Coinbase成员个人号，讨论AI与行业，无打新）, @asiangirlintech（个人科技博主，线下活动内容，无打新）, @tcoratger（以太坊基金会研究员个人号，技术讨论无打新）, @crypto_ninjas（纯新闻/媒体解读号，非项目官号，不属打新对象）, @caleb_banister（个人号，LayerZero Labs 已上线基础设施，非极早期打新）, @arilitan（个人号，前 LayerZero 高管，非项目官号打新）, @amiasmg（VC 投资人个人号，非项目官号打新）, @QEDInvestors（VC 机构号，非可参与的打新项目）, @Bakxys（个人号，ATLAS/LayerZero 已上线，非极早期打新）, @LayerZero_Labs（已发币上线的跨链基础设施官号，非极早期打新）, @blakecduncan（个人号，Alchemy 开发者，非极早期项目官号）, @LoopScale（已上线运行的 DeFi 借贷协议，非极早期打新）, @HalseyHuth（个人号，非项目官号，无新项目打新预告）, @PayBox（产品已上线运营，基础设施，无新发币/打新预告）, @newonpolsia（平台账号播报新用户，非加密打新官号，且粉丝与推文量巨大非早期）, @ryanzarick（LayerZero 联合创始人个人号，项目已成熟上线）, @EkuboProtocol（Starknet 上已上线成熟 DEX 基础设施）, @OrdDropz（NFT 发射/市场平台已上线运营，非极早期新项目）, @SteakhouseFi（机构级 DeFi 金库/咨询，已成熟运营）, @reservoir_xyz（收益金库产品已上线运营数月，非极早期新项目）, @rgXser（个人创作者账号，讨论 Ordinals 安全话题，非项目官号）, @FantasyWhales（行情解读机器人账号，非项目官号，非打新）, @Hammadbtc（个人创作者号，Pressmarks 已 10,000/10,000 售罄，非极早期可参与）, @perptools（已成熟运营的 perp DEX（DEXTools 官方），非极早期打新项目）, @zh（个人开发者账号，非项目官方打新号）
- 404/失效 (2): @marygooneratne, @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2933)：ufNext=1199, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
