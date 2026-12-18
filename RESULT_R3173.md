# RESULT R3173

- 时间：2026-12-19 05:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 55（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 130.988 -> 130.931 | spendUsdEst≈0.0530
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 731 -> 781 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=428, bytes=2947322)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @MavrkOfficial（Ink 生态多链协议官号，但已获 Echo Grant 且产品已上线，非极早期可参与阶段。）
- reject (11): @Nnewi_City（尼日利亚地方新闻资讯号，与加密打新无关。）, @cruelhandeth（个人号（Ink 生态从业者），非项目官号。）, @_bankr0bb3r（个人号，内容为转发与个人观点。）, @just_zazi（个人号，仅转发他人白名单信息。）, @KarmaWallet_Eco（市场信号/研究类媒体号，非项目官号。）, @quditlive（已发币上线（$QUDIT 已在 Robinhood Chain 主网运行），非极早期。）, @usevelta（已发币（$VELTA）且产品已上线，非极早期。）, @ArgyroTools（已发币（$ARGYRO）且工具已上线，非极早期。）, @eraworlds（硬件设备公司（2027 年发布），非加密打新项目。）, @StarknetGaming（这是 Starknet 游戏社区的账号（该社区已运营多年），当前主推免费、无钱包的链游 Q-Day，并非打新或发射台项目，按规则游戏不收。）, @mempoolsurfer（个人开发者号（boop.it 联创、前 Nethermind CTO），发的是 hyperdrive 这种 Solidity→Starknet 编译器基础设施工具，非极早期打新项目，个人号不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3174)：ufNext=781, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
