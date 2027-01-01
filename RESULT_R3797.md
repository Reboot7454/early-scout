# RESULT R3797

- 时间：2027-01-01 11:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 133（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 107.833 -> 107.831 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 761 -> 811 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=24 nonNft=23 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=9 | dsFallback=false
- docsSynced: true (candidates=391, bytes=3000672)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目自己的官方推特已确认，$LCI Pre-TGE 空投与 Season 1 仍在进行（至 1 月中），封闭 Beta 也可申请，TGE 定于 2027 Q1，属于极早期且仍可参与的项目。）, @Treggs6（该账号是 Seedplex 创始人的个人号，本轮推文只在讨论 Launch to Seed 发射模式与已发项目 @Gableguardians，未见 @Seedplex_io 官号确认的新一轮开盘或白名单入口，因此按规则不建卡，待官号公告后再重判。）, @lean（官号时间线 0 条、无简介无官网、fwing=0，仅关键词命中台子/Meme，缺乏任何项目存在或仍可参与的证据，本轮重新判断后仍列观察，不建卡。）
- reject (26): @BearGrizzzy（个人KOL号，推文全是OpenSea/ink推荐链接与空投搬运，并非自有项目的官方账号；该账号创建于2017年，不属于极早期账号。）, @GeneralWeigs（个人NFT社区玩家，内容为祝贺他人mint和社区互动，无自有项目与开盘预告。）, @Digtownxyz（这是Solana浏览器挖金小游戏的官方账号。它虽然极早发布预告，但属于游戏，而且已经发行代币并重新部署上线，不符合新收录条件。）, @ashleywolf（GitHub开源社区个人账号，内容为公共领域日、维护者资助与AI客服清单，与加密打新无关。）, @collectible（个人交易KOL，推文是Pump.fun返佣喊单，并推荐买币；无自有项目官方预告。）, @Phil_Holland（SpaceX相关个人开发者账号，内容为Grok模型与个人3D应用TestFlight，无加密打新项目。）, @coleJJ3（韩语AI视频创作者个人账号，内容为Newtake创作者活动与AI视频提示词，非加密打新。）, @alexandrafted（个人KOL账号，自称OKX、Kick合作伙伴，推文为生活感悟与跨年内容，无项目预告。）, @dougen_btc（个人Ordinals收藏者账号，OrdsBot为已上线老项目，推文为收藏动态与推荐码，非极早期新项目。）, @nft_brewer（个人meme交易KOL，推文为RingsSOL等二级项目喊单与分析，并非项目官方账号，无mint或预售预告。）, @sonsofsatoshi0（这是比特币 Ordinals 老项目，最新推文是 2026 年 6 月的宣传贴，既没有新预告，也没有可参与窗口，因此不属于极早期。）, @mrru5s3ll（该账号是个人开发者的产品推广号，内容为 Gantry、Ares、Enyo 等 AI 与家居自动化独立 App 及自研游戏，与加密打新无关。）, @EudemoniaCC（该账号是 OKX 员工个人 KOL 号，推广 OKX DEX 与 X Layer 活动，属于大厂内部推广，并非某个极早期项目的官号，且仍可参与的入口不在该账号。）, @Astraluna66（该账号是 OKX 广场创作者、占卜类个人 KOL，内容为行情感慨与直播抽奖，没有项目官号或其自身的打新预告。）, @liuxiaolin（该账号只有 2 个粉丝，唯一一条推文是 2009 年的「working」，没有任何简介、官网或项目信息，属于无内容账号。）, @EsportesCNN（这是 CNN 巴西体育新闻官方媒体号，内容是足球、NFL 等体育报道，仅被关键词误命中，与加密打新无关。）, @DennisFurrer（该账号是 Hyperliquid 生态个人开发者号，推广的是 Elysium 上的 PvP 永续合约项目（perps），按规则 perp 类项目硬性排除，而且账号属于个人号，不是项目官号。）, @bitcoin2themars（TapeOut 生态 KOL/个人号，非项目官号，无新开盘可参与）, @dvaldesnyc（政治评论个人号，与加密打新无关）, @xeriscoin（已发币上线主网并开放 XerisPad 发射，非极早期）, @HausHoppe（比特币 Ordinals 老项目创作者，非新打新）, @EMPEROR158519（TapeOut 生态个人/社区号，非项目官号）, @XRarchitect（设计/XR 个人号，与加密打新无关）, @xing8047（TapeOut 生态个人 KOL，非项目官号）, @0x_in4nn（TapeOut 生态个人号，非项目官号）, @misaENFP（OKX 品牌经理/KOL 个人号，非项目官号）
- 404/失效 (1): @Santa999
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3798)：ufNext=811, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
