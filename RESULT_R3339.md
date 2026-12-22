# RESULT R3339

- 时间：2026-12-22 17:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 93（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 3、Mentions 2 + 候选复核 48）
- GetXAPI: balance_total 118.301 -> 118.196 | spendUsdEst≈0.0910
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2797 -> 2847 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=19 nonNft=17 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=33)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2870617)

## 新收录 (3 张)

- redclausehqtrs｜REDCLAUS｜@redclausehqtrs｜打新｜focus:false｜links.x=https://x.com/redclausehqtrs｜官方账号正在开放 Robinhood Chain 圣诞 NFT 白名单申请，并发出 100 个 GTD 免费 mint 名额，项目处于极早期且仍可参与
- reptiliorbh｜Reptilio｜@reptiliorbh｜打新｜focus:false｜links.x=https://x.com/reptiliorbh｜官方账号自行发布“Free mint coming soon on Robinhood”预告，并正在招募早期成员，项目仍处于极早期且可参与
- themferstudio｜MFER Studio｜@themferstudio｜台子/Meme｜focus:false｜links.x=https://x.com/themferstudio｜官方账号多次预告自研发射台“Full Control”即将发布，并称“下周可上手”，项目处于极早期，尚未开盘

## 观察 / 拒绝

- watch (4): @OpenAlmondHQ（官号零原创仅 1 条转推，无简介与官网，无法确认项目性质及是否可参与）, @Mutationcodeapp（有独立官网与人工生命实验定位、被 Discord #alpha-1 捕获，但零推文、无任何发售/白名单预告，尚无法确认是否可参与）, @mancomeme（有 ramen.manco.meme 与 Telegram 入口，但仅 1 条原创且无任何发售、白名单或 mint 预告，信息不足以建卡）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 无许可 NFT 发射台刚上主网，且后量子 NFT 集合正在 mint，官方账号仅 7 条推文，项目极早期且仍可参与）
- reject (17): @hotdogbebrave（生活故事类个人叙事账号，与加密打新完全无关，无官网、无项目定位、无预告）, @idealgroup（BitVM 团队的基础设施项目，Shielded CSV 已上线比特币主网，非极早期可参与打新）, @hk4788（2023 年注册的个人号，简介粗俗、无任何项目内容与预告）, @banthropicz（$BANTHROPIC 已于 12-21 在 Solana 开盘并上线 DEX 交易，属已发币项目）, @hie_crypto（2017 年起个人 KOL 号，仅搬运 $総 猫币新闻与捐赠动态，非项目官号）, @SOUCATnnws（自称粉丝账号（Fan Account）而非项目官号，且 $SOU 猫币早已上线交易）, @BhushitAgarwal（Circle 员工个人观点号，讨论支付/量子/TEE，非项目官号且无任何打新预告）, @naviali386（空投/测试网任务推广号，满屏带邀请链接的活动帖，并非项目自己的官号）, @cultdot_fun（官方账号自己宣布 $CULT 已在 pump.fun 上线交易、白名单已关闭，项目不再是极早期，也错过参与窗口）, @MattD18612280（这是项目方成员的个人账号，用来推广已上线的 EscapeHub，不属于项目自己的官方账号，也没有仍可参与的发行）, @inkprotocolamm（该发射台已上线运营，$INKY 已发行并持续销毁，并公布多期快照与交易量，已过极早期）, @BOTChain_ai（这是关注 1.7 万、推文 1800+ 条的已上线公链及其 Raise 发射台，已不属于极早期）, @TheInsumerModel（这是按次收费的钱包签名应答 API，属于基础设施产品，且 834 条推文已进入稳定商业化阶段，不是打新标的）, @x24seven（这是 X Layer 生态的资讯和行情聚合号，账号简介中自述为非官方账号，不是项目方的官方账号，也没有任何可参与的 mint/预售。）, @energy_0x（这是个人创意/摄影 UGC 及 AI 视频创作者账号，内容为创作接单和转发互推，与加密项目打新无关。）, @cryptomedics01（这是 Web3 社区管理和 KOL 的个人账号，推文为日常吐槽和项目宣传，没有官方发行或 mint 信号。）, @xlayer（这是 2014 年注册的空壳账号，0 条推文、没有简介、0 关注，无法确认它与 OKX X Layer 的归属关系，疑似休眠账号或占位账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3340)：ufNext=2847, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
