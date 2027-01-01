# RESULT R3795

- 时间：2027-01-01 10:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 107.877 -> 107.875 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 661 -> 711 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=26 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=391, bytes=3000327)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @Treggs6（个人号（Seedplex 相关，反复推广 Launch to Seed 发射），非发射台官号；本条门槛下个人号不建卡，列 watch 待核 @Seedplex_io 官号是否仍在早期、可参与。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号且未 TGE（TGE 定在 Q1 2027），AI 营销协议已上线 closed beta 且 Season 1/Pre-TGE 空投活动进行中（至 1 月中旬），仍可参与，符合两条收录门槛。）
- reject (29): @BearGrizzzy（个人 KOL 返佣号，推文是 OpenSea/ink 邀请链接与「Mint/Earn」刷屏，非项目官方号，也无自身发射计划。）, @GeneralWeigs（个人 NFT KOL/社区长老号，只转述他人项目 mint（WEThBandits 等），主体不是项目官方号。）, @Digtownxyz（浏览器挖矿小游戏且代币已发币上线并重发 CA，按规则游戏与已发币上线两类均排除。）, @ashleywolf（开源社区开发者个人号，内容为 FOSDEM/GitHub 福利清单，与加密打新无关。）, @collectible（个人交易 KOL 号，内容是 Pump.fun 喊单返佣与自夸收益，非项目官方号。）, @Phil_Holland（SpaceX 员工个人号，侧项目为 iOS 离线 3D 工具，非加密打新官号。）, @coleJJ3（韩国 AI 创作者个人号，内容为 AI 视频教程与平台合作，无加密发射项目。）, @alexandrafted（个人 KOL/平台合伙人号，跨年推文为生活杂谈，无任何项目官方预告。）, @dougen_btc（Ordinals 收藏者个人号，推文为维权喊话与邀请码，非极早期新项目官号。）, @nft_brewer（个人链上研究号，评论他人已上线项目（RingsSOL 等），非项目官号也无早期可参与入口。）, @lean（官号时间线 0 条、无简介无官网，仅 411 关注/0 关注者，无任何官号预告或可参与入口，无法构成极早期收录线索。）, @sonsofsatoshi0（比特币 Ordinals 艺术合集，官号最新动态停在 6 月、已平静半年，无新 mint/预售预告，不属极早期仍可参与。）, @mrru5s3ll（悉尼个人开发者，发的是自研 AI 与桌面/客户端软件（Ares、Enyo、Gantry）及游戏，非加密打新项目、无 mint/预售。）, @hashdex（Hashdex 是成熟加密 ETF 资产管理机构（2 万关注、多年官号），推文为研报与在售产品宣传，非极早期打新项目。）, @EudemoniaCC（OKX Web3 增长负责人的个人 KOL 号，内容为 XLayer/OKX 直播与赛事宣传，无项目官号独立发售线索。）, @Astraluna66（占卜师/KOL 个人号，内容为行情心得与欧易广场推广，无项目方发售或预售信号。）, @liuxiaolin（仅 2 关注者、1 条 6 年前的「working」推文，无官网无简介，无任何项目或预告线索。）, @DennisFurrer（个人 builder 号推 Atlas Arena（Elysium 上的 PvP perps 合约对战），属规则硬排除的 perp 类，不按「Elysium 生态」收录，也无 mint/预售。）, @emnxmd（行情分析KOL个人号，仅点评、原创 TapeOut 主题内容，非项目官方账号，也无 mint 或预售可参与。）, @OhadBarta（StarkWare 员工个人号，只讨论 Starknet L1 设计细节，没有独立可参与的早期打新标的。）, @misaENFP（这是 OKX 品牌经理的 KOL 号，只发布直播、周边和活动福利，并非早期项目官方账号。）, @HausHoppe（个人艺术家号兼 OrdpoolSpace 创作者，最后更新在 9 月，仅发布 BTC 铭文和 OTS 工具内容，没有新的 mint 或预售。）, @thatgirl_rierie（这是非加密的娱乐内容个人账号，讨论综艺和追剧，与打新治理无关。）, @EMPEROR158519（这是 TapeOut 生态的个人创作者号，它所说的 Fusebox 电路已经上主网，TapeTape 也已经上线，因此不属于极早期、仍可参与的打新。）, @XRarchitect（这是 XR 和 AI 视觉设计的内容创作者，并非加密项目官方账号，也没有可参与的打新标的。）, @0nlySud（这是内容创作者，发布成人娱乐和博彩直播八卦来引流，并非项目官方账号，且没有打新内容。）, @xing8047（这是 TapeOut 生态的个人粉丝 KOL 号，原创只有 4 条，而且都是感慨性内容，没有项目官方账号属性，也不存在可参与入口。）, @dvaldesnyc（这是关注古巴政治评论的个人账号，与加密或打新都没有关联。）, @0x_in4nn（该账号是个人影片创作者或KOL号（21条中18条转推），并非 $BEM/TapeOut 官方推特，无 mint/预售等可参与动作，也不属极早期新项目官号，按规则不建卡。）
- 404/失效 (1): @Santa999
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3796)：ufNext=711, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
