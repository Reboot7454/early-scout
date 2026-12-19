# RESULT R3195

- 时间：2026-12-19 16:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 71（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 1 + 候选复核 32）
- GetXAPI: balance_total 129.038 -> 128.964 | spendUsdEst≈0.0690
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1831 -> 1881 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=11 nonNft=11 | keywordSentToDs=6 | nonKwSentToDs=10 (probed=31)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2951125)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (16): @blitzkrieg1999（土耳其 NFT/Kaspa 个人 KOL 号，原创多为抽奖与 allowlist 参与转发，非项目官号。）, @MazeOfGains（Onchain Heroes 旗下迷宫游戏官号，属游戏类且旧版已运营结束，本次仅迁至 Ink 重开，无 mint/代币信息。）, @saprmarks（Anthropic 安全研究员个人号，内容为 AI 治理/对齐长文，与打新无关。）, @EminAhmadov14（加密交易/教学个人 KOL 号，内容为多项目观察与邀请链接推广，非项目官号。）, @alecwilcock（ElevenLabs 员工个人号，内容为 AI 语音产品与直播活动，与打新无关。）, @srijitiyer（斯坦福 AI 方向学生个人号，内容为 GPT 视觉实验与聚会，非项目官号。）, @harborframework（开源 AI Agent 评测框架官号（ATIF 作者），属基础设施且无代币/mint 参与入口，规则仍排除。）, @mysterymeat（个人研究者号，仅顺带提到 @0x4Mica 的 x402 付费 RPC 封闭测试；非项目官号，若要追踪应看 @0x4Mica 本身。）, @skynetinusol（Solana meme $SKYNETINU 账号，代币已在 bio 挂出 CA 上线，属已发币上线且无 mint/预售环节。）, @p0kadevil86（个人号，为已上线 Solana meme $Donut 做 TG 贴纸与喊单推广，非项目官号且无 mint。）, @Sei（个人号，非加密项目，近20条全为转推无原创，无任何打新或发币预告。）, @ohalo（农业生物科技公司（杏仁、草莓育种），与加密/打新无关，非发射台或代币项目。）, @nairaprop（尼日利亚 CFD/合成资产自营交易公司（prop firm）营销号，无代币发行或 mint 预告。）, @SoftSyncAI（AI CRM 商业 SaaS，已在 Product Hunt 上线售卖，属已上线软件产品，非加密打新项目。）, @speeddialtv（科技访谈播客/新闻节目，内容为赞助视频与 AI 话题，明确不属加密打新项目。）, @celinehaverstad（个人创始人号，内容为推广自家 AI CRM 软件，非加密项目，无 mint/发币线索。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3196)：ufNext=1881, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
