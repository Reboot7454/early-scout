# RESULT R3833

- 时间：2027-01-02 05:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 104.76 -> 104.746 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2561 -> 2611 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=26 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=9 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2998113)

## 新收录 (3 张)

- wizexe｜Percolean｜@wizexe｜台子/Meme｜focus:false｜links.x=https://x.com/wizexe｜开发者本人官号推出极早期实验 Percolean（Solana 上 launchpad+perp 一体，公开 repo 可参与，verified build coming soon），属官方预告的早期项目。
- rectangle-fcty｜rectangle factory｜@rectangle_fcty｜打新｜focus:false｜links.x=https://x.com/rectangle_fcty｜极早期小号（tw=5、fwing=5）有独立官网与 onchain NFT 工具定位，并发布「something new this weekend」预告与图片，按极早期官号预告收录。
- halfbitonx｜Halfbit｜@Halfbitonx｜打新｜focus:false｜links.x=https://x.com/Halfbitonx｜极新官号（tw=2、fwing=1、fol=3）有独立官网与清晰定位，仅一条图文预告，按极早期纯图片预热官号必收规则收录。

## 观察 / 拒绝

- watch (4): @yvngxruddy2_0（自述建设 @tesserafi 且有官网，但推文全为观点/行情内容，无任何产品进展或可参与动作，暂观察。）, @lobby_ws（官网与产品迭代真实，但定位偏向 onchain 虚拟世界/多人游戏而非代币或 mint 发行，无打新类预告，暂观察。）, @ZKProofport（GIWA 生态 ZK 隐私基础设施，极早期官号，但属基础设施且无 mint/预售可参与入口。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，Pre-TGE 空投 Season 1 进行中且可参与，TGE 定于 2027 Q1，属极早期。）
- reject (22): @andres_lamothe（MoonPay 副总裁个人号，仅发稳定币/支付行业评论，无自有打新项目或 mint 预告。）, @edeyow（个人 NFT 狙击手/KOL 战报号，非项目官号，仅点评第三方 mint。）, @eliotpeper（小说作家个人号，与加密打新无关。）, @WeirdW3Nerd（KOL/设计师个人号，为第三方 NFT 发 GTD 抽奖，非项目官号且非自有发行。）, @Mcpee_xr（音乐人/艺术家个人号，发布单曲，非打新项目。）, @Treggs6（个人推特（Seedplex 相关个人号），非项目官方账号，无 mint/预售预告。）, @DogiDrc20（2023 年 3 月已公平 mint 的 DRC20 老代币，非极早期，仅做生态维护与公告。）, @kaleidoswap（BTC RGB 兑换基础设施已上主网开源，无代币/mint 动作，属成熟产品而非打新。）, @ShaolinSaga（免费 mint 已于数月前完成，现为持有者工具更新，非极早期可参与项目。）, @LiquidiumFi（已上线的跨链借贷协议（2026 年放贷 $5.83M），无代币发射或 mint 入口。）, @sonsofsatoshi0（内容停留在年中且仅为 NFT 宣传与问候，无 mint/预售预告，非极早期。）, @iruletrenches（个人交易员/KOL 号，内容为喊单与观点，非项目官方账号。）, @HQuarterma43504（个人账号发布历史/政治类内容，与加密打新无关。）, @Keya_9x（内容创作者/大使，仅转发解读 TapeOut 生态，非项目官号）, @DennisFurrer（个人开发者号，Arena 属 perp/游戏类，硬排除）, @MatthewChang（工业机器人公司高管个人号，与加密打新无关）, @scout_sensei（产品发现榜单网站，非加密打新项目，无任何推文）, @EMPEROR158519（TapeOut 生态内容/社区成员号，非项目官号）, @xing8047（个人信仰型账号，仅转发链接，无项目信息）, @uncommongoods_（DMT-NAT 已发行老项目，非极早期）, @0x_in4nn（个人号，仅转发 TapeOut 相关内容，非项目官号）, @cryptolution101（行情/新闻类 YouTuber 媒体号，非项目官号）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3834)：ufNext=2611, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
