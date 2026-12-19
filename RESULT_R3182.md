# RESULT R3182

- 时间：2026-12-19 10:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 73（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 3、Mentions 2 + 候选复核 34）
- GetXAPI: balance_total 130.42 -> 130.342 | spendUsdEst≈0.0710
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1181 -> 1231 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=9 nonNft=6 | keywordSentToDs=7 | nonKwSentToDs=10 (probed=26)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2947770)

## 新收录 (6 张)

- usevelta｜Velta｜@usevelta｜打新｜focus:false｜links.x=https://x.com/usevelta｜$VELTA 官方号仅创建一天、发推 56 条持续 ship，代币已上 Robinhood Chain DEX 并有销毁与 holder 权益在推进，属极早期仍可参与的打新标的。
- argyrotools｜Argyro｜@ArgyroTools｜台子/Meme｜focus:false｜links.x=https://x.com/ArgyroTools｜Argyro 官号两天内连发 11 个 Robinhood Chain 实时工具（免费、无钱包）并已带 $ARGYRO 代币与 creator fee 数据，属极早期官号预热。
- bibitcoin-iib｜BIBITCOIN (IIB)｜@bibitcoin_iib｜挖矿｜focus:false｜links.x=https://x.com/bibitcoin_iib｜官号明确“MINING IS NOW LIVE，Phase 1 Launch Coming Soon”，挖矿已可参与、兑换窗口未开，属极早期挖矿项目。
- scandogeee｜ScanDoge｜@ScanDogeee｜挖矿｜focus:false｜links.x=https://x.com/ScanDogeee｜官号自己预告 Mining Coming Soon、$SDOGE 目标 2027 年 1 月，免费公测现已可用，属极早期官号预告。
- nexora-pons｜NEXORA｜@nexora_pons｜台子/Meme｜focus:false｜links.x=https://x.com/nexora_pons｜官号持续自建并预告 Mandy 信号、NEXORA FM、Telegram 社区扩展即将上线，官网已开，属极早期台子类项目。
- mimicoindoge｜Mimi Coin｜@MimiCoinDoge｜台子/Meme｜focus:false｜links.x=https://x.com/MimiCoinDoge｜上线仅 3 天的极早期 meme 官号，目前仍可领取 PFPs，NFT 即将发行，持币可获 DOGE 奖励，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (11): @_bankr0bb3r（个人 KOL 号，bio 为自嘲吃饭梗，只是转发他人项目 scrapcage 测试网，不是项目官号。）, @just_zazi（个人日常号，转发 Spotify 并自称申请了 whalespaint 白名单，无自有项目。）, @MisterMilard（个人收藏号（Base/MIGGLES 粉丝向），晒自己 mint 结果，无项目官号属性。）, @KurtG（Ink 生态 BD/个人账号，谈生态与人才，属个人号而非单一项目官号。）, @nft_mint_speed（自动播报 OpenSea 已 mint 合集的机器人/工具号，属基础设施类，不是可参与的首发项目。）, @kus_inaa（个人 NFT 收藏者/空格主持号，转发 Nylum 免费领取与 NoodleFi 白名单，非项目官号。）, @cruelhandeth（Sentry/Ink 相关个人创始人号，发布 Kraken Launch 活动评论与个人观点，不是新项目官号。）, @blitzkrieg1999（个人 NFT 猎人号，转发 UnicornGP 免费 mint 与 allowlist 链接，非项目官号。）, @DragonXchain（2022 年老项目。PoW 挖矿和钱包早已上线运行，不属于极早期可参与机会，按老项目排除。）, @memedepot（2025 年 5 月即官宣上线，官号近一年无新预告与可参与动作，按老项目排除。）, @OrdDropz（已是长期运营的 Ordinals 发射台（发帖逾万条），当前无新开盘或极早期机会，按老项目排除。）
- 404/失效 (2): @pumpdotfun, @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3183)：ufNext=1231, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
