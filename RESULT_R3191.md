# RESULT R3191

- 时间：2026-12-19 14:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 90（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 1、Mentions 1 + 候选复核 38）
- GetXAPI: balance_total 129.46 -> 129.361 | spendUsdEst≈0.0880
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1631 -> 1681 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=16 nonNft=11 | keywordSentToDs=9 | nonKwSentToDs=10 (probed=34)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=422, bytes=2944863)

## 新收录 (2 张)

- pawback-nft｜Pawback｜@Pawback_NFT｜打新｜focus:false｜links.x=https://x.com/Pawback_NFT｜极早期官方账号，用预告视频和图片预热，官网 pawback.xyz 已上线，2000 只猫 NFT 将在 Solana @gravemint 发行，并可参与 visitor list。
- meetkitsuneclub｜Kitsune Club｜@meetkitsuneclub｜打新｜focus:false｜links.x=https://x.com/meetkitsuneclub｜官方账号新建且极早期，BNB Chain 2,222 只 FREE MINT NFT 的 waitlist 已开放，仍可参与。

## 观察 / 拒绝

- watch (2): @callbackdot（极早期官号做 AI 模拟面试并开放 early access，但内容是 Web2 求职工具、无链无代币，暂列观察。）, @GenNook（官号称 launching soon 且 waitlist 开放，但为 AI 生成平台、无链无代币披露，先列观察。）
- reject (15): @pxj888（中文 meme 交易 KOL 个人号，内容是自述交易与情绪吐苦水，没有自有项目或预告。）, @kus_inaa（NFT 收藏者与 Space 主持人个人号，只转发别人的 allowlist 或领取，属个人参与号。）, @cruelhandeth（Ink Foundation 个人从业者号，推文是评论 Kraken Launch/TENEO 等第三方打新，非自有项目官号。）, @blitzkrieg1999（个人号绝大部分是转推，原创只有 allowlist 或抽奖参与，无自有项目。）, @MazeOfGains（这是 Ink 链上的小游戏（Onchain Heroes 生态），已上线运营并迁移，游戏类不收录。）, @saprmarks（Anthropic 安全研究负责人个人号，纯 AI 政策与安全长文，与加密打新无关。）, @guillaume_boni（Marble 创始人的个人号，内容为儿童 AI 产品动态，非加密打新项目。）, @alecwilcock（ElevenLabs 员工个人号，宣传 TTS/Lipsync 活动，非加密项目官号。）, @srijitiyer（斯坦福 AI 研究学生个人号，只有模型 demo 与活动照片，非加密项目官号。）, @harborframework（Harbor 是 AI agent 评测/轨迹格式开源基础设施，与 Google 合作发版，非加密打新项目。）, @Kevin_ZX0（个人粉丝/建设者账号，自建 TapeCode Market Feed 仍在测试，并非项目方官号，也不是打新或公开发行入口。）, @Amoh_AI（AI 医疗/生物研究公司招聘贴，无代币发行或 mint/whitelist 类可参与入口，属基础设施类。）, @FristResearch（AI 评测/RL 环境研究机构，仅发 benchmark 博客，无代币、mint 或白单入口。）, @khoa_twt（粉丝上万加密 KOL/研究者，只发项目点评与撸毛攻略，并非项目官方账号。）, @0x_in4nn（空投/撸毛向个人 KOL 号，内容为 BEM/TapeOut 二创视频，并非项目官方账号。）
- 404/失效 (1): @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3192)：ufNext=1681, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
