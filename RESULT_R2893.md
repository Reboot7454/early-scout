# RESULT R2893

- 时间：2026-12-13 09:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 38.942 -> 38.781 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2316 -> 2366 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=76 nonNft=70 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=439, bytes=2997165)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (29): @regents_sh（产品实验室，非代币首发；已有主网产品，不符合新收录。）, @unlostmoney（资金找回服务，非新项目发行；高敏感托管操作风险高。）, @eCalmAlpha（2023 年老 NFT 交易群，非极早期新项目。）, @hertzlinechart（官号极新但 $HERTZLINE 已发币并主网运行，不符合未开盘。）, @sagrawal（个人创始人账号，非项目官号；Exotic 产品已上线。）, @curious_mind21（个人观点账号，无项目官号或打新预告。）, @remi_gai（Inco 创始人个人号，非项目官号；隐私基础设施非打新。）, @Esk3nder（VC 个人号，非项目官号，无打新信息。）, @maxime_bucaille（Draper VC 投资人个人号，非项目官号。）, @justinalick（交易员个人号，非项目官号，无打新预告。）, @RogueInfra（Zcash 矿池运营方，已上线服务，非打新项目）, @DeVinci__Bot（交易信号机器人，非打新项目本身）, @BreathOfEstova（Monad 上已上线 MMORPG 游戏，非打新）, @ProjectShiesty（交易工具+已 mint 完 NFT，非极早期打新）, @crypto_ninjas（新闻媒体号，纯 CAS20 科普解读，按规则不收）, @pandorfsol（个人开发者号，测试网交互分享，非项目官号）, @VampsOnChain（NFT 已 mint 完（4 分钟售罄），非极早期）, @CCFF00club（已发行 NFT 社区，仅做合作白名单分发，非新发行）, @TGRC_RH（已发行 NFT 项目，做抽奖与合作分发，非新打新）, @newonpolsia（平台新用户公告聚合号，非打新项目）, @NoosProtocol（NOOS 代币已上线，并有 DEX 流动性与每日销毁，属于已发币老项目，不属于极早期、尚未开盘的项目。）, @flarememecoins（Flare 生态 meme 币数据查询与行情播报账号，不发币、不开盘，属媒体、分析类。）, @Payward（Kraken 母公司级企业账号（2013 年创建），涉及牌照与并购新闻，非极早期项目。）, @PuffinHubx（Puffin 代币与 NFT 已在 ICP 上线流通（质押、回购销毁），PuffinSwap 只是既有生态的 DEX 补充，非新发行。）, @qivaliseu（欧洲银行联盟支持的欧元稳定币计划，属合规发行基础设施，公开发行要等 2027 年，当前无参与窗口。）, @Anchorage（Anchorage Digital 为持牌托管机构（2018 年老号），内容为政策与安全观点，非早期项目。）, @RWA_xyz（代币化 RWA 数据看板与合规合作方，无代币发行或早期参与入口。）, @Ente（个人账号（René），无官网、无简介、零推文，无任何项目信息。）, @vnovakovski（Lighter 创始人的个人账号，以转推和观点为主，非项目官方发行账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2894)：ufNext=2366, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
