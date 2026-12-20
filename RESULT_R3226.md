# RESULT R3226

- 时间：2026-12-20 08:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.758 -> 126.711 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 264 -> 314 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2946950)

## 新收录 (1 张)

- useenvoy｜Envoy｜@useEnvoy｜台子/Meme｜focus:false｜links.x=https://x.com/useEnvoy｜Envoy 官方账号于 12-20 新建，属于极早期；它是仍开放发币参与的 AI agent 发射台，符合极早期且仍可参与的原则。

## 观察 / 拒绝

- watch (2): @worglprotocol（这是项目官方账号，12-19 才新建、仍属极早期；但 WORGL 已在 Solana 发币并运行，x402 属于既有项目的更新，不在打新阶段，因此先观察。）, @ar15ink（Ink Chain 上的个人开发者账号，简介指向 work.boi.market，但未发布任何可参与的打新或 mint 预告，先观察。）
- reject (7): @authenticexit（这是创始人个人账号（uncensored.com / datasetai），没有新项目的打新或预售预告。）, @BigmanOGxt（这是每日整理 mint 信息的第三方 KOL 账号，属于媒体或聚合账号，不是项目官方账号。）, @mecalor0x（这是土耳其 NFT/mint 打新 KOL 的个人账号，不是项目官方账号。）, @Invent_A_Story（这是艺术家以及 NFT 收藏者 KOL 的个人账号，分享他人早期 mint，不是项目官方账号。）, @0x_socratic（这是 @noir_wallet 创始人个人账号；钱包 SDK 属于已上线的基础设施，而且不是项目官方打新账号。）, @csp88g（这是 @noir_wallet、@rhea_finance 的增长工作人员账号，内容为 Zcash 升级科普，不是项目官方账号。）, @0xBANDAL（这是 Monad、Backpack 生态的 KOL 个人账号，推文 9 万条以上，不是极早期项目官方账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3227)：ufNext=314, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
