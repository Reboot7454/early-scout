# RESULT R3857

- 时间：2027-01-02 17:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 131（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 5、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 101.779 -> 101.131 | spendUsdEst≈0.1270
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 644 -> 694 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=27 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=371, bytes=2987283)

## 新收录 (2 张)

- linkaiapp｜LINK｜@linkAIapp｜打新｜focus:false｜links.x=https://x.com/linkAIapp｜极早期官号（tw=1）发布Ink链999角色GTD免费mint预告，仍可参与
- scrapperzxyz｜Scrapperz｜@ScrapperzXYZ｜打新｜focus:false｜links.x=https://x.com/ScrapperzXYZ｜官号自己在简介中公布「Free mint on @RobinhoodApp」，账号为 2026-12 新建的极早期项目号，仍可参与，按新门槛收录（无钟点不构成拒收）。

## 观察 / 拒绝

- watch (4): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号自营 Season 1 空投与闭测正在开放、TGE 定 2027 Q1，代币未上线仍可参与，属可打的预 TGE 项目。）, @SibleBD（是 Sible Network 的孟加拉区域社区号而非项目官方主号，且 $SIB 免费挖矿已运行多期，暂不建卡。）, @ZKProofport（GIWA 生态 ZK 隐私基础设施号的真实早期项目，但未公布代币、mint 或参与入口，仅列 watch。）, @1417_Paradigma（主体是 AI/链上观察型个人号，仅提到自建 Liberty 在 GIWA Sepolia 测试网的发射台，非官方极早期打新号。）
- reject (22): @0xwindy7（个人KOL号，内容为生活随笔与插件推广，非项目官号）, @PlayStonkville（P2E浏览器游戏且$VILLE已发币上线，属游戏类不收）, @PumpniteSol（游戏类项目（pumpnite.lol 岛屿射击游戏），按规则游戏不收）, @TheWirehouse（$QWIRE已在Pumpfun开盘交易，属已上线老项目）, @BoomtownBarons（仅转推无原创，官网未上线，无独立可参与信息）, @playstayup（小游戏类项目（落板子minigame），代币已发CA，游戏类不收）, @tinyworldsapp（8x8世界构建工具/游戏类，代币已发CA，游戏类不收）, @kingelliot22（个人KOL/CM号，内容为转推与项目推广，非项目官号）, @LM_S1R（SIR链上meme币，已183K持有人，属已上线meme非极早期）, @sonsofsatoshi0（Sons of Satoshi 是 2024 年起已在 Magic Eden 流通的 Ordinals 系列，早已上线，不属极早期打新。）, @D3lMundos（The Del Mundos 的 10,000 件 NFT 已于 2026 年 1 月发行完毕，目前是 RWA 版次与音乐内容运营，非极早期。）, @DogiDrc20（$DOGI 是 2023 年 3 月首个 DRC20、21M 已公平铸造完毕的老项目，非极早期打新。）, @TheSuitedApes（2024 年起运营的 NFT+RWA 生态号，Suited Wallet 等产品已上线，属存量项目而非极早期打新。）, @interlinkAg（账号为个人大使/社区号（轩轩/interlinkAmbassador），非 InterLink Labs 官方推特，且 $ITLG 移动挖矿已运行多期。）, @scout_sensei（无任何推文与链上动作，是产品发布榜单网站，非加密打新且无可参与入口。）, @uncommongoods_（DMT-NAT 已被矿池分发给矿工、属既有资产加科普宣发，非极早期可参与打新。）, @0x_in4nn（个人创作者号，仅发布 TapeOut/BEM 剧情短片，非项目官方推特。）, @xing8047（个人观点号，19/20 为转推、原创仅两句感叹，非项目官方推特。）, @edeldotfinance（产品已上线交易且 2 万粉一年多号，属已落地 DeFi 基础设施，非极早期。）, @EMPEROR158519（个人/社区创作者号，代发 TapeOut 生态作品视频，非任一项目官号。）, @xlayer（无推文空简介的仿冒占位号（官方为 @XLayerOfficial），无任何项目信息。）, @learn（NathanLands 旗下科普图文号，内容为科学史，与加密打新无关。）
- 404/失效 (1): @Lift
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3858)：ufNext=694, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
