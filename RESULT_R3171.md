# RESULT R3171

- 时间：2026-12-19 04:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 52（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 131.183 -> 131.127 | spendUsdEst≈0.0500
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 631 -> 681 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=2 nonNft=2 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2944048)

## 新收录 (2 张)

- inkubit-nft｜Inkubit｜@Inkubit_nft｜打新｜focus:false｜links.x=https://x.com/Inkubit_nft｜极早期官号（190粉/1关注）发布 coming on @inkonchain 并开放 whitelist，仍可参与，符合新收录门槛。
- reinkdotfun｜reink｜@reinkdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/reinkdotfun｜极早期官号（42粉/27推）多次官宣 Coming soon on Ink，以交易费建 $INK 空投储备，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @Nnewi_City（尼日利亚地方新闻账号，与加密打新无关，非项目官号。）, @cruelhandeth（个人 KOL 账号（sergio），非项目官号，主要转评 Kraken Launch 与 Ink 生态。）, @_bankr0bb3r（个人账号（@69jaburs），非项目官号，内容为分享他人项目与域名。）, @scufffd（个人号自行发射 pump.fun Meme 币且已开盘发放，属已上线个人 Meme，不收。）, @KarmaWallet_Eco（市场信号与研究媒体号（partner-operated），非打新项目官号，且已运营数月。）, @quditlive（量子计算基础设施项目，$QUDIT 已上线主网并运行，属已发币的基础设施，不收。）, @usevelta（AI agent 资金层基础设施，$VELTA 已部署并持续开发中，属已发币基础设施，不收。）, @ArgyroTools（Robinhood Chain 工具/基础设施平台，$ARGYRO 已 dex 上线，属已发币的基础设施，不收。）
- 404/失效 (1): @MaskHood_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3172)：ufNext=681, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
