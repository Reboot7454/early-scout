# RESULT R3257

- 时间：2026-12-20 23:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 64（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 0、Mentions 1 + 候选复核 28）
- GetXAPI: balance_total 124.46 -> 124.382 | spendUsdEst≈0.0620
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1814 -> 1864 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=6 nonNft=5 | keywordSentToDs=6 | nonKwSentToDs=8 (probed=25)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=398, bytes=2926161)

## 新收录 (3 张)

- agoldeninu｜Artificial Golden Inu (AGI)｜@AGoldenInu｜台子/Meme｜focus:false｜links.x=https://x.com/AGoldenInu｜官号仅 5 推、fwing=0 的极早期项目，发币画面/视频预热并已公布 $AGI 合约，仍可参与。
- rottendollsrh｜The Rotten Dolls｜@RottenDollsRH｜打新｜focus:false｜links.x=https://x.com/RottenDollsRH｜官号 6 推、fol 20 的极早期 NFT 项目，已开白名单并预告 giveaway，现可参与。
- kraktdotfun｜Krakt｜@kraktdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/kraktdotfun｜Ink 链 permissionless 发射台，官号极早期（12-17 建号）且发币对/路由仍开放参与，入台子。

## 观察 / 拒绝

- watch (2): @gmi_fun（官号零推文、无任何 mint/预售预告，仅官网与 Discord #alpha-1 线索，且定位偏 Solana 抽卡游戏。）, @bunkronstark（Starknet 早期社交/市场产品并自建钱包发 $STRK 激励，但偏基础设施且无任何 mint/预售或代币首发预告。）
- reject (9): @0xd17（个人 alpha/KOL 号，内容为抽奖与转发他人项目 mint，非项目官号。）, @Ugbuericsam（个人研究员/Newsletter KOL 号（2.4 万粉），非项目官方账号。）, @ultimateoba1（个人账号，仅 1 条原创（外链）余下全为转推，无任何项目信息。）, @zanarchy15（个人玩家号，内容为参与他人 GTD/WL 与领取积分，非项目官号。）, @Tapekoala（TapeOut/Bem 社区个人 KOL 号，发社区情绪与喊单内容，非项目官号。）, @Web3_HUUC（个人KOC账号，内容为登山打卡与TapeOut/BEM社区喊单，非项目官方号也无打新预告）, @ShihabFahim765（TapeOut 社区建设者个人号，发自制宣传视频，非新项目官号、无新开盘）, @xing8047（个人号，主要为TapeOut感慨文与游戏拉新推广，非项目官号、无极早期打新线索）, @EMPEROR158519（TapeOut Builder Camp 宣传个人号（自称Crypto Analysts），项目已是成熟生态非新收录对象）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3258)：ufNext=1864, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
