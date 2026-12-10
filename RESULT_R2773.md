# RESULT R2773

- 时间：2026-12-10 20:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 113（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 34）
- GetXAPI: balance_total 19.173 -> 19.05 | spendUsdEst≈0.1110
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2550 -> 2600 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=22 nonNft=18 | keywordSentToDs=10 | nonKwSentToDs=7 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=460, bytes=3561904)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @fossilabs（Gno.land 上极早期 NFT，官号曾提 IQ/MBTI 门槛的 mint，但预告陈旧、近期仅哲学更新，需确认是否仍可参与。）
- reject (16): @UNCOMMONGOODS01（比特币首个 Runes 老项目，mint 已进行 66% 且日更价格行情，非极早期新品。）, @Kikispams（个人 NFT/KOL 号，发文多为日常与 WL 抽奖，非项目官方打新账号。）, @RiserFastBot（RISE Chain 交易机器人，$RISERBOT 代币已上线 Curveball，属基础设施且非待打新。）, @NTE1928（个人交易员晒单/喊单号，挂靠 fomo 与 HYDE，非项目官方打新账号。）, @EnclausPrivate（Robinhood Chain 上的 AI 合约审计/安全 enclave 工具，属基础设施，无代币或 mint 可参与。）, @oppydoteth（个人 builder 号，内容为行情看板与随想，非项目官方打新账号。）, @Quantixfinance（机构级链上信贷 DeFi，QFI 代币已上线并空投、MEXC 交易，属成熟项目。）, @Evolution_DAO（加密私人 VC/OTC 基金，内容为合作与 deal flow，非可直接参与的打新项目。）, @oddiyana_vc（风投机构官号，内容为投资组合公告，非待打新项目。）, @AveaiGlobal（Ave.ai 链上行情与交易终端已成熟上线，属已上线工具/基础设施，非极早期且不可参与打新。）, @qihang_zeng6688（个人中文KOL，分享AI工具与视频，非项目官方推特，不收。）, @spinor_（个人KOL，发Montra/Elysium观点帖，非项目官号且无具体部署预告。）, @perptools（PERPTools 为DEXTools旗下成熟永续DEX，产品已上线运营，非极早期。）, @DX_VAI_（个人KOL号，代发TapeOut/$BEM宣传内容，非项目官号。）, @X1_EcoChain（X1 EcoChain 为Web4 Layer-1 公链基础设施，已闭种子轮，属基础设施不收。）, @EMPEROR158519（个人KOL(Crypto Analysts)，宣传TapeOut/$BEM，非项目官方推特。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2774)：ufNext=2600, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
