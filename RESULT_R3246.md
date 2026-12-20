# RESULT R3246

- 时间：2026-12-20 18:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.548 -> 125.508 | spendUsdEst≈0.0390
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1264 -> 1314 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2937206)

## 新收录 (2 张)

- qnftv｜QNFTV｜@QNFTV_｜打新｜focus:false｜links.x=https://x.com/QNFTV_｜极早期项目官号，bio 自述 NFT 艺术上电视应用 coming soon，符合官号自预告即收录。
- mememanonsf｜Meme Man ($MEMEMAN)｜@MemeManonSF｜台子/Meme｜focus:false｜links.x=https://x.com/MemeManonSF｜新币 $MEMEMAN 官方号，12-09 建号仅 423 粉，极早期 meme 仍可参与，官网 mememan.meme。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @NostraaProo（法语体育博彩下注推荐/返奖抽奖号，自述为主号的小号，非加密打新项目。）, @Yizhiyangfund（老 KOL 喊单号，4767 推文、聊 Virtuals/Bittensor/物理AI 持仓，非项目官号。）, @chasers24k（本地大模型资讯评测号（2015 年老号），与加密打新无关。）, @yvngxruddy2_0（创始人个人号推广免费社区工具 Tessera，无代币/mint 发行预告。）, @Ushah999（38k 推文的 NFT KOL/接合作推广号，仅转发他人 mint（GRUBZ），非项目官号。）, @shaanspatels（@slashapp CRO 的高管个人号，推文为团队日常，非发行官号。）, @nocktoshi（Nockchain 命名服务 NNS 开发者/基础设施产品号，无 mint 或代币发行预告。）, @Thaolarry01（96k 推文的 ambassador/写手号，长文点评 Amadeus、Primus 等第三方项目，非官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3247)：ufNext=1314, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
