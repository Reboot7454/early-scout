# RESULT R3174

- 时间：2026-12-19 06:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 50（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 130.927 -> 130.878 | spendUsdEst≈0.0480
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 781 -> 831 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=428, bytes=2947602)

## 新收录 (1 张)

- mavrkofficial｜Mavrk｜@MavrkOfficial｜打新｜focus:false｜links.x=https://x.com/MavrkOfficial｜官方项目号，处于极早期（fwing 42、原创仅 5 条），自述在 @inkonchain 上构建多链协议并宣布原生代币将发，代币未上线、仍属可参与阶段。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @khGRIT（个人内容创作者号，推文多为 gm、行情与生活图片，仅为 @RialoHQ 做内容，本身非项目官号。）, @DenisLabelle（个人号且原创极少、几乎全为转推，无自有项目或任何代币/参与线索。）, @Nnewi_City（尼日利亚地方新闻资讯号，发布选举与体育新闻，与加密打新无关。）, @cruelhandeth（个人号（Ink 基金会/Mavrk 创始人个人账号），所发内容为本人观点与第三方销售信息，非项目官号。）, @_bankr0bb3r（个人 KOL 号，内容为转推与对第三方项目（scrapcage、InkNameService）的评测，本身非项目官号。）, @just_zazi（个人号，内容为生活分享与第三方 @whalespaint 白名单申请，非自有项目官号。）, @MisterMilard（个人收藏/转发号，发布「minted GTD/FCFS」等他人项目信息，无自有项目官号属性。）, @KarmaWallet_Eco（市场信号/研究型媒体账号（@KarmaWallet 合作运营），发他人代币喊单与论点，非自有首发项目。）, @quditlive（项目已发币上线主网（$QUDIT 已有合约地址、市场与节点运行），按规则已发币上线不收。）
- 404/失效 (1): @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3175)：ufNext=831, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
