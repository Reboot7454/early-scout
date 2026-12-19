# RESULT R3186

- 时间：2026-12-19 12:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 90（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 4、Mentions 2 + 候选复核 38）
- GetXAPI: balance_total 130.028 -> 129.935 | spendUsdEst≈0.0880
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1381 -> 1431 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=12 nonNft=10 | keywordSentToDs=9 | nonKwSentToDs=10 (probed=32)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2949406)

## 新收录 (1 张)

- hourglass-gpu｜Hourglass｜@hourglass_gpu｜打新｜focus:false｜links.x=https://x.com/hourglass_gpu｜极早期官方账号（创建仅1天、fwing 4、tw 14），GPU 时长代币化并在 Robinhood Chain 主网上线，现可参与。

## 观察 / 拒绝

- watch (2): @Irregularheadss（NFT 已 mint 完并 reveal，官号仅含糊预告「在建内容 85%」，无 mint/发行细节，Elysium 部署亦未确认。）, @OrdDropz（Ordinals 发射台仍在运营但近期仅短帖与转推，官号自身无新项目 mint 预告或时间，先列 watch。）
- reject (16): @harborframework（开源 AI Agent 评测框架，属基础设施且无代币或铸造环节，不在收录范围。）, @MisterMilard（个人 NFT 收藏者/KOL 号，非项目官方账号。）, @KurtG（个人账号（Ink 生态增长负责人），非项目官号。）, @nft_mint_speed（NFT 铸造实时追踪机器人/聚合媒体号，非项目官号。）, @kus_inaa（个人 NFT 收藏者/空格主持号，非项目官号（Nylum/NoodleFi 为他人项目）。）, @cruelhandeth（个人账号（@inkfndhq 成员），非项目官号。）, @blitzkrieg1999（个人收藏者号，仅转推他人白名单/免费铸造。）, @georgie_healy（AI 播客主持人个人号，与打新无关。）, @justmazer（a16z speedrun 招聘负责人个人号，非项目官号。）, @DogiDrc20（2023年已发币上线的 DRC-20 存量项目，现为熊市社区维护，无任何新 mint 或可参与窗口。）, @ohalo（农业生物科技公司（自花授粉杏树、抗病草莓），与加密打新完全无关，且 4 月后几乎停更。）, @nairaprop（尼日利亚 CFD/Synthetics 自营交易公司，做付费挑战与奖金赛，非链上打新或极早期参与。）, @SoftSyncAI（AI CRM 纯 SaaS 产品，Product Hunt 上线推广，无代币、mint 或链上参与入口。）, @speeddialtv（科技访谈视频节目（De'Longhi 赞助），属媒体/KOL 内容号，无项目或代币发行。）, @hypecasinocc（$HYPEC 已发币上线并已锁仓公示，链上赌场已开玩，属已上线项目而非极早期可参与。）, @celinehaverstad（个人号（SoftSync 联合创始人），内容为自家 SaaS 推广，非独立项目官方推特。）
- 404/失效 (1): @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3187)：ufNext=1431, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
