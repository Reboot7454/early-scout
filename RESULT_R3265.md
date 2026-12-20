# RESULT R3265

- 时间：2026-12-21 03:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 53（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 123.886 -> 123.829 | spendUsdEst≈0.0510
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2214 -> 2264 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=2 nonNft=2 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2916419)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @gmi_fun（官号 0 推文、24 关注，仅由 Discord 线索带入；定位为 Solana 抽卡游戏，且无官方发言，先列入观察，暂不建卡。）
- reject (12): @LooperLands（2023 年创建的老牌像素游戏，近期只做 NFT 抽奖赠送，无新发射动作，且属游戏类，不收。）, @runeworldfun（账号极新（2026-12-19），但已是可玩的多人像素 RPG，无任何代币、mint、白名单预告，且属游戏类，不收。）, @Inkintosh（$IKT 已在 otomate 上线交易，Companion NFT 也已发行，属已发币上线项目，非未开盘阶段。）, @BiaLos（个人 NFT 艺术家和 KOL 账号，内容多为点评他人项目，非项目官号。）, @marksoares（个人账号，内容为 AI 监管、开源倡议（affuture.org），与加密打新无关。）, @kobler_official（Bitget EU 的 COO 个人和机构新闻类账号，以转发行业资讯为主，非早期发行项目。）, @imagineagi（YC F25 孵化的 AI 内容营销初创公司，与加密链上打新无关。）, @zanarchy15（个人账号（15 关注），内容为参与他人项目的 WL 和 GTD，不是项目官号。）, @SolRanch（Solana 上已运营的 Play-to-Earn 游戏，RANCH 积分与金库、抽卡宝箱均已运行，属于游戏且已发币上线，不收录。）, @ckba_build（该账号发布的全是 CKB、Bitcoin 技术科普长文，既不是打新项目官号，也没有任何 mint、预售或白名单预告，因此不属于可参与的极早期打新标的。）, @Boca_Bill_R（该账号是 SpaceX 星舰工程高管的个人号，内容全部围绕火箭与航天工程，与加密打新无关。）, @xlayer（该账号于 2014 年注册，0 推文、0 关注、没有简介，是空壳号；它没有官号预告，也没有任何可参与信息，因此无法核验它是否为 X Layer 官方账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3266)：ufNext=2264, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
