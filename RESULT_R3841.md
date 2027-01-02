# RESULT R3841

- 时间：2027-01-02 09:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 104.27 -> 104.26 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2961 -> 3011 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=25 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2994584)

## 新收录 (1 张)

- whalesonink｜Whales (Ink Whales)｜@whalesonink｜打新｜focus:false｜links.x=https://x.com/whalesonink｜项目官方推特，6,666 供应免费 mint，官号已公布 2027-01-04 开盘且白名单可参与

## 观察 / 拒绝

- watch (2): @Treggs6（团队/个人号只发电币理念帖，官号未发 mint、预售或参与入口）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号确认 Pre-TGE 空投 Season 1 进行中、TGE 未到，仍可参与）
- reject (30): @kus_inaa（NFT 收藏者/Space 主持个人号，只点评他人 mint，非项目官号）, @NPC_68（空投/链上 alpha 研究 KOL，非项目官号且无可参与发行）, @lone13z（记录 AI 做抖音小游戏副业的个人号，与加密打新无关）, @AgentDrop（零推文、无简介无官网，无任何项目定位或预告内容）, @oslopraiz（自称 NFT 爱好者与大使的个人号，只喊他人项目，非官号）, @Twinspalace（搬运/整理他人 WL 的 alpha 聚合号，非项目自身官号）, @ATLASDegens（Ink 链 NFT 项目但 10-26 已开盘并售罄，属已上线老项目）, @jicapal（个人号（jica），内容为 AI/科幻随想，无任何项目发行）, @pinkpillco（行情文化内容媒体号，非可参与的打新/发行项目）, @ZKProofport（GIWA 上的隐私 ZK 基础设施/开发者工具，无代币发行或打新入口）, @MrKqyre（TapeOut 生态推广/工具号，TapTry 已上线，非新项目发行方）, @DogiDrc20（2023 年已公平铸造上线的 DRC20 老币，无新预售或 mint）, @kaleidoswap（RGB on Bitcoin 兑换扩展已主网上线开源，无代币或打新安排）, @xing8047（个人粉丝号，仅转推 TapeOut 内容，非项目发行主体）, @LiquidiumFi（已上线运营的跨链借贷协议，2026 年有实际借贷量，无新发行）, @sonsofsatoshi0（比特币 Ordinals 收藏已发行，官号停更半年，无新 mint 或白名单）, @iruletrenches（个人交易员 KOL，发 Solana meme 与 X Layer 观点，非项目发行方）, @GIWA_by_Upbit（Upbit 官方 L2 基础设施，非极早期打新项目，且主网未上线。）, @scout_sensei（产品发现榜单站，非加密打新项目，无官号内容。）, @ChadSamson__（新闻主播个人号，内容为政治宗教，非加密项目。）, @RebelAnts（已 mint out 的老 NFT 项目，非极早期。）, @justbrunoc（个人 KOL 号，内容为杂谈与工具推荐，非项目官号。）, @0xbrys（个人 KOL/投资人号，非项目官号，仅评论 GIWA。）, @z357z357（个人撸毛/球迷号，内容为抽奖与体育，非项目官号。）, @bitcoin2themars（TapeOut 生态个人 KOL 号，非项目官号。）, @uncommongoods_（DMT-NAT 已发币上线老项目，非极早期。）, @Riyad_X1（TapeOut 社区个人 KOL 号，非项目官号。）, @cryptolution101（他是拥有 25K 粉丝的 YouTube 主播兼链上数据分析媒体号，长期追踪 $DOG/Runes 等已上线资产，并非新项目官号，也没有 mint 预告，属于媒体/KOL 号，不收。）, @EMPEROR158519（他是 TapeOut 生态的个人内容创作者，账号简介写着 Crypto Analysts，发布的推文全是 TapeOut、Fusebox、TapeTape 的宣传视频和社区活动，没有自建项目，也没有 mint 预告，属于个人号，不收。）, @0x_in4nn（该账号粉丝 3422，原创推文仅 2 条，内容均为替 @bitcoin2themars/TapeOut 的 $BEM 做宣传并转发，属于个人社区支持者号，没有独立项目、官网或 mint 预告，因此不收。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3842)：ufNext=3011, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
