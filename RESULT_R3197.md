# RESULT R3197

- 时间：2026-12-19 17:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 88（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 2 + 候选复核 38）
- GetXAPI: balance_total 128.851 -> 128.762 | spendUsdEst≈0.0860
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1931 -> 1981 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=21 nonNft=20 | keywordSentToDs=9 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=425, bytes=2950471)

## 新收录 (1 张)

- berucoinarmy｜Beru Coin ($BERU)｜@Berucoinarmy｜打新｜focus:false｜links.x=https://x.com/Berucoinarmy｜官方号仅创立数日、发币预告已出（Fair launch on pump.fun，关注获取上线日期），极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @MazeOfGains（官号仅预告迷宫游戏迁至 Ink 重启（视频/图片），属游戏类且无 mint、预售或代币发行信息，先观察。）, @skynetinusol（Solana meme 人格号，$SKYNETINU 似乎已在流通，无新 mint/预售或钟点信息，先观察。）
- reject (16): @blitzkrieg1999（土耳其 NFT/Kaspa 个人 KOL 号，只转发他人免费 mint 与 allowlist 推荐链接，非项目官号。）, @saprmarks（Anthropic 安全研究员个人号，讨论 AI 政策与安全研究，与加密打新无关。）, @EminAhmadov14（加密交易员/视频教育 KOL 个人号，多条项目推荐码与 waitlist 分享，非项目官号。）, @alecwilcock（ElevenLabs 员工个人号，宣传 AI 语音/配音产品，与加密打新无关。）, @srijitiyer（斯坦福 AI 研究者个人号，发模型演示与学术活动见闻，非加密项目。）, @harborframework（开源 AI Agent 评测/运行框架（CLI、benchmark、ATIF 规范），属开发者基础设施且无代币或 mint 计划。）, @mysterymeat（3miLabs 成员个人号，仅推广其所在团队 @0x4Mica 的 x402 付费 RPC 内测，非项目官号。）, @p0kadevil86（个人号替 pump.fun 上已流通的 $Donut 做表情包和喊单宣传，非新项目官号。）, @perptools（已上线成熟 perp DEX（DEXTools 官方永续，Season 2 积分活动），非极早期打新。）, @Sei（简介注明非加密相关、无任何原创推文，属撞名账号。）, @xing8047（个人 KOL 号，发 TapeOut 游戏拉新/经销商招募与语音房，非项目官号。）, @EMPEROR158519（个人分析师号，转推 TapeOut Builder Camp 内容做社区宣传，非项目官号。）, @aemcrys（异体字角色扮演（RP）个人号，无任何项目或打新信息。）, @thornedking（异体字精灵王角色扮演号，内容为小说式对话，无项目信息。）, @csigmafinance（已上线稳定币收益/RWA 信贷平台，有完整产品与 Winter Challenge 活动，非极早期。）, @zh（个人开发者账号，发 CLI 钱包/LLM 教程与 AI 工具，无项目打新信息。）
- 404/失效 (1): @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3198)：ufNext=1981, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
