# RESULT R3220

- 时间：2026-12-20 05:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 127.047 -> 127.002 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3081 -> 14 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2946096)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @alteperfect（这是个人 NFT 收藏者/KOL 账号，内容为足球日常与 NFT 观点，并非项目官方号，也没有自有 mint/预售。）, @Ojboy2001（这是个人 KOL/大使账号，内容为其他项目（Motes、SovereignCats）推广与抽奖，并非项目官方号。）, @protap67（这是 GTD/白名单抽奖活动型 KOL 号，只为其他方 NFT 项目做 giveaway，非项目自身官方号。）, @mihalisdefi801（这是个人交易者/CM 账号，内容为 NFT 扫货、推荐码与视频转发，非项目官方号。）, @mcquonalds（虽然是项目官号，但 $MCQ 已部署上线并运行 wMCDx 挖矿，属已发币后的运营，非极早期仍可参与的打新。）, @A_cRyPtIc_one（这是 NFT alpha KOL 账号，内容为推广他人项目（FlipBananaRH、IdleAcres、Inkubit），并非项目自身官方号。）, @gtfu_n_grind（这是 Spaces/抽奖活动号，只为其他项目（GIWAUP、Pax_Gothamista 等）分发 WL，并非项目自身官方号。）, @Voice1258383（这是个人短线交易日记账号，内容为亏损反思与当日操作，并非项目官方号，也无任何 mint 预告。）, @DeGuLa5（这是个人交易 KOL 账号，简介带 TG 群与 gmgn 邀请码，内容为行情随笔，并非项目官方号。）, @Jizhang00（这是个人交易日记账号，简介带 gmgn 邀请码，内容为盈亏感慨，并非项目官方号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3221)：ufNext=14, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
