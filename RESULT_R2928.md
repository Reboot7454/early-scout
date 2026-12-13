# RESULT R2928

- 时间：2026-12-14 02:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 33.43 -> 33.265 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 949 -> 999 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=32 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2846813)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @LLMJunky（个人开发者/DevRel 号，发的是 AI 与体育闲聊和已发布工具 GooeyPi，没有新项目预告或可参与开盘。）, @rainyreece（前 Polygon 员工的个人号，内容为求职、Wordle 和 firecrawl 点评，无项目预告。）, @HoodRichies（NFT 收藏 KOL 号，转发的是已售罄的 @perpsonx 二级与抽奖，非项目官号且已过发行期。）, @TelcoinTAO（老牌 Telcoin 协会运营主体号，内容为年会与行业会议，无任何新发行或早期参与入口。）, @lanceyyan（AI 安全研究者的个人思考号，只发观点，无官号预告或可参与项目。）, @Temi_eo（摄影师/NFT 玩家个人号，转发 @perpsonx 已售罄铸造与抽奖，非官号且已过窗口。）, @edeyow（ZyperLabs 团队成员个人号，晒已上线产品的 mint 战况，无新项目预告。）, @lockstep_eth（收益率金库产品已上线并运行数月，属已上线 DeFi 基础设施，非极早期可参与发行。）, @quotemarkets（Quote 自 2025 年 1 月已上线运营的 prime broker 产品，非极早期项目。）, @nazarius_amb（链上期权内容创作者，做访谈与科普，非项目官号也无发行预告。）, @ajey_eth（个人号推广已上线的 Nyraa 永续 DEX，已上线基础设施/perp DEX，非极早期打新）, @LayerZero_Labs（老牌跨链基础设施，ZRO 已发币上线，非极早期）, @crypto_ninjas（新闻/研究媒体号，解读 CAS20 等资讯，非项目官号，不收）, @jorgjansen（个人号，分享芯片与数据记录、建个人应用，非打新项目官号）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号且老项目）, @arilitan（LayerZero 前 COO 个人号，几乎全转推，非项目官号）, @amiasmg（QED 投资人个人号，VC 视角，非项目打新）, @QEDInvestors（风投机构官号，发布研报，非项目方打新）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线基础设施，非极早期）, @blakecduncan（Alchemy 基建开发者个人号，讨论抗量子等，非打新项目）, @LoopScale（已上线借贷协议，非极早期打新，无新发行预告）, @HalseyHuth（个人号，讨论AI与PayBox开发，非项目官号打新）, @PayBox（已上线产品（AI钱包/卡），无新代币发行预告）, @omniriskio（AI风险分析工具号，无发行预告，且创建时间异常）, @ryanzarick（LayerZero CTO个人号，非项目官号发行）, @EkuboProtocol（已上线DEX，无新发行预告）, @OrdDropz（Ordinals市场/发射台，官号近期无新发行预告，仅转推）, @SteakhouseFi（机构级金库/咨询，已成熟运营，无发行预告）, @reservoir_xyz（金库产品已上线多月，无新发行预告）, @pecunfinance（$PEN已发币上线并有CA，属已上线老项目，非极早期）, @rgXser（个人艺术评论号，讨论Ordinals钱包安全与中心化问题，非项目官号也无任何打新/铸造预告）, @Zun2025（个人DeFi研究/安全分析号，点评他人项目与NEAR投资论点，无自有极早期打新或铸造）, @FiLnice8（ORE Dojo布道/建设者个人号，$ORE挖矿已于2025-10上线，属已上线老项目而非极早期可参与打新）, @Hammadbtc（Pressmarks创始人个人号，10,000枚已全部售罄属已上线完成项目，非极早期仍可参与的官号首发）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2929)：ufNext=999, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
