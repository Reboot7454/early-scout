# RESULT R3537

- 时间：2026-12-26 23:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 113.672 -> 113.667 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 229 -> 279 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=26 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3009669)

## 新收录 (3 张)

- choplogsapp｜Chop｜@ChopLogsApp｜台子/Meme｜focus:false｜links.x=https://x.com/ChopLogsApp｜Robinhood Chain上极早期发射台ChopPad，官号预告2027年1月初上线，仍可参与。
- stamp6h｜Stamp｜@Stamp6h｜台子/Meme｜focus:false｜links.x=https://x.com/Stamp6h｜极早期Zcash发射台StampPad，官号首发介绍，仍可参与。
- gagedotcash｜Gage｜@gagedotcash｜打新｜focus:false｜links.x=https://x.com/gagedotcash｜Robinhood Chain 极早期零清算借贷协议官号，产品 12-15 刚上线、TVL 仍在自然积累，尚可早期参与且未发币。

## 观察 / 拒绝

- watch (2): @holdcomp（极早期官号，但推文称已mint out，当前不可再参与mint，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号宣布测试网开放可创建代币，仍可参与。）
- reject (24): @LitterBookApp（已发行 $LITT 代币并进入持币分红阶段，非未开盘打新。）, @0xRohitz（个人Alpha号，Velcorians NFT 已上线并有质押，非极早期打新。）, @notkaifx_（AI工具/福利分享个人号，非项目官号，无打新。）, @coven_xx（NFT Alpha/日历聚合号，非项目官方，仅转发他人mint信息。）, @rybinfx（艺术家个人号，Crawlers NFT 已上线运营，非新开盘项目。）, @UnderDogXmm（中文叙事/KOL号，非项目官方，无具体打新。）, @0xPerth_（个人号，FOMO 相关，非项目官号。）, @AdamKnees（AI 从业者个人号，非加密项目。）, @mynameisyahia（AI/网页抓取公司创始人个人号，明确不发币。）, @polyester（已上线测试网且持续发功能更新，属成熟DEX项目，非极早期打新。）, @tenoninfra（支付基础设施项目，已与GMGN等合作落地，非极早期打新。）, @lakzonevn（第三方NFT mint日历聚合号，非项目官号，按规则不建卡。）, @clanker_world（已成熟运营的代币发射平台，非极早期项目。）, @bulktrade（已运营的成熟交易平台，非极早期打新。）, @risextrade（已上线运营的成熟永续交易平台，非极早期。）, @QFEX（已运营的成熟永续期货交易所，非极早期。）, @popdex_（PopDEX 永续 DEX 已正式上线运营数月，交易量突破 $1B、OI $129M 并持续开展返利活动，非极早期可参与项目。）, @Ishita_30（个人 RWA 研究分析号（Substack 作者），非项目官方推特。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新无关。）, @andrealopezuria（0 关注个人号，仅转发 $AGE/$GRAM 与 Base 上小币推广，无官方项目身份。）, @ayn1188（Gage 的 CMO 个人号，主发自家协议推广与行业观点，非项目官方推特。）, @EMPEROR158519（自称 Crypto Analysts 的个人号，内容为 TapeOut 生态随笔与红包转发，无自有项目。）, @zakk_okx（OKX Wallet／X Layer 官方负责人个人号，背后是成熟大机构，非极早期打新。）, @xing8047（TapeOut 信仰者个人号，仅 1 条原创、19 条转推，无自有项目或发行线索。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3538)：ufNext=279, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
