# RESULT R3677

- 时间：2026-12-29 22:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.848 -> 109.841 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 995 -> 1045 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=460, bytes=3070689)

## 新收录 (1 张)

- gemtoolsx｜Xeris GemTools｜@GemtoolsX｜打新｜focus:false｜links.x=https://x.com/GemtoolsX｜Xeris 链极早期项目（49 粉、8 推、2026-12-23 建号），自有 GEMDEX 工具并在 Xeris 发射台完成代币首发，CA 已公布、仍处极早期可参与。

## 观察 / 拒绝

- watch (2): @buidlrun（官号仅 4 天、31 粉，AI 建站+一键发币+创作者分成平台，但 $BUIDL 已于 12-29 22:23 CST 上线 pump（CA 已公布），属已发币，暂列观察等下一动作。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期代币发射台（63 粉、2026-11 建号），测试网已全面开放、可直接创建并交易代币，仍可参与。）
- reject (31): @TapNow_AI（AI 创意工具公司官号，推文全是创作者计划、订阅折扣与 AI 视频比赛，无代币、白名单或铸造预告，不属加密打新标的。）, @everygen（AI 剪辑工具官号，推文为 Claude+Everygen 收费教程引流，无自有代币、预售或白名单预告。）, @0zerocall（个人艺术家号（BAYC/MAYC），推文在谈论他人 @theeyesbtc 铭文与日常闲谈，非项目官号。）, @Abdulwasih01（个人号（8957 推、多为转推），仅转述 @SeismicSys 等他人项目，无自有发行或可参与额度。）, @Ariitoryt（个人 AI 短视频教程号，靠免费 Claude kit 引流变现，无项目、代币、白名单或官网。）, @ibraweb3（个人 KOL 抽奖号，为 @Inkidents、@DrowzyApesStory、@Nylum_xyz 等第三方项目发 GTD/FCFS 抽奖，非项目官号。）, @TheAntAcademy（2022 年创号、14.4 万推的 NFT 教育/数据媒体号，推文为他人 Genesis 系列 GTD 抽奖与联动，非新项目官方发行。）, @OmegaXReview（个人交易员吐槽号（4132 推），推文为行情感想与影评，无项目预告、铸造或白名单信息。）, @MOSS_Create（MOSS 生态 AI 视频创作工具官号，推文只讲 Kling/Seedance 功能、积分与圣诞活动，「Coming soon」指模型上线而非代币/白名单。）, @0xDaaa（中文个人打新/撸毛 KOL 号，靠 TG 群导流，非项目官号，无官方打新预告。）, @Treggs6（个人 KOL 号（自称 @Seedplex_io 成员），只转述 Launch to Seed 上别人项目，无官号自营打新预告。）, @HODLonAnubis（$HODL 已发币上线，推文只是换 logo、换 PFP、改官网，无新开盘或可参与打新。）, @OnChainGm（多链 faucet/跨链聚合工具（已上线基础设施），不是极早期仍可参与的打新项目。）, @Mojito_cx（中文链上交易员个人号，内容是复盘与被投项目点评，非项目官号。）, @flipwf（LAUNCHPAD 已成熟商用（FLIP V3 上线、$FLP 已发币并在多站挂牌），非极早期仍可参与的新台子。）, @AstraCoreGlobal（已上线的多链钱包/交易工具（非打新项目），仅转推第三方 $CALLDOG 白名单活动。）, @0xbai（中文个人打新/撸毛 KOL 号（靠 TG 群招新），非项目官号，无可参与的一手预售。）, @ForesealFi（$FSEAL 已于 12-28 在 Ink 上线，属已发币项目，非极早期可参与。）, @Anubis_Labs（AnubisChain 生态孵化器/资本机构，属基础设施与老项目，非极早期打新。）, @bittensor（Bittensor 为成熟 AI 网络，非极早期项目。）, @Reboottttttt（个人 KOL 号，非项目官号。）, @luciaprotocol（营销基础设施项目，已开空投与 TGE 计划，非极早期可参与打新。）, @Rocket_Swap_（AnubisChain 上 DEX，属基础设施/老项目，非打新。）, @Karlsen_Labs（Karlsen 为已上线 PoW 链与生态，老项目，非极早期打新。）, @spinor_（个人 KOL 号，非项目官号。）, @mynt_josh（个人 KOL 号，非项目官号。）, @dogdamassa（$DOG 社区/个人号，已发币老项目，非极早期打新。）, @ianai_lab（$DOG 社区中文内容号，只做行情和科普，属于个人 KOL，并非新项目发号，也没有可参与的 mint。）, @TangoTango（个人 $DOG 喊单号，全部是转推，没有原创内容，也没有任何项目预告。）, @Jova_Beta（个人号持续喊单 $DOG 的 Solana 桥接代币，$DOG 早已发行，没有早期 mint 机会。）, @BMCryptoSwe（BTC 数据记录个人号，只统计 $DOG 持有者与交易数，并非项目官号，也没有发行动作。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3678)：ufNext=1045, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
