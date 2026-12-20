# RESULT R3269

- 时间：2026-12-21 05:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 49（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 123.582 -> 123.532 | spendUsdEst≈0.0470
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2414 -> 2464 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=11 | dsFallback=false
- docsSynced: true (candidates=386, bytes=2912951)

## 新收录 (2 张)

- spcxrockets｜Spcx Rockets｜@SpcxRockets｜台子/Meme｜focus:false｜links.x=https://x.com/SpcxRockets｜刚创建的极早期项目官号，首条推文即宣布 Ink 上 1,100 枚 NFT 联合曲线发售并现场可 mint，仍可参与。
- everformnft｜EverForm｜@EverFormNFT｜打新｜focus:false｜links.x=https://x.com/EverFormNFT｜项目官方推特极早期（fol=27/tw=18），官号明确 FREE MINT（12-28）且 GTD/allowlist 仍在进行，可参与。

## 观察 / 拒绝

- watch (2): @JoltedJeremy（EverForm 创始人的个人 KOL/3D 艺术家号（非项目官号），发布免费 mint 与 GTD 信息，官方项目号 @EverFormNFT 另已收录。）, @xlayer（官号 0 推文、无简介无官网，仅由 coinop_tape 观察链接带出，官方未确认任何动作，无法核实身份。）
- reject (16): @BiaLos（个人 NFT KOL 号，内容仅点评他人已上线的 Chimera 等项目，非自有早期打新项目官号。）, @CryptoClash_ink（Ink 上卡牌对战游戏已上线运营，已发 $CLASH 并完成多轮奖池与锦标赛，属已上线游戏非早期打新。）, @0xDamah（个人 KOL/推广号，内容为给 Octopia 等他人项目做邀请返利与喊单，非项目官号。）, @marksoares（个人 AI 倡导账号，推文围绕 affuture.org 开源议题，无加密打新项目。）, @kobler_official（Bitget 欧盟 COO 个人号，内容为行业新闻转发与评论，非项目官号且无早期打新。）, @imagineagi（YC F25 的 AI 营销内容 agent 公司号，已正式上线且非加密打新项目。）, @DamianoNotes（个人 AI 内容创作者号，推文为 AI 工具教程与资料售卖，无加密打新。）, @xlayer（官号 0 推文、无 bio，仅被第三方 watchlink 提到；且 X Layer 为已上线成熟 L2，非极早期项目。）, @BiaLos（NFT 收藏/艺术家个人号，仅转发评论他人项目，非打新项目官号。）, @CryptoClash_ink（Ink 上卡牌对战游戏，已上线并已发放 $CLASH 与 NFT 奖励，属已运行游戏项目，非极早期打新。）, @JoltedJeremy（艺术家个人号，虽为 EverForm 创作者，但官号另有 @EverFormNFT，个人号不建卡。）, @0xDamah（Alpha/内容型 KOL 个人号，仅推广他人项目与代币合约，无自有发行。）, @marksoares（个人号，内容为 AI 开放政策倡导，与加密打新无关。）, @kobler_official（Bitget EU COO 个人号，内容为行业新闻点评与活动，不涉极早期发行。）, @imagineagi（YC F25 AI 营销代理公司，已商业化上线，非加密极早期打新项目。）, @DamianoNotes（AI 内容创作者个人号，分享工具 playbook 和课程文件，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3270)：ufNext=2464, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
