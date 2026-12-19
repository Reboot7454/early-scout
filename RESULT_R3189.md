# RESULT R3189

- 时间：2026-12-19 13:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 70（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 129.625 -> 129.553 | spendUsdEst≈0.0680
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1531 -> 1581 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=8 nonNft=8 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=25)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=422, bytes=2944136)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @mysterymeat（个人创始人号（@0x4Mica），透露 x402 按次付费 RPC 闭测开放报名，需转查项目官号再判断。）
- reject (12): @skynetinusol（系 @skynetonsol 的 AI 梗副号，$SKYNETINU 已上线，4 天发 156 条刷屏，无独立项目与 mint/预售机会。）, @KurtG（Ink 增长负责人个人号，仅生态喊单与招聘，无新项目官号或可参与发行。）, @nft_mint_speed（自动化 NFT mint 追踪机器人号，非项目官号，本身无可参与的早期发行。）, @kus_inaa（NFT 收藏者/KOL 个人号，仅转发 Nylum、NoodleFi 等第三方活动，非项目官号。）, @cruelhandeth（Sentry 创始人个人号，内容为 Kraken Launch $TENEO 解读与生态资助，非新项目官号。）, @blitzkrieg1999（个人 NFT KOL，内容多为转推他人白名单/mint 活动，非项目官号。）, @MazeOfGains（游戏类项目（Maze of Gains 迁移至 Ink），虽官号有官网与 soon 预告，但游戏按规则不收。）, @guillaume_boni（Marble 创始人个人号，AI 儿童教育产品，与加密打新无关。）, @alecwilcock（ElevenLabs 员工个人号，内容为 AI 音频/配音推广，与打新无关。）, @perptools（DEXTools 官方永续合约 DEX，已上线运营并有 Season 2 积分活动，属成熟在运项目而非极早期可参与打新。）, @thornedking（纯文学角色扮演/个人艺术号，无项目定位、无官网实质内容、无任何 mint 或预售参与入口。）, @TelcoinTAO（Telcoin 协会官方号，主网已公开上线、TEL 早已发币并做代币迁移，属老项目上线公告而非极早期打新。）
- 404/失效 (1): @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3190)：ufNext=1581, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
