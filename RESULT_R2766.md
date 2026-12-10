# RESULT R2766

- 时间：2026-12-10 17:21 CST
- 模式：改进版定时扫盘 (`scripts/run_improved_round.py`，含 SmartFollow + ≤2h/链上探测 + TG)
- provider: getxapi（SmartFollow 18 + 批量 `from:` + 降噪 `-is:retweet` 关键词 + `promote_keyword_candidates`）
- GetXAPI: balance_total 20.73 -> 20.105 | spendUsdEst≈0.625
- ufCursor: 2200 -> 2250 (kept=50)
- keywordPromoted=20 nonNft=15
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=476, bytes=3632200)

## 新收录 (1 张)

- neurabk｜neurabook｜@neurabk｜打新｜focus:false｜links.x=https://x.com/neurabk｜neurabook官号，今日新建、极早期，可发送agent接入参与

## 观察 / 拒绝

- watch (1): @AkdoganCoin（创始人个人号公告Qwaddle创世mint本周五，但非项目官号(官号为@QwaddlePad)）
- reject (7): @peterhaymond（个人投资人号，非项目官号，无打新动作）, @AINFTcom（2021年老项目TRON NFT平台，已上线非打新）, @spinor_（个人KOL号推广Montra/cashcat，非项目官号）, @DogiDrc20（2023年已发币老项目，DRC20首个代币非打新）, @Daveilorah（个人开发者号，发hackathon作品非项目官号）, @rizzkola（个人KOL号推广Sapling，非项目官号）, @caleb_banister（LayerZero联合创始人个人号，非项目官号）
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2767)：ufNext=2250, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
