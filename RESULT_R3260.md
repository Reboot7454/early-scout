# RESULT R3260

- 时间：2026-12-21 01:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 45（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 18）
- GetXAPI: balance_total 124.22 -> 124.172 | spendUsdEst≈0.0430
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1964 -> 2014 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=1 | nonKwSentToDs=8 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2915729)

## 新收录 (2 张)

- inkidents｜Inkidents｜@Inkidents｜台子/Meme｜focus:false｜links.x=https://x.com/Inkidents｜官方账号为新开 PFP 项目，项目早期（仅 1 条推文）且仍可参与，正在收集 EVM 地址发放 Early Spots；未设钟点不影响收录。
- inkcomingfun｜inkcoming｜@inkcomingfun｜台子/Meme｜focus:false｜links.x=https://x.com/inkcomingfun｜Ink 上官方发射台（launchpad），自有代币已发但配套 Bergies 1,024 NFT 即将在 OpenSea mint，积分名单注册仍开放，符合早期可参与。

## 观察 / 拒绝

- watch (1): @xlayer（该账号被第三方 WatchLink(@coinop_tape) 提到；账号没有推文、简介为空，创建于 2014 年；官号未自己发布任何预告，疑似旧基础设施账号，暂列观察。）
- reject (6): @ecstacyxyz（这是一个 Afro House/Gqom 电子音乐派对账号，售卖活动门票，与加密打新无关。）, @DogOfInk（该项目于 2025 年 7 月上线且已发币运行，属于老项目：DogSwap、空投工具和 NFT 游戏均已上线。）, @marksoares（个人账号，近期内容均为 AI 监管与 Open Knowledge 倡议捐赠，与加密打新无关。）, @ultimateoba1（个人账号：它仅有 1 条原创推文，内容只是转发链接，其余 19 条都是转推，没有项目官方预告。）, @zanarchy15（个人账号，内容以参与其他项目（Cashmere、PicklePals、Chaoticorder）的 GTD 和测试任务为主，不是项目官方推特。）, @gmi_fun（它定位为 Solana 上的 Collector Crypt 集换卡抽卡游戏；游戏类按规则不收录，且账号没有推文、关注仅 22。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3261)：ufNext=2014, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
