# RESULT R3328

- 时间：2026-12-22 11:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 92（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 3、Mentions 1 + 候选复核 50）
- GetXAPI: balance_total 119.368 -> 119.263 | spendUsdEst≈0.0900
- smartFollow: {"calls": 17, "newHits": 18, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2247 -> 2297 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=18 nonNft=15 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=36)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=341, bytes=2852286)

## 新收录 (4 张)

- oblitai｜Oblit｜@oblitai｜挖矿｜focus:false｜links.x=https://x.com/oblitai｜官方号极早期（11-26 建号、14 推）已上线首个无审查模型并开放 RTX 3090/4090 家庭托管，规则写明后续 $OBLIT 发放，仍可参与。
- credslol｜Creds.live｜@Credslol｜台子/Meme｜focus:false｜links.x=https://x.com/Credslol｜项目官号极早期（关注仅30、互动比异常），Launchpad 已上线可试用且今日午间正式发布，属仍可参与的新发射台。
- hopdex｜HopDex｜@hopdex_｜台子/Meme｜focus:false｜links.x=https://x.com/hopdex_｜官号极早期（tw=11、粉丝38）且刚上线 Solana Classic 聚合/发射台入口并公布 $HOP 合约，仍处可参与早期。
- roninichizoku｜Ronin Ichizoku｜@roninichizoku｜打新｜focus:false｜links.x=https://x.com/roninichizoku｜官号极早期（tw=23、粉丝142）并自行公布免费 mint 时间 1月5日16:00 UTC，有独立官网，属仍可参与的早期打新。

## 观察 / 拒绝

- watch (4): @LegioFinance（建号仅两天、推特 18 条具极早期特征，但目前仅为永续信号/宏观日历/代币核验的数据工具，官号未给出任何 mint、白名单或代币参与入口。）, @unvault（平台已运营两年、非极早期，近期内容为 Bugz 测试者结算与 Fellas NFT 首发，列观察不建卡。）, @TECitEz（项目创始人个人号发布 SovereignCats 白名单开放，非项目官方推特，列观察等官号确认。）, @lindylaunchpad（发射台已正式上线并发币、$Lindy 于 12-23 解锁，不再处于未开盘阶段，列观察。）
- reject (17): @0xsubugatai（个人号（Kraken Pro/Payward 员工），非项目官号，不收。）, @avantprotocol（已运行多年的成熟收益协议（TVL 1.11 亿美元、1850 推），非极早期、不可参与打新。）, @p3ngzu（个人 KOL/孵化号，时间线全为转推、无任何官号原创预告，不收。）, @amilabs（非加密项目：AI 研究公司，已完成 10.3 亿美元融资并招聘，属融资新闻型主体，不收。）, @PoetryAaron（个人 VC（Collide Capital 合伙人）账号，内容为投资播客与招聘，不收。）, @BHolls1（个人 VC（Collide Capital 合伙人）账号，非加密打新项目官号，不收。）, @NullPenguin（个人号（Overtake Games 联合创始人），非项目官号，按规则个人号不收。）, @overtake_games（1v1 现金手游对战平台，属游戏类，按铁律不收。）, @JackieWupimc（中文个人哲学/生活向账号，仅被 TapeOut 社区提及，不是任何项目的官方推特。）, @CryptoLoser9（个人投资人/KOL 号，内容为生活随感与 TapeOut 推广，非新项目官方推特。）, @YsmmWeb3（自媒体/早期项目雷达评论号，内容为项目清单与 TapeOut 评论，非项目官号。）, @hikoperas（TapeOut 社区内容/宣传号（连续发 BEM 宣传片），非新项目官号且不属极早期可参与打新。）, @ShihabFahim765（TapeOut 社区内容创作者个人号，非项目官方号、无自有代币/开盘动作。）, @greene_j（个人号且项目 Otis 属 AI 评估基础设施，非加密打新/发射台，建 waitlist 不入原生打新池。）, @Cyberworld001（Web3 内容创作者/社群 CM 个人号，只转发他人 NFT 动态，非项目官方号。）, @ddng55074（比特币/TapeOut 观念长文个人评论号，无自有项目与参与入口。）, @xlayer（0 推文、0 关注、空白简介，无官网可核验，无法确认为项目官方号（疑占用/休眠号）。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3329)：ufNext=2297, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
