# RESULT R2898

- 时间：2026-12-13 11:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 38.067 -> 37.902 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2566 -> 2616 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=85 nonNft=76 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=2 | dsFallback=false
- docsSynced: true (candidates=442, bytes=2993813)

## 新收录 (2 张)

- coldprivacy｜Cold ($COLD)｜@ColdPrivacy｜Elysium 生态｜focus:false｜links.x=https://x.com/ColdPrivacy｜Cold 是官方账号，已明确部署上线 Elysium，并自行预告 $COLD 即将发射，属于极早期且仍可参与。
- runeswap1｜onlyup.fun / $UP (RuneSwap)｜@RuneSwap1｜台子/Meme｜focus:false｜links.x=https://x.com/RuneSwap1｜官号亲自宣布新 meme 发射台 onlyup.fun 与首发 $UP 在 Meteora 公平发射，极早期仍可参与。

## 观察 / 拒绝

- watch (1): @DarkAgent4584（这是基于 ERC-8004 的 agent 工具/注册表，虽然极早期且有官网，但没有 mint、白名单等可参与入口。）
- reject (29): @eCalmAlpha（这是一个以 NFT 作为门槛的社区交易群，推文内容全部是推荐交易所和机器人，没有发行新代币或铸造新资产的安排。）, @0xKATYA（这是 Tempo 团队成员的个人号，只做稳定币叙事宣传，没有发行新代币的计划。）, @RPTGx（这是个人账号，在撰写 $OCTIO 等既有代币的链上持仓分析，并非项目官方推特发布的打新内容。）, @unlostmoney（unlost.money 是替用户找回遗失资金的托管服务，不发行代币，也不属于打新项目。）, @Nico1_Fn（这是个人账号，发布宏观、AI 与美联储政策长文，不发行投打新内容。）, @flrande（这是个人账号，简介自述为生活、ACG 与宏观内容，未涉及任何打新动作。）, @NullableX（这是个人账号，只做美联储与市场结构解读，没有项目方发布代币或铸造资产的动作。）, @Vincentqt03（这是个人账号，只做外汇交易与政经随笔，既不发行项目也不发布打新预告。）, @RogueInfra（Zcash 矿池已上线运营并主打费率优惠，属成熟挖矿服务，非极早期可参与打新。）, @DeVinci__Bot（已成型的 Elysium/Robinhood Chain 打点机器人，日更战绩复盘，无新部署或发射预告。）, @BreathOfEstova（Monad 上已公测的像素 MMORPG，按规则游戏类不收。）, @crypto_ninjas（加密新闻资讯站，仅科普解读 CAS20 等标准与行业新闻，无自有打新项目。）, @LayerZero_Labs（LayerZero Labs 官方公司号，仅披露增持 ZRO，非极早期新项目。）, @caleb_banister（LayerZero Labs 联创个人号，闲聊为主，无项目发射预告。）, @arilitan（个人号，前 LayerZero 高管，推文为转发与生活内容，无发射线索。）, @amiasmg（QED Investors 合伙人个人号，风投观点内容，无项目发射。）, @Payward（Kraken 母公司，持牌金融集团，属成熟机构而非极早期项目。）, @QEDInvestors（全球fintech风投机构官号，非打新项目，无mint/预售/参与入口）, @AbsurdbunnyABSB（$ABSB合约已部署上线，推文为BTC行情新闻拼接软推自家代币，非极早期可参与项目）, @Bakxys（LayerZero CBO个人号，非项目发行官号，无打新内容）, @blakecduncan（Alchemy工程师个人号，非项目发行官号，无打新入口）, @LoopScale（已上线DeFi借贷协议，非极早期项目，近期还发生安全事件，无打新入口）, @qivaliseu（银行联盟发起的欧元稳定币，属基础设施，仅对合作方开放，公众2027年才可参与）, @HalseyHuth（MoonPay/PayBox从业者个人号，非项目发行官号，无打新入口）, @PayBox（已上线多端AI Agent钱包/支付产品，属基础设施，非极早期打新）, @newonpolsia（AI应用构建平台的自动播报号，刷用户项目上线，非加密打新）, @flarememecoins（Flare meme币分析查询工具，非发行方，只说事实无打新入口）, @Anchorage（Anchorage Digital 是成熟合规托管机构，非极早期打新项目，官号无任何 mint/预售预告。）, @omniriskio（AI 加密风险情报分析工具，属基础设施/数据产品，非打新项目，官号无 mint 预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2899)：ufNext=2616, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
