# RESULT R3165

- 时间：2026-12-19 02:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 47（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 131.556 -> 131.505 | spendUsdEst≈0.0450
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 331 -> 381 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=445, bytes=2967171)

## 新收录 (2 张)

- noderune｜Noderune｜@noderune｜打新｜focus:false｜links.x=https://x.com/noderune｜官号仅 1 推、4 粉极早期，有独立官网与 Robinhood Chain 定位，Discord alpha-1 捕获的图文预热号。
- noesskull｜Noise Skulls｜@noesskull｜打新｜focus:false｜links.x=https://x.com/noesskull｜官号自宣 Ink 上 3,333 个免费 mint、GTD 名额即将开放，仅 1 推 3 粉仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @ArgyroTools（$ARGYRO 已发币上线并已付 dex、完成销毁，进入交易后阶段，非极早期可参与打新。）, @hedra_labs（54k 粉的多模态 AI 研究与推理基础设施公司，2024 年老项目，非打新标的。）, @cacao_cash（已在巴西、委内瑞拉等多国上线的 LATAM 支付应用，属成熟产品非极早期打新。）, @twlexrobinson（2009 年注册的个人 KOL 号，发文为行情与社会评论，非项目官方推特。）, @Letta_AI（11k 粉的 AI Agent 框架公司，2024 年老项目且属基础设施，不收。）, @scufffd（个人号，用于推广其已上线的 pump.fun 代币，项目官号为 @pulselpsolana。）, @pulselpsolana（平台已 live 且自有代币已在 pump.fun 开盘并付 dex、销毁，非未开盘早期。）, @NoirStarkHQ（$NOIRSTARK 已在 bond 上线并多轮销毁，主网暗池已 live，非极早期可参与阶段。）
- 404/失效 (2): @BARRIERest2026, @erc4626
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3166)：ufNext=381, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
