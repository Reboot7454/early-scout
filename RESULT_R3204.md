# RESULT R3204

- 时间：2026-12-19 21:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 40（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.432 -> 128.386 | spendUsdEst≈0.0380
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2281 -> 2331 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=425, bytes=2953233)

## 新收录 (3 张)

- meridianfun｜Meridian｜@Meridianfun｜台子/Meme｜focus:false｜links.x=https://x.com/Meridianfun｜该账号是 Ink 链上无许可发射台的官方号，创建当天已上线并开放任何人创建代币，处于极早期且仍可参与
- octopiafun｜octopia｜@octopiafun｜台子/Meme｜focus:false｜links.x=https://x.com/octopiafun｜该账号是 Ink 链无许可发射台的官方号，创建当天只发了发布宣言，处于极早期且仍未开盘、可以互动参与
- 0xdevon7｜Devon / MemePit｜@0xDevon7｜打新｜focus:false｜links.x=https://x.com/0xDevon7｜该账号是 MemePit 项目创办者的主推账号，带有官网和项目定位，Genesis Anon mint 即将公布日期，GTD 轮仍可占位，属于极早期且仍可参与

## 观察 / 拒绝

- watch (1): @Kyotoplacet0p（仅25粉的新号，bio中的{Genesis}疑似指代项目，但时间线只有情绪化的个人表达，没有官网，也没有参与入口，因此无法确认它是项目官号）
- reject (6): @saprmarks（该账号是 Anthropic AI 安全研究负责人的个人号，内容为 AI 监管、论文和政策讨论，与链上打新无关）, @EminAhmadov14（该账号是土耳其语加密 KOL、交易员个人号，日常罗列各类项目与返佣邀请链接，并非项目自己的官方推特）, @Prius633372（该账号是 NFT 合作经理的个人号，只转发和点评他人项目的 mint，并非项目官方账号）, @0xKnownxd（该账号是 NFT 内容作者的个人号，只点评他人项目的白单和 mint，并非项目自己的官方推特）, @mysterymeat（该账号是 0x4Mica 团队成员的个人号，内容为 x402 付费 RPC 这类基础设施以及学术杂谈，既不属于打新，也不是项目官方账号）, @skynetinusol（该账号是已发币 $SKYNETINU 的 meme 衍生号，用来给 @skynetonsol 官方号造势，并非极早期未开盘项目）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3205)：ufNext=2331, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
