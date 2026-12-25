# RESULT R3493

- 时间：2026-12-26 01:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 129（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 114.422 -> 114.418 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1146 -> 1196 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=25 nonNft=23 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2983673)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @useinftsapp（极早期 Ink 上 NFT AI Agent 产品官号，但无发行/参与机制，暂观察）, @tickerday（0 推文、无简介/官网，信息不足，暂列观察）, @redactpad（极早期隐私发射台官号但零推文、无任何预告或参与入口，暂列观察。）
- reject (23): @Aurelius0121（个人交易/KOL号，非项目官方推特，无打新预告）, @rootnepp（NFT 赠送/alpha 推广号，非项目官方推特）, @1XNEXORIAN（rootnepp 创始人个人号，非项目官号且无推文）, @BlotFinance（Ink 上 agentic liquidity 协议属基础设施，非打新标的）, @icelakka（个人参与者/KOL号，非项目官方推特）, @ShinraHQ_（个人交易/喊单 KOL 号，非项目官方推特）, @jcspinell（个人 VC（CollabFund GP），非项目官方推特）, @RyanMWexler（个人 VC（Signalfire），非项目官方推特）, @grokmetaverse（已上线老项目，推文为多链预售广告与大量代币标签，属典型拉盘盘，非极早期可参与首发。）, @deadpouule（个人号，内容为推广自家已上线平台 @hookitfun，非极早期新项目官号。）, @DogiDrc20（2023年已发币上线的 DRC20 老项目，非极早期。）, @Zibitechfun（Solana 后量子安全基础设施项目，属基础设施类，按规则不收。）, @AnubisLayer1（2026年4月已主网上线的 EVM L1 老项目，非极早期。）, @clanker_world（2024年已上线的成熟发射台，非极早期。）, @Hannah_juzi（个人 KOL 号，内容为行情与生活吐槽，非项目官号。）, @Multisea_io（多链 NFT 聚合/跨链桥基础设施，已上线运营，非极早期首发。）, @J72MeDia（足球视频剪辑媒体号，与加密打新无关。）, @Avimanyutwt（个人创始人号，推文为 AI 工具/免费额度分享与新闻转发，未发布自身项目开盘或 mint 预告，不符合只要求官号和极早期可参与两条。）, @3d_punk（NFT 艺术家个人号，最新推文为行情评论，唯一预售帖是 10-11 的过期 Phase 2 白名单，非当前极早期可参与。）, @EMPEROR158519（KOL/社区成员号，内容为 TapeOut 空投红包、BestChange 反馈等，非项目官方主体也无新增发售公告。）, @Jiajia_OKX（OKX 官方社区大使/品牌经理，做直播抽奖与技术科普，属媒体型官方雇员号，不属极早期新项目。）, @xing8047（个人号宣扬 TapeOut 与游戏拉人充值，属个人观点与游戏推广，无自身项目极早期发售。）, @HandlesLink（Handles 为已上线支付基础设施产品（支持以太坊/Arbitrum/Base/BNB 等），非极早期、非打新可参与项目。）
- 404/失效 (1): @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3494)：ufNext=1196, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
