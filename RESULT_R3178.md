# RESULT R3178

- 时间：2026-12-19 08:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 54（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 130.699 -> 130.642 | spendUsdEst≈0.0520
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 981 -> 1031 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=4 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=17)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2945081)

## 新收录 (2 张)

- quditlive｜Qudit｜@quditlive｜打新｜focus:false｜links.x=https://x.com/quditlive｜极早期官号（12-18 新建、fwing=4、有独立官网）已在 Robinhood Chain 主网发布量子随机、后量子金库与 $QUDIT 算力市场等真实产品，属可参与的极早期新资产。
- privacyprinter｜Privacy Printer｜@PrivacyPrinter｜台子/Meme｜focus:false｜links.x=https://x.com/PrivacyPrinter｜Starknet 官方目录已认证的极早期交易终端+launchpad（12-06 新建官号），发射台开放、持 $PP 领 $STRK 仍可参与，按台子/Meme 收录。

## 观察 / 拒绝

- watch (1): @antcolonyink（Ink 上新 $COLONY/$ANT meme 叙事号，代币已上线交易、推文以价格喊单为主，无 mint/预售/白名单等参与窗口，暂列观察。）
- reject (10): @cruelhandeth（Ink Foundation 成员个人号，内容为 Kraken Launch 等市场评论与个人观点，非打新项目官号。）, @_bankr0bb3r（个人 KOL 号，分享 @scrapcage 等早期线索并带返佣链接，非项目官方账号。）, @just_zazi（个人 NFT 收藏/音乐分享号，仅转发 @whalespaint 白名单申请，无自有项目。）, @MisterMilard（个人 NFT 藏家喊单号（max minted GTD and FCFS），无项目官号属性。）, @KurtG（@inkonchain 团队成员个人号（ex-pro gamer），非打新项目官号。）, @nft_mint_speed（自动化 NFT mint 追踪工具/资讯号，属工具媒体类，非可参与的打新项目官号。）, @kus_inaa（个人 NFT 收藏/Space 主持人 KOL，发布 @Nylum_xyz 等推广链接，非项目官号。）, @KarmaWallet_Eco（研究/信号型媒体账号（与 @KarmaWallet 关联），仅评述已上线代币，非打新项目官号。）, @svag_bot（$SVAG 已发币并公布 CA（Claude 代理叙事），属已上线 meme/agent 代币，非未开盘打新机会。）, @StarknetGaming（社区自营的免费 on-chain 小游戏（Q-Day），属游戏类且非代币打新，按门槛不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3179)：ufNext=1031, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
