# RESULT R3305

- 时间：2026-12-21 23:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 120.838 -> 120.796 | spendUsdEst≈0.0390
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1097 -> 1147 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=368, bytes=2894573)

## 新收录 (2 张)

- kiwsol｜kiw☉｜@kiwsol｜打新｜focus:false｜links.x=https://x.com/kiwsol｜Solana 极早期官号，正在征集 whitelist 钱包并说明官号自己的「mined」mint 分批机制，仍可参与。
- inkriotnft｜InkRiot (2027 Riot)｜@InkRiotnft｜打新｜focus:false｜links.x=https://x.com/InkRiotnft｜Ink 链极早期 NFT 官号，官号自发布 12-23 OpenSea 免费 WL mint 预告并带视频，仍可参与。

## 观察 / 拒绝

- watch (3): @mutationcode（官网与 bio 定位为极早期链上人工生命实验，但官号 0 推文、无任何预告或参与入口，暂列观察。）, @qshift_ink（Ink 链发币发射台（台子）定位明确且极早期，但官号 0 条原创、无自发布上线预告，暂列观察。）, @Oinkonink（Ink 链极早期 meme（$OINK），bio 自称已上链但官号 0 推文、无预告与参与入口，暂列观察。）
- reject (5): @_alphavault（成立一年多的社区/薅羊毛与求职机会聚合号，以拉 Telegram 与互推为主，无自身代币或 NFT 发行。）, @0xKnownxd（个人 NFT 交易者/KOL 号，2.7 万条推文，内容是点评他人 mint，非项目官方号。）, @mecalor0x（土耳其语个人 NFT 打新 KOL，4790 条推文的个人号，非项目官号。）, @pgaff_digital（O2O Capital 联合创始人的个人评论号，谈 RWA/借贷观点，非极早期可参与项目。）, @PONSCATS（Solana 上已上线的游戏/挖矿 App 项目（含 USDT 日化 2% 农场），按规则游戏类不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3306)：ufNext=1147, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
