# RESULT R3469

- 时间：2026-12-25 13:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 114.756 -> 114.755 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3063 -> 3113 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=32 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2993056)

## 新收录 (2 张)

- ryoshitokensol｜Ryoshi Token｜@Ryoshitokensol｜打新｜focus:false｜links.x=https://x.com/Ryoshitokensol｜新号极早期，官号自称$SHIB创始团队并已锁定Solana pump ticker，官网/网站预告中，仍可参与。
- riptidemarket｜Riptide｜@RiptideMarket｜Elysium 生态｜focus:false｜links.x=https://x.com/RiptideMarket｜该项目是 Elysium 上部署的具体合约，已有可交易产品，账号创建于 2026-12-19、仅有 6 条推文，仍极早期且可参与。

## 观察 / 拒绝

- watch (2): @arbarbhype（Elysium上套利基础设施极早期新号，但官号仅两条无实质预告，暂列观察。）, @cryptoolinn（官号预告WifePepe Coin于2027-01-05 21:00 UTC上线，但账号为转推为主的推广号且已发币，暂列观察。）
- reject (29): @HoneySlop（老号艺术家个人号，内容为NFT与Webtoon创作，非极早期打新项目。）, @dummerspast39（AI新闻/评论类KOL号，无项目、无代币、无打新线索。）, @Dorialexander（AI基础设施研究者个人号，非加密打新项目。）, @sco8tio（个人开发者涨粉/生活内容号，无项目预告与打新线索。）, @itsgleninnit（个人交易员/银行家号，内容为行情调侃，非项目官号。）, @AnikiCrypto（印尼语个人定投记录号，非项目官号。）, @SarahKHeck（Anthropic政策负责人个人号，非加密项目。）, @MaestroBots（Maestro 是成熟交易机器人产品，拥有 5.6 万粉丝，Maestro One 已多链上线，并非极早期新项目。）, @ASTX_World（这是每天发布行情快讯的资讯或平台账号，没有早期发射或一级可参与内容。）, @zodl_app（Zodl 是 Zcash 生态由原协议开发者打造的成熟手机钱包，版本已迭代至 3.24，属于老项目。）, @unseendotmoney（$UNSEEN 已经发币上线并在持续销毁流通量，不符合仍可参与的一级新标的。）, @dokivaxyz（这是为 meme 合约打分的工具或终端，自身没有可参与的一级标的，属于基础设施工具。）, @kaepora（这是密码学者 Nadim Kobeissi 的个人账号，非项目方官号。）, @commonwarexyz（该项目是开源密码学或共识基础设施库，发布内容多为链接，属于基础设施而非打新标的。）, @Dialectic_Group（这是加密投资机构 Dialectic 的机构账号，发布 DeFi Bench 等活动内容，不是新项目官号。）, @hryhorii77（这是个人开发者账号，属于 afterbook 创始人，不属于项目官号，按规则不收录。）, @PairSync（美股与加密配对交易数据API/MCP工具，无代币、无打新或发射动作，属已成形数据服务而非极早期官号。）, @Rocket_Swap_（2023年已上线运营的DEX与代币化股票平台，功能成熟推送产品更新，不属极早期新盘。）, @ayn1188（个人KOL账号，身份为@gagedotcash的CMO并为其导流，非项目官方号且Gage已在Robinhood Chain上线。）, @Cokobar（伦敦线下活动与票务推广账号，内容为演出现场与节日祝福，与加密打新无关。）, @ai2humannetwork（$A2H已在Base上线约四个半月并有链上支付记录，属已发币的老项目，不满足极早期门槛。）, @BitGoldKnight（中文KOL个人号，撰写TapeOut与$BEM的长文分析，非项目官方账号，无新盘或参与窗口。）, @Avimanyutwt（个人生活与梗图账号，简介仅称stealth建设，无项目官号身份、无官网与任何预告或参与入口。）, @HODLonAnubis（$HODL已是Anubis链上流通的meme币社区号，仅做生态宣传与安全评分转发，非尚未开盘的极早期项目。）, @bitcoin2themars（中文KOL个人号，长期为TapeOut站台打call，非项目官号且无新盘或参与动作。）, @Girlgym67（个人内容创作者账号，多条推文为不同项目软广（Jadebound/ama_protocol/makefunai），非项目官方推特且无新盘参与入口。）, @EMPEROR158519（个人加密分析师号，原创多为节日互动、对他人产品的反馈与 TapeOut 月度数据转述，不是项目官方推特，无自身发行或参与入口。）, @xing8047（个人 TapeOut 信仰者账号，原创内容为闲聊与某充值类游戏拉人，非项目官方推特且无打新入口。）, @BenCryptoShow（每日视频类 KOL/媒体号，内容均为推广已上线的 $HYPEC、$ETCHY、$HKT 等代币，不是项目官方推特。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3470)：ufNext=3113, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
