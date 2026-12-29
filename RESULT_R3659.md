# RESULT R3659

- 时间：2026-12-29 12:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.436 -> 110.425 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 95 -> 145 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3051672)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (6): @CyberBu11（个人 NFT 收藏号，转述 @Grimveil_nft 周五免费 drop 预告；第三方提到，待官号确认。）, @UmbraPrivacy（隐私支付协议官号活跃但未公布任何 mint/代币发行；Elysium 部署由 @0xOmnia 预告，先观察。）, @HumanBehindArt（12-23 新号、仅有官网与 bio「Keep art human.」，零推文无任何预告可核。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的官方可编程代币发射台，测试网已全面开放、仍可参与，属 DogeEVM 极早期机会。）, @inkbitsv4（12-27 新建的 Ink 链收藏品官号，零推文无预告，暂列观察待官方发声。）, @0xOmnia（Elysium/Kinetiq 生态人物点评号，谈 testnet 与 Umbra 集成，但非新项目官号、无 mint/预售，暂列观察。）
- reject (28): @snbafana（AI 研究者个人账号，只谈算力与创业观点，没有任何项目或代币发行公告。）, @ashebytes（创意个人号，发布 AI 时代的随笔并引导加入邮件列表，没有任何 mint 或代币计划。）, @baeincrypto（个人科技博主，内容为 AI 工作流与生活分享，没看到任何项目发行或可参与入口。）, @PulverDustin（多伦多 AI 公司联合创始人个人号，发布行业预测与产品观点，无加密发行或参与入口。）, @arnavshahh（Visa Crypto 分析师个人号，原创推文 0 条、关注数低，无任何发行线索。）, @carloAI（Natura 创始人个人号，发布 AI 产品宣传与行业评论，未出现代币发行、白名单或 mint 公告。）, @SubwayRunCoin（官号已宣布 SUBWAY RUN 上线并附 pump 合约地址，属已发币上线，不在极早期。）, @CrabStar_io（Solana 社区游戏盘，$CRAB 已存在，推文主要在补 Telegram bot 与免费试玩，不是新开盘。）, @runmoney_app（这属于 Base 上的 USDC 跑步储蓄应用，不是代币发行，没有 mint 或预售可参与。）, @launch（硅谷创业加速器/VC（Jason Calacanis 旗下），非加密打新项目，无 mint 或预售。）, @HODLonAnubis（$HODL 已在 Anubis Layer1 上线交易并创 $20M 市值，属已发币项目。）, @RGB_Pioneers（RGB 生态资讯汇总/研究号，非项目官方的 mint 或预售，属媒体聚合。）, @Oringold_（中文 MEME/CAS20 叙事解读 KOL，仅提供角度，非项目官号。）, @AstraCoreGlobal（Anubis Chain 上已运营的钱包/DEX 基础设施，无自身 mint 或预售。）, @Anubis_Labs（AnubisChain 生态孵化器/资本引擎，属基础设施，无 mint 或可参与入口。）, @bittensor（Bittensor 是已发币上线的主流 AI 网络官方号，非极早期可参与项目，无新 mint/预售。）, @Rocket_Swap_（Anubis Chain 上已上线运行的 DEX，属基础设施，无新发行或可参与的打新阶段。）, @xploralx（Mine-to-Earn 应用已公测上线且 XPLX 代币已在 Solana 主网流通，非极早期新发行。）, @AveaiGlobal（Ave.ai 为成熟链上行情/交易平台官方号，非早期发行项目，无打新机会。）, @easyforshopping（个人 KOL/返利号，主要喊单与转发白名单活动，非项目官方发行账号。）, @briann1312（个人开发者号，其 memecoin 已支付 DEX 并开始交易，已过一级阶段且非官方发行主体。）, @bitcoin2themars（Tape 生态个人 KOL 号，发文多为感悟与生态评论，非项目官方发行账号。）, @maksimmoon（个人开发者号，DOGE MOON 为游戏且已在 DogeOS 测试网上线，游戏类不在收录范围。）, @Unisat_youyou（UniSat 华语市场个人负责人账号，明确不代表官方，属个人号，非项目官号。）, @_itzsammy（个人账号，推文为美国时政与社会评论，与加密打新无关。）, @DennisFurrer（个人开发者账号，推广 Hyperliquid/Elysium 相关 SDK 与自建终端，无新项目首发或可参与 mint，属个人号不收录。）, @EMPEROR158519（TapeOut 生态普通社区成员/KOL，转推为主，非项目官方账号，无首发或 mint 预告。）, @0xTraderYi（交易/返佣类中文 KOL 号，充斥邀请码与行情吐槽，非项目官号，无打新或首发。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3660)：ufNext=145, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
