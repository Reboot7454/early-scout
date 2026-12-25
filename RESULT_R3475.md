# RESULT R3475

- 时间：2026-12-25 16:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.7 -> 114.696 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 246 -> 296 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2986229)

## 新收录 (1 张)

- goldenwhalevip｜Goldenwhale｜@goldenwhalevip｜台子/Meme｜focus:false｜links.x=https://x.com/goldenwhalevip｜官号明确预告 12/28 发行平台原生代币，极早期仍可参与。

## 观察 / 拒绝

- watch (1): @disastradotfun（AI工具类产品官号，非代币发行/打新，暂列观察）
- reject (32): @MichaelLevin（个人号，内容为本地AI硬件与招聘，无项目打新预告）, @rira20233（KOL/大使个人号，内容为推广与生活分享，无自有项目）, @drwasho（Kraken Wallet产品负责人个人号，非新项目官号）, @veskodmr（个人Collab Manager号，仅处理合作请求，无项目发行）, @chris_anm01（机器人公司核心贡献者个人号，内容为论文与行业观点）, @daemonwhore（无任何推文、无项目信息，无法判断）, @samspike_（个人号，内容为AI/艺术评论，无项目发行）, @PlayMintXYZ（游戏平台已上线并已发币，属游戏/老项目，按规则不收）, @ObtainBitcorn（已上线运行的挖矿/代币项目，非极早期未开盘）, @Tokenized99（个人挖矿返佣推广号，非项目官方推特。）, @DogiDrc20（2023 年已 fair mint 的 DRC20 老项目，非极早期。）, @zodl_app（Zcash 官方钱包已上线迭代，基础设施老项目，非打新。）, @AnubisLayer1（主网已上线成熟，属基础设施项目，非极早期。）, @Hannah_juzi（个人交易观察 KOL，非项目官方推特。）, @kaepora（密码学家个人号，非项目官方推特，无打新事件。）, @commonwarexyz（区块链基础设施库官号，无代币或预售预告，非打新。）, @Dialectic_Group（加密投资机构官号，非极早期打新项目。）, @hryhorii77（个人 builder 号，非项目官方推特。）, @PairSync（配对交易统计/数据接口产品，无任何代币发射或 mint 参与窗口，属数据基础设施而非打新。）, @Rocket_Swap_（2023 年即已上线运营的 DEX，无新代币发射或可参与的早期窗口，属老项目。）, @TransientLabs（2021 年成立的成熟 NFT 创作者平台，仅平台功能更新，无新 mint/流通窗口。）, @mb_abdul16990（个人社区成员号（非项目官号），且 MEE 已在 Flap 公平发射上线，非未开盘早期项目。）, @Avimanyutwt（个人号，内容为日常 meme 与转发，自称 stealth 但无任何项目发射或参与信息。）, @ai2humannetwork（AGI 任务验证类基础设施，代币 4 月起已在 Base 上线，且 10 月底后停更约两月，非极早期。）, @bitcoin2themars（个人 KOL 号，发布行情鸡汤与 BEM 喊单，非项目官方推特、无发射或参与窗口。）, @notveloxcity（个人部署者号，简介以“不买我部署就删推”诱导并挂钱包地址，风险极高且非项目官号。）, @Jiajia_OKX（OKX 社区大使/品牌经理个人号，发布活动宣传与行情科普，非项目官方推特、无早期参与窗口。）, @HODLonAnubis（$HODL 为已在 Anubis Chain 上线交易的 meme 代币社区号，无 mint/预售参与窗口，且规模极小。）, @xing8047（个人KOL号（星帅），内容为TapeOut/小孩哥等话题转评与游戏拉人推广，非项目官方号，无官方预告与可参与额度。）, @Willschips（芯片设计CAD公司partcl创始人个人号，讨论EDA/综合工具，无代币、无mint或预售，属基础设施类不入。）, @EMPEROR158519（自称Crypto Analysts的个人推广号，内容为TapeOut社区帖、交易所促销与抽奖转发，无自有项目官方预告。）, @Courtyard_io（Courtyard为2021年起运营的成熟RWA实体卡牌NFT平台，App与市场已上线、有活跃二级市场，不属极早期新收录。）
- 404/失效 (2): @Ernawaty1988, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3476)：ufNext=296, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
