# RESULT R3325

- 时间：2026-12-22 10:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 50（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 119.537 -> 119.482 | spendUsdEst≈0.0480
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2097 -> 2147 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=2 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2879724)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @girlnamednisa（个人生活号，推文全是演出与日常吐槽，无项目/无代币预告）, @CaptainChiotte（仅有 20 条转推、0 条原创，无自有项目信息）, @r_a_b_z（个人艺术家号，42 个 1/1 作品已发行并在二级市场流通，属老项目）, @appllamaio（AI 应用产品已上线（MCP/Skill 均已发布），无代币发行或打新环节）, @orbie_robot（开源家用机器人硬件项目，无代币/mint/白名单，属硬件基础设施类）, @poweruserlg（个人 AI 安全/模型观点号，无项目主体与发行信息）, @hyperagentapp（AI 员工 SaaS 产品已上线运营，无代币/mint 或白名单环节）, @solac3（个人号并涉及 nftperp（硬排除）及已上线的 orbio AI 基础设施）, @donovanchoy（个人评论号（Sanctum 相关），无新项目/新发行预告）, @sudheenair（Tiny Fish 已是成熟公司（8000 付费客户、Stripe 案例），非极早期）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3326)：ufNext=2147, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
