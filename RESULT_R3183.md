# RESULT R3183

- 时间：2026-12-19 10:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 64（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 3、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 130.339 -> 130.27 | spendUsdEst≈0.0620
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1231 -> 1281 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=8 nonNft=7 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=22)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2946640)

## 新收录 (1 张)

- armaxnetwork｜ARMax Network｜@ARMaxNetwork｜挖矿｜focus:false｜links.x=https://x.com/ARMaxNetwork｜官号自述，这是手机端挖矿的 ARM-PoW L1；测试网仍在进行，开源代码和 APK 可立即参与；项目极早期、无预挖，属于真实可参与的 PoW 挖矿。

## 观察 / 拒绝

- watch (1): @eraworlds（官方号极早期(fwing=5,tw=65)且有官网与 waitlist 预告，但为屏幕-free 硬件设备，无代币/mint 信息，先观察。）
- reject (11): @just_zazi（个人日常号，仅分享自己申请第三方 whalespaint 白名单，非项目官号。）, @MisterMilard（个人 NFT 收藏/打新玩家号，晒自己 max minted GTD，非项目官号。）, @KurtG（个人号，身份为 Ink 生态成员/前职业选手，为已有生态发声非新项目。）, @nft_mint_speed（实时 NFT mint 追踪机器人/工具号，播报他人项目，属基础设施非首发项目。）, @kus_inaa（个人 NFT 收藏/AMA 主持号，转发 Nylum、NoodleFi 白名单，非官方号。）, @cruelhandeth（个人号（Ink/Sentry 创始人），所提 $TENEO 为 Kraken Launch 第三方公售。）, @blitzkrieg1999（个人加密/NFT 玩家号，晒 GTD 名额与 allowlist，非项目官号。）, @georgie_healy（AI 播客主持人个人号，内容为访谈与观点，非加密项目官号。）, @justmazer（a16z speedrun 招聘负责人个人号，发招聘与生活内容，非打新项目。）, @DragonXchain（2022 年至今的老 PoW 公链，$DRGX 已上线流通，钱包与挖矿均成熟，属于已发币上线的老项目，不是极早期打新机会。）, @IsraOnX（这是名为 Airdrop Finder 的个人 KOL 号，连续发布 $BEM、TapeOut 的口语化推文造势；它不是项目官方推特，并且已有代币 $BEM，因此不收录。）
- 404/失效 (3): @Blitz_NFTs, @MoneroChanNFT, @pumpdotfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3184)：ufNext=1281, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
