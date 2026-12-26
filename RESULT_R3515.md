# RESULT R3515

- 时间：2026-12-26 12:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 132（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 114.143 -> 114.141 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2246 -> 2296 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=21 nonNft=20 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2994644)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @kerlve（以“we”口径放出 itia genesis 12/29 21:00 CST 在以太坊 OpenSea 发射细节，但账号为内容创作者/0xMiden 贡献者，未核实为项目官号，先列观察。）
- reject (28): @Mahoragapolymat（个人 Vibe coding/Agent 工程师账号，无项目定位、无 mint 或预售，原创仅 2 条。）, @wslhca（个人 NFT 收藏/刷邀请号，只在转发他人项目邀请码，非项目官号，无法按官号口径建卡。）, @astra_hood（Astra 已完成 mint 上线（持有者已编号 #140），属已上线项目，近期内容多为替别人抽奖，不符合极早期仍可参与。）, @offixialOlawale（个人 NFT 玩家/KOL 号，内容是晒图与喊单，非项目官号，仅签名了 BlockBond 白名单。）, @dilgsy（BAYC 持有者个人收藏号，讨论蓝筹 NFT 与入坑 Chimpers，无任何项目 mint 或预售信息。）, @skizdidlyidler（个人号（@Gecoveau 创始人），近期多为政治吐槽，仅一条无内容的“Coming soon!”，无项目官号与可参与入口。）, @bercankilic（AI 创始人个人号（@microagi/@joinshift），推文为 AI 观点与 500 万小时视频数据采购，属基础设施/招聘，无代币预售或 mint。）, @Dev_Astral_（个人链上研究员号，内容为 $ZKORE/four.meme 已上线代币喊单，非项目官号，无早期参与入口。）, @PumpDotFunGuy（NASA 工程师个人号，与 pump.fun 同名蹭梗，仅 1 条换头像原创，无项目信息。）, @launch（老牌加速器/基金机构号，非极早期打新项目，且非项目官号。）, @TheCryptoPills（已上线多年的NFT艺术合集，非极早期项目。）, @deadpouule（个人号，推广已上线的hookitfun平台，非极早期新项目官号。）, @AnubisLayer1（主网已于4月上线、交易量庞大的成熟L1，非极早期。）, @Zibitechfun（Solana后量子安全基础设施，已宣布live，属基础设施类且非打新。）, @Rafacampos271（$DOG社区粉丝个人号，非项目官号，且$DOG已上线。）, @MichaKlein1（艺术家个人号，非项目官号，CryptoPills已上线多年。）, @Jova_Beta（$DOG社区粉丝个人号，非项目官号，代币已上线。）, @ThaCryptoSaiyan（加密说唱音乐人个人号，非项目官号，非打新。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新无关。）, @Avimanyutwt（该账号是个人号，bio 只写 building in stealth mode，推文只有 Devin 优惠、求职和吐槽，没有项目官号和打新预告。）, @3d_punk（该账号是 NFT 画师个人号，只发表行情和随笔；10 月的 Phase 2 白名单是旧帖，也没有项目官号在预告。）, @BruceBlue（该账号是个人 KOL，内容为 AI Agent 技术长文和 TapeOut 生态观察，不是项目官方号，也没有 mint 预告。）, @YokaiCapital（该账号自称 quant，是行情喊单号，没有 mint 或白名单入口；Solana Classic 属于已经启动的叙事，不是极早期发行。）, @EMPEROR158519（该账号是个人社区成员或 KOL，内容为 TapeOut 生态清单、抽奖和 Chipet 游戏介绍；游戏和生态盘点不属于收录范围。）, @GrimaceAlpha12（该账号是全职 degen 个人号，近期推文基本都是在 @ 别人，没有项目官号内容和参与入口。）, @xing8047（该账号只转推，推的是游戏“烈日王城”的拉人和充值裂变；游戏和资金盘招募不属于收录范围。）, @Jiajia_OKX（该账号是 OKX 社区大使或品牌经理的个人号，内容为直播抽奖和 X Layer 科普；它不属于新项目，也没有 mint 预告。）, @dogdatabtc（DogData 是 Bitcoin 上的 DOG 数据终端和 DOG CITY 活动号，$DOG 已经上线，属于工具或游戏，不是极早期可参与发行。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3516)：ufNext=2296, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
