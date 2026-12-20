# RESULT R3256

- 时间：2026-12-20 23:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 114（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 3、Mentions 1 + 候选复核 64）
- GetXAPI: balance_total 124.602 -> 124.48 | spendUsdEst≈0.1120
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1764 -> 1814 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=57 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2927796)

## 新收录 (1 张)

- use-robo｜Robo｜@use_Robo｜台子/Meme｜focus:false｜links.x=https://x.com/use_Robo｜极早期项目官号，官网明确：设计AI机器人并用pump.fun代币交易费购买真实零件，12-20高频图文预热且仍可参与。

## 观察 / 拒绝

- watch (2): @gmi_fun（Solana 上 P2P 卡牌 gacha 项目，官网与定位明确但官号零推文，暂无自身预告，先观察。）, @instarbuilds（极早期AI机器人实验账号，有官网和公开日志，但未发布mint/预售/候补等可参与入口，暂列观察。）
- reject (29): @ConstanceWaing（前FTX高管个人号，发言以宏观与行业观点为主，并非项目官方推特，也无具体新盘预告。）, @CPFClondonft（个人足球/NFT爱好者账号，转推与推广他人项目为主，不是项目官方推特。）, @0xd17（个人alpha分享/推广账号，转发并推广他人 mint 抽奖，不是项目官方推特。）, @Ugbuericsam（个人宏观/前沿市场研究员与Substack作者，非项目官方推特，无打新发射信息。）, @kraktdotfun（Ink 生态发射台，但 $KRAKT 已发行并上线 CoinGecko，已过极早期、不算仍可参与的新盘。）, @ultimateoba1（普通个人账号，原创仅两条转推链接，无项目介绍或可参与打新信息。）, @zanarchy15（个人玩家账号，主要参与 Cashmere 等项目任务与WL，并非项目官方推特。）, @0xnirel（perp.city 联合创始人个人号，产品尚未上线，属 perp DEX 非打新且不在明确 Elysium 部署范围。）, @clubmoonsol（moon.diy及pump.fun代币已上线并运行多月，属已发币老项目，不再收录。）, @0xmryan（个人账号，主要讨论个人观点与Spout产品宣传，不是项目官方打新账号。）, @Forma_Robotics（机器人RaaS基础设施项目，非打新发射或代币首发；且更新停滞并自述内部挑战。）, @fishindotfun（fishin.fun已发行pump.fun代币并上线游戏，属已发币游戏项目，不收。）, @Kvothe_Web3（个人开发者账号，做Solana客户端研究直播，非项目官方发行或mint账号。）, @AdamWeitsman（名人/KOL个人账号，主要发NFT收藏和赠品活动，不是早期项目官方推特。）, @MaestroBots（成熟多链交易Bot平台，Maestro One已上线并大规模运营，非极早期项目。）, @LayerZero_Labs（LayerZero Labs官方成熟项目，ZRO已发币，当前为财务公告，不属于极早期打新。）, @unseendotmoney（unseen已发$UNSEEN并运行交易与治理回购，属已发币上线项目，不再按新打新收录。）, @mlunghi2000（Liquid Labs 创始人的个人号，只推广自家 AI 交易产品的折扣码，没有新代币发行或预售活动。）, @OxSimpleFarmer（StonkBrokers 创始人的个人观点号，$stonkbroker 等代币已存在，SOLO Vaults 只是产品功能上线，不属于打新。）, @RenaudDUBOIS10（zknox 创始人个人技术讨论号，只谈后量子签名与 EVM SIMD，没有任何发行、预售或参与入口。）, @caleb_banister（LayerZero Labs 联合创始人的个人号，发帖稀疏且多为旧文，LayerZero 已是成熟项目没有新发行。）, @MrBlack4384（艺术家个人号，只说自己 @theeyesbtc 的 NFT 二级市场将要开始，不是早期一手铸造，无法参与。）, @Marcello_AI（multiscalar_ai 联合创始人的研究型个人号，讨论 AI 智能体的经济安全基准，没有代币发行或可参与入口。）, @arilitan（前 LayerZero COO 的个人号，原创帖只有 2 条且都是旧帖，没有任何项目预告或参与入口。）, @Transformer_gg（Transformer.gg 的官号只发 X 增长攻略等内容营销帖，没有代币发行、白名单或预售节点，不是打新标的。）, @CminerB0x（空投猎人和社区管理员个人号，只罗列第三方 free mint 名单并推广 NFT 平台，不是项目官号。）, @CambrianNetwork（链上数据基础设施项目，API 已上线且已有 a16z 等大额融资，插件只是 waitlist，不属于极早期打新。）, @amiasmg（Amias Moore Gerety 是 QED Investors 合伙人的个人 VC 号；官号近月（近几个月）只发 LinkedIn 和 AI 金融评论，无项目官号、无代币或 mint 预告，也无官号确认开盘时间，因此属个人号，不收。）, @AnubisLayer1（Anubis Chain 是 EVM 兼容 L1，推文自述已于四月主网上线，现推 2026 年度回顾与 2027 迪拜服务中心规划；项目已上线且属老项目（基础设施），按规则不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3257)：ufNext=1814, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
