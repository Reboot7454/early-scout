# RESULT R3177

- 时间：2026-12-19 07:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 56（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 1 + 候选复核 26）
- GetXAPI: balance_total 130.765 -> 130.704 | spendUsdEst≈0.0540
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 931 -> 981 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=4 nonNft=3 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2945948)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (13): @cruelhandeth（这是 Ink 生态 Sentry 创始人个人号，只评论 Kraken $TENEO 公售，无自有项目打新或官号预告。）, @_bankr0bb3r（这是个人 KOL 交易号，只转述 @scrapcage 公测网和自己的域名，并非项目官方账号。）, @just_zazi（这是个人号，只申请 @whalespaint 白名单并分享歌单，并非项目官号。）, @MisterMilard（这是 Base、ETH 个人收藏号，只晒自有 mint 战绩，并非项目官号，也没有可参与的窗口。）, @KurtG（这是 Ink 团队成员个人号，只宣传生态，没有自有打新项目或预售。）, @nft_mint_speed（这是 NFT mint 链上数据播报工具号，只被动报告他人 mint，非项目官号。）, @KarmaWallet_Eco（这是由合作方运营的生态研究/喊单媒体号，仅转发他人代币观点，并非可参与打新项目。）, @quditlive（$QUDIT 已在 Robinhood Chain 主网发币交易，属于量子基础设施，不再处于打新阶段。）, @usevelta（$VELTA 已有 CA、DexScreener 档案与销毁记录，属于 AI 支付基础设施，已经发币上线。）, @ArgyroTools（这是 Robinhood Chain 链上小工具集合，且 $ARGYRO 已发行，属于工具类而非打新。）, @Irregularheadss（NFT 已在 9 月完成 mint 并 reveal，属于已上线项目，不再处于极早期，且无新的 mint 或参与机会。）, @MrBlack4384（个人艺术家账号，主要发布 BAYC 和「the eyes」社区日常，没有新的打新或发行预告。）, @MaestroBots（2021 年就存在的成熟多链交易机器人产品，只是推出 Maestro One 功能，不属于极早期可打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3178)：ufNext=981, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
