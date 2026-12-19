# RESULT R3223

- 时间：2026-12-20 06:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.898 -> 126.855 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 114 -> 164 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2946641)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @mcquonalds（Ink 链上有官网与 $MCQ/$wMCDx 的极早期项目官号，但代币已上线、无新 mint 或参与窗口，先列观察。）
- reject (9): @mihalisdefi801（个人 KOL/CM 号，仅转发他人 NFT 白名单抽奖，非项目官号，无自身可参与项目。）, @A_cRyPtIc_one（NFT alpha 猎人个人号，内容均为第三方项目（Aerohood、FlipBanana、IdleAcres、Inkubit）推介，非项目官号。）, @gtfu_n_grind（Spaces/社群账号，仅为他项目（GIWAUP、Pax_Gothamista）做白名单抽奖，非项目官号。）, @BigmanOGxt（自称读 mint 合约的资讯/抽奖号，内容为第三方项目宣发，非项目官号。）, @ar15ink（Ink 链开发者个人号（bio 自称 dev），推文极简无项目/mint 预告，无法确认可参与标的。）, @DeGuLa5（个人交易复盘号，带 gmgn 邀请码与 TG 群，非项目官号，无发行/参与窗口。）, @Jizhang00（「机长」个人交易日记号，附 gmgn 邀请码，非项目官号。）, @0xdeathx（个人生活/影评类账号，偶发 BTC 观点，无项目官号属性与任何 mint。）, @bokaiixu（memecoin 实盘主播个人号，附 gmgn 邀请链接，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3224)：ufNext=164, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
