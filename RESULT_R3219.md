# RESULT R3219

- 时间：2026-12-20 04:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 82（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 3、Mentions 1 + 候选复核 40）
- GetXAPI: balance_total 127.136 -> 127.051 | spendUsdEst≈0.0800
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3031 -> 3081 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=13 nonNft=10 | keywordSentToDs=10 | nonKwSentToDs=10 (probed=32)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2945919)

## 新收录 (2 张)

- tryantgentic｜Antgentic｜@tryAntgentic｜台子/Meme｜focus:false｜links.x=https://x.com/tryAntgentic｜项目官方账号极早期（新建 1 天、76 粉、25 推），有独立官网与已宣布的 Agent 发币功能，仍可参与
- esektfui｜E-SEKTØR｜@EseKtfui｜打新｜focus:false｜links.x=https://x.com/EseKtfui｜极早期官号（tw=12、fwing=2），官号自宣 FREE MINT Coming to Robinhood 且白名单申请已开放，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (18): @LyberAI（无审查 AI 模型托管与 API 服务，属基础设施或 AI 产品，无代币与打新环节）, @alteperfect（高关注 KOL 与营销号，发 NFT 讨论、行情与转推，非项目官方账号）, @Ojboy2001（Web3 研究员与社区管理员类 KOL 号，推文为推广他人项目与 NFT mint，非项目官方账号）, @protap67（GTD 抽奖类 KOL 号，只推广他人 NFT 项目并抽奖，非项目官方账号）, @mihalisdefi801（个人交易员与内容创作者 KOL 号，没有自有项目或打新时间表）, @mcquonalds（已上线 meme 币（$MCQ 合约地址已公开、339 推），不属于仍处于极早期阶段的打新项目）, @A_cRyPtIc_one（打新与免费 mint 信息聚合的 KOL 号，非任何项目官方账号）, @gtfu_n_grind（Spaces 主持与白名单抽奖型 KOL 号，仅推广 GIWAUP 等第三方项目，非项目官方账号）, @Voice1258383（中文个人短线交易日记号，无项目、无 mint 或打新信息）, @AttentionMining（2019 年老号，已发币 $ATTN 并上线商业插件，属已上线老项目而非极早期打新。）, @MEFOlabs_（已有 Magic Eden 市场与代币/NFT 生态，属已上线老项目，非极早期。）, @Sei（非加密相关账号，无官号原创内容，撞名无关。）, @PrimalsNFTx（已有 Evolved 系列与质押 $PRML，属已上线老 NFT 项目。）, @Nuddies_（2024 年老 NFT 项目，已有二级市场与圣诞抽奖活动，非极早期。）, @DecentricNFT（2024 年老 NFT 项目，已有地板价与二级销售，非极早期。）, @ThePandarianz（2025 年老 NFT 项目，已上线交易并推 XAU 交易工具，非极早期。）, @spockwoz（个人号，且 Corpus 为 AI 基础设施/agent 产品，非极早期打新发射项目。）, @BLOOPhq（已发币 $Bloop 并上线 NFT 与活动，属已上线项目，非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3220)：ufNext=3081, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
