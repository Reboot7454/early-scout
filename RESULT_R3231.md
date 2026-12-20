# RESULT R3231

- 时间：2026-12-20 10:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 100（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 2、Mentions 3 + 候选复核 48）
- GetXAPI: balance_total 126.433 -> 126.333 | spendUsdEst≈0.0980
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 514 -> 564 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=16 nonNft=16 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2943883)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模组化代币发射台，官号连续发布产品预告视频且仍可参与，属极早期发射台。）, @yoi_doge（builder个人账号，推文仅泛泛宣传 DogeOS，未出现 @packswap_xyz 的产品预告、参与入口或任何可执行动作，不足以建卡。）
- reject (22): @mecalor0x（个人NFT交易/翻卖账号，内容为转发和点评他人mint，并非项目官方号，不符合新收录门槛。）, @Invent_A_Story（个人NFT收藏/艺术家账号，仅转述和观察其他项目，不是项目官方号。）, @0x_socratic（个人开发者账号，主要宣传@noir_wallet隐私钱包基础设施，并非新代币/打新项目官号。）, @csp88g（个人增长/运营账号，为@noir_wallet和@rhea_finance做宣传，不是项目官方发行号。）, @0xBANDAL（个人KOL/社区账号，主要转发Monad相关内容，不是项目官方号。）, @wormandwalnut（个人AI艺术账号，发布Midjourney图片，不是加密项目官方号，也无mint/预售线索。）, @VerticalxAI（AI硬件工程公司招聘号，非加密打新/代币预售项目，无mint或链上发射预告。）, @peterdolan（VerticalxAI创始人个人号，发布融资与招聘内容，非独立加密打新项目官号。）, @authenticexit（个人创始人账号，近期内容陈旧且无新项目mint/预售，非极早期项目官方号。）, @worglprotocol（官号虽新，但WORGL代币已在Solana上线运行并有钱包/金库，属已发币上线项目，非可参与极早期打新。）, @Sei（简介自称非加密相关，时间线仅 20 条转推且无原创，无项目线索。）, @daoviet1983（Pi Network 社区转推号，零原创，仅社区宣传，非打新项目。）, @Nguyet888888（越南 Pi-GCV 社区成员号，内容为线下社区活动感言，无项目首发。）, @LinMinhPiG7s79（Pi-GCV 联盟公告号，内容为社区警示通告，无新项目或可参与机会。）, @Phuocdientyphu（Pi-GCV 线下俱乐部宣传号，内容为开业与章程，非加密打新项目。）, @PharaPrada72322（泰国 Pi Network 社区 KOL，仅转述 Pi 社区新闻，无新项目首发。）, @ohalo（农业生物科技公司（杏仁、草莓育种），6 条推文全为农业新闻，与加密无关。）, @Swedish_uranium（铀/白银/黄金矿业行情媒体号，非加密挖矿或打新项目。）, @xing8047（个人 KOL 号，推广 Tape 游戏烈日王城并带返佣链接拉充值，非项目官号。）, @speeddialtv（科技新闻周播节目（YouTube/Spotify），内容为 AI 话题访谈并由 De'Longhi 赞助，非加密发射或可参与打新项目。）, @EMPEROR158519（KOL 个人号，内容为 TapeOut Builder Camp 资助活动与社区宣传，属生态活动/基础设施宣传，不是可参与的新项目首发。）, @xlayer（零推文、零粉丝关注、无简介无官网的空壳账号（仅被 OKB 观察链接引用），无法确认是项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3232)：ufNext=564, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
