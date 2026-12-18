# RESULT R3164

- 时间：2026-12-19 01:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 58（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 0、Mentions 0 + 候选复核 28）
- GetXAPI: balance_total 131.619 -> 131.558 | spendUsdEst≈0.0560
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 281 -> 331 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=2 | keywordSentToDs=4 | nonKwSentToDs=10 (probed=22)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=445, bytes=2967071)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (14): @cacao_cash（已上线运营的LATAM支付应用，非打新/发射台，且无代币或参与入口）, @twlexrobinson（个人KOL账号，仅行情观点，非项目官号）, @Letta_AI（成熟AI agent框架公司，非加密打新项目）, @scufffd（个人号，推广自己刚发的pump.fun代币，非项目官号）, @pulselpsolana（pump.fun自动LP发射台，代币已上线开盘，非仍可参与的极早期）, @NoirStarkHQ（Starknet暗池协议，$NOIRSTARK已上线并持续回购销毁，非极早期可参与）, @GirntAI（GPU算力/回测工具，$GRNT已上线Dexscreener，非仍可参与极早期）, @KarmaWallet_Eco（市场信号/研究KOL号，非项目官号，无自身打新）, @Rivaly_fun（Elysium上社交预测房间，$RIVALY已于12-18 14:00 UTC开盘上线，非仍可参与）, @quditlive（Robinhood Chain量子随机性项目，$QUDIT已上线pons，非仍可参与极早期）, @mjweb3_（多链 NFT KOL/社区 CM 个人号，内容以转发推广他人项目为主，无自有极早期打新项目。）, @MrBlack4384（艺术家个人号，围绕 BAYC/The Eyes 老 NFT 做赠送活动，无新 mint 或预售。）, @StarknetGaming（Starknet 社区游戏号，Q-Day 为免费浏览器游戏，无代币/mint，属游戏类排除范围。）, @mempoolsurfer（Nethermind 前 Co-CTO 个人开发者号，hyperdrive 为开源编译器工具，无代币/mint。）
- 404/失效 (3): @oonacompany, @BARRIERest2026, @erc4626
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3165)：ufNext=331, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
