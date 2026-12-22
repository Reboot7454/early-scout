# RESULT R3331

- 时间：2026-12-22 13:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 56（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 1 + 候选复核 28）
- GetXAPI: balance_total 119.045 -> 118.988 | spendUsdEst≈0.0540
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2397 -> 2447 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=5 | keywordSentToDs=4 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=354, bytes=2871149)

## 新收录 (3 张)

- bubudaape｜Bubu (Ape.fun Mascot)｜@bubudaape｜台子/Meme｜focus:false｜links.x=https://x.com/bubudaape｜ape.fun 吉祥物极早期官号（12-16新建、fwing仅2），连发多条 $BUBU 视频/图片预热，有独立官网，仍可参与。
- octopiratesink｜Octopirates｜@OctoPiratesInk｜台子/Meme｜focus:false｜links.x=https://x.com/OctoPiratesInk｜Ink 链极早期发射台官方账号（12-17 建号），机制和文档持续更新，仍可参与发射，按规则收入「台子/Meme」。
- bumbleworksxyz｜Bumbleworks｜@bumbleworksxyz｜台子/Meme｜focus:false｜links.x=https://x.com/bumbleworksxyz｜Solana 上 12-09 建号的极早期发射/锁仓平台官方账号，处于预告与合作上线初期，仍未正式开放，符合极早期可参与条件。

## 观察 / 拒绝

- watch (3): @sloptokme（AI agent 自主发币+直播平台已上线运营，agent 代币已上 DEX，暂无自身打新线索。）, @zerosync_（比特币证明系统/桥基础设施组织，开源 Argo 并推进 ShieldedCSV，无代币或打新线索。）, @idealgroup（BitVM 团队新作 Shielded CSV 主网实验版 12-19 上线可体验（手机端证明、钱包），但无代币/空投确认。）
- reject (8): @theinkucat（$INKU 已发币上线并有池子与合约、已上 DexScreener 申请 CoinGecko，非极早期。）, @appllamaio（AI 应用开发工具产品号（MCP/Skill），5月起运营、318条推，无代币或打新线索。）, @therealyingtong（个人号（BitVM/Shielded CSV 开发者），非项目官号，不收录。）, @NullPenguin（个人号（Overtake Games 联创），内容为随笔吐槽，非项目官号。）, @overtake_games（手机游戏/1v1现金对战平台，属游戏类不收，且 8 月后停更、无打新线索。）, @Nodaltracesi（$NODAL 已于 12-21 17:00 UTC 在 Robinhood Chain 上线并通过 Pons 开盘，已在 DexScreener 交易，属已发币上线。）, @xing8047（个人 KOL 号（自称 B 神信徒），内容以转推、游戏拉人和个人闲聊为主，非项目官方推特。）, @EMPEROR158519（自称 Crypto Analysts 的自媒体/社区推广号，21 条中 17 条为转推，非项目官方账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3332)：ufNext=2447, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
