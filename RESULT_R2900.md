# RESULT R2900

- 时间：2026-12-13 12:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 37.719 -> 37.558 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2666 -> 2716 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=70 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=442, bytes=2992799)

## 新收录 (1 张)

- dlifexyz｜dLife｜@dlifexyz｜打新｜focus:false｜links.x=https://x.com/dlifexyz｜官号正式发布社区奖励 Season 01，明确免费 NFT/SBT 铸造、平台白名单、空投与代币预售，仍处极早期可参与

## 观察 / 拒绝

- watch (0): 无
- reject (30): @ScarabMeme（代币已发币上线并持续交易，发射台有百余币在运行，非极早期可参与打新窗口，搬新家预告无具体参与入口）, @RPTGx（个人交易/研究号，内容为对已上线代币 $octio 的持仓与叙事分析，无项目发行或打新入口）, @DarkAgent4584（ERC-8004 上的 AI Agent 工具号，仅做工具注册与评价功能，无代币、无mint、无白名单等任何发行入口）, @unlostmoney（资金找回/托管服务，将用户资产转入其托管地址并要求邮件验证，非打新项目且托管模式风险极高）, @Nico1_Fn（个人宏观/AI 观点号，无项目主体、无发行或mint预告）, @flrande（成分复杂个人号（生活/ACG/宏观/AI），无项目官号属性与发行动作）, @NullableX（个人宏观交易观点号，讨论美联储与美股，无项目发行或mint入口）, @Vincentqt03（外汇/宏观个人交易号，自述不提供任何投资建议，无项目发行）, @Gamearenahq（Celo 上小游戏平台已上线运营并支持 G$ 提现，属游戏类且非极早期发行窗口）, @DeVinci__Bot（Elysium 上的交易信号机器人，已上线运行，非极早期打新项目）, @RogueInfra（Zcash 矿池运营方，属挖矿基础设施，非打新项目）, @crypto_ninjas（加密新闻媒体号，仅科普解读 CAS20 等标准，不收录）, @LayerZero_Labs（LayerZero 官方已发币成熟项目，非极早期）, @caleb_banister（LayerZero 联创个人号，非项目官号）, @arilitan（LayerZero 前高管个人号，非项目官号）, @amiasmg（QED 投资人个人号，非项目官号）, @Payward（Kraken 母公司成熟金融集团，非极早期打新）, @QEDInvestors（风投机构号，非打新项目）, @AbsurdbunnyABSB（已发币老项目，推文为新闻搬运加喊单，非极早期）, @Bakxys（LayerZero首席商务官个人号，非独立早期打新项目）, @blakecduncan（Alchemy/前ZeroDev工程师个人号，基础设施方向非打新）, @LoopScale（已上线Solana订单簿借贷协议，成熟项目无早期机会）, @qivaliseu（欧洲银行联盟欧元稳定币，MiCA白皮书已发、2027才开放，非打新）, @HalseyHuth（Moonpay/Paybox产品成员个人号，非独立项目打新）, @PayBox（面向AI Agent的钱包/卡产品，已运营非早期打新）, @newonpolsia（聚合展示多个小微创业项目的资讯号，非单一早期项目）, @flarememecoins（Flare生态meme币数据/分析号，无代币首发）, @omniriskio（AI加密风险情报分析工具，非打新项目）, @Anchorage（成熟加密托管机构，非早期打新）, @RWA_xyz（RWA.xyz 是 2022 年就已上线的代币化资产数据聚合平台，近期只发合作公告和文章，没有 mint、预售或开盘预告，也不属于极早期、仍可参与的项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2901)：ufNext=2716, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
