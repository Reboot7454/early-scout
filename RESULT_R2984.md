# RESULT R2984

- 时间：2026-12-15 06:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 6、Mentions 3 + 候选复核 60）
- GetXAPI: balance_total 22.273 -> 22.09 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 632 -> 682 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=70 nonNft=63 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2814981)

## 新收录 (1 张)

- inscrybedd｜Inscrybe｜@inscrybedd｜台子/Meme｜focus:false｜links.x=https://x.com/inscrybedd｜Solana铭文发射台Inscrybe官方账号在12-12创建、仅有6条推文，属于极早期；它先发布图片预告，随后宣布上线，用户可以铭文图片、视频、歌曲，并一键发币，仍可参与，因此将其收录为发行平台，并对其极早期的不确定性保持警惕。

## 观察 / 拒绝

- watch (2): @claylabsinc（12-14 新建官号连发多条视频预热、仅 5 关注者，但定位偏网页/游戏创作平台，无官网与代币或开盘线索，列观察。）, @useodall（12-14 新建、仅 4 粉且 0 条推文，只有域名与「A marketplace for intelligence」简介，官号未发声，按规则列观察不建卡。）
- reject (27): @llminscribed（官号已宣布 $iLLM 上线 pump.fun 并完成 DEX paid，属已发币上线，不符合极早期未开盘门槛。）, @kokos_p0v（个人生活账号（TikTok 链接、日常闲聊与自拍），无任何项目、代币或开盘信息。）, @realfi_co（2024 年老项目且已发币上线（USDrf/sUSDrf 市值 3.2M、已上 Euler），非极早期打新。）, @tsha444（个人账号（Theta Software 联创），仅 1 条原创推且为转推为主，无项目代币线索。）, @shiv_arcanist（个人号，主要讨论 AI 模型与个人观点并推广其个人项目 @tryarcanist，非打新官方账号。）, @richxphan（个人号（Takeover 创始人），内容为 AI 视频与创业/B2B 销售心得，无代币发行或开盘线索。）, @SchoenfeldTeddy（个人号（The Sentience Company 幕僚长），内容是数字分身产品与 AI 评测，非打新官号亦无发币线索。）, @0xcoconutt（个人号（RelayProtocol BD），日常随笔与生活内容，非项目官号，无任何代币或开盘线索。）, @bitflow（成熟的Stacks DEX项目，推文7500+、关注3.6万，交易、限量单和Points活动均已上线，不属于极早期、仍可参与的项目。）, @crypto_ninjas（这是加密新闻媒体账号，逐条报道CAS20、量子安全等新闻；它不是项目官方账号，因此按照规则，纯新闻与科普号不收录。）, @GraniteBTC（已上线的BTC抵押借贷协议，2023年创建，推文1700+，Points积分计划已运行，属于成熟项目，既不是极早期项目，也不具备仍可参与的空间。）, @LayerZero_Labs（LayerZero已经发行ZRO并全面上线，该官方账号仅发布了斥资1000万美元增持ZRO的公告，不属于极早期打新。）, @caleb_banister（LayerZero Labs联合创始人的个人账号，个人账号不收录。）, @arilitan（该账号是个人账号，用户是前LayerZero COO、现为投资人，内容以转推为主；它不是项目官方账号，也不包含打新信息。）, @VelarBTC（这是一个成熟的BTC DeFi项目，已发行$VELAR；2026年1月PerpDEX被攻击后停摆，目前只有公告，没有新开盘机会。）, @one_bns（Stacks上的BNS身份项目已经运营多年，推文3300+、关注1300+，属于成熟老项目，不是极早期打新。）, @amiasmg（QED Investors合伙人的个人账号，VC个人观点，并非项目账号，不收录。）, @QEDInvestors（老牌 fintech 风投基金官号，非打新项目，无任何代币/发行与参与入口。）, @Bakxys（LayerZero Labs CBO 个人号，仅转推与观点，非项目官号且 ATLAS 已上线。）, @ArkadikoFinance（Stacks 上老牌 USDA 稳定币协议，2021 年即上线，非早期无新发行。）, @blakecduncan（Alchemy 员工个人号，发技术观点与会议见闻，无项目发行。）, @LoopScale（Solana 上已上线借贷协议，遭攻击与恢复公告为主，非早期无新发售。）, @HalseyHuth（个人号（Moonpay/PayBox 员工 + 投资人），非项目官号，无发行信息。）, @PayBox（已上线多端产品（iOS/Android/Desktop/Web），4.5 万粉，非极早期无新发行。）, @omniriskio（AI 加密风险情报工具，属数据/分析类产品，非早期发射或可参与打新。）, @Borsa_HL（Hyperliquid 前端/Borsa 已运营至 brsPoints 第 22 周，成熟产品非早期。）, @ryanzarick（LayerZero Labs 联合创始人个人号，ATLAS/Zero 均已上线，非早期新发行。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2985)：ufNext=682, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
