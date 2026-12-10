# RESULT R2777

- 时间：2026-12-10 22:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 18.352 -> 18.224 | spendUsdEst≈0.1280
- smartFollow: {"calls": 18, "newHits": 11, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2750 -> 2800 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=32 nonNft=24 | keywordSentToDs=21 | nonKwSentToDs=6 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=450, bytes=3522972)

## 新收录 (1 张)

- maskoff-btc｜MASK/OFF｜@MaskOff_BTC｜打新｜focus:false｜links.x=https://x.com/MaskOff_BTC｜Bitcoin RGB上极早期隐私PFP，官号持续发免费mint白名单与Night City预告，仍可参与。

## 观察 / 拒绝

- watch (2): @HeronMarkets（极早期 Elysium 相关项目，但产品已上线且无代币打新，暂观察）, @tradiondotfun（Elysium上AI agent永续交易竞赛，极早期但$Tradion代币已上线，暂列观察。）
- reject (24): @MariaRiivari（Aave法务个人号，非项目官号，无打新预告）, @ditto_anc（个人求职号，非项目官号）, @azsantosk（个人研究员号，讨论AI对齐，无打新）, @mintdeskworld（Solana永续交易台已上线并已发币$MINT，非极早期）, @gaplinetrade（已发币$GAPL并在pons曲线交易，非极早期）, @ownit_xyz（交易评估平台已上线运营，非极早期打新）, @perpdotcity（永续DEX已上线并审计，非极早期）, @Nodemonkes（老牌Ordinals NFT项目，非极早期）, @badbunnz_（NFT重发mint已开始（今日GTD/FCFS），非极早期且已进入mint阶段）, @XClearDex（多资产永续DEX已公测，12.12主网上线，非打新且非极早期）, @trade_nyx（NYX 代币已于 12-10 上线并发币，已不属于仍可参与的极早期打新）, @basemintlaunch（launchpad 已 Live 上线运营，非极早期仍可参与的打新）, @RootwalletHQ（ROOT 钱包已于 12-01 正式上线，属已发布产品非打新）, @MilanJosip54473（个人账号，发布旅游照片，无任何项目打新信息）, @RwandaMinesB（卢旺达政府矿业与油气机构官方号，与加密打新无关）, @kinetiq_xyz（Elysium 创建方成熟项目，40k 粉 2900 推，非极早期打新）, @SWhale_Kas（$SWHALE 已发币上线并有锁仓/游戏，非极早期打新）, @QMSNetwork（L1 区块链基础设施，Testnet 已上线，非打新项目）, @Elyon_Chain（已有代币与生态的链，含 airdrop/launchpad，非极早期新项目）, @perptools（已上线的成熟perp DEX（DEXTools官方），非极早期新项目，不符合打新收录。）, @JunFengHuang5（个人Ordinals玩家/KOL号，非项目官方，不收录。）, @DX_VAI_（个人KOL号，仅推广TapeOut等他人项目，非项目官方。）, @EMPEROR158519（个人加密分析师号，仅发布TapeOut/BEM相关推广，非项目官方。）, @blmario669（深耕多年的个人中文加密KOL号，非项目官方。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2778)：ufNext=2800, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
