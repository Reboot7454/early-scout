# RESULT R2974

- 时间：2026-12-15 02:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 2 + 候选复核 46）
- GetXAPI: balance_total 24.788 -> 24.593 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 132 -> 182 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=69 nonNft=63 | keywordSentToDs=13 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=381, bytes=2839539)

## 新收录 (3 张)

- muisyle-retne｜Enter Elysium｜@muisylE_retnE｜Elysium 生态｜focus:false｜links.x=https://x.com/muisylE_retnE｜极早期官方账号（仅 1 条推文、23 粉丝、2026-11 创建），被 Discord #alpha-1 捕获，并贴出 EVM 合约地址；账号名反过来读是 Enter_Elysium，属于 Elysium 生态具体部署线索，按新规收录。
- beadphrase｜beadphrase / Quantum Goblins｜@beadphrase｜打新｜focus:false｜links.x=https://x.com/beadphrase｜官方账号明确宣布今天免费铸造（mint）Quantum Goblins（Robinhood Chain，供应 3,000，1 小时或 1000 个 mint 的窗口），官方账号确认且仍可参与，按新规收录；虽然没有具体钟点，但不作为不收录理由。
- sigilvault｜Sigil｜@SigilVault｜打新｜focus:false｜links.x=https://x.com/SigilVault｜极早期自托管 AI 记忆库项目；官号活跃，开源 SDK 有 6000+ 下载，$SIGIL 尚未发行，仍处可参与阶段。

## 观察 / 拒绝

- watch (2): @Coup444_（个人开发者号，多为自建测试网小工具，非项目官号）, @a_g_e_n_c（AgenC 是 Solana 上的 agent 工作基础设施，已上主网，开源桌面端和任务结算数据都已公开；但它是基础设施，官号没有代币或参与预告，先列入观察。）
- reject (18): @Zergylord（谷歌 DeepMind 研究员个人号，内容是 AI 与研究吐槽，不是加密项目官方账号，也没有任何发行线索。）, @kokos_p0v（个人生活账号，发自拍和日常吐槽，完全没有加密或发行相关内容。）, @BioStone_chad（项目或代币宣传 KOL 的个人号，自述全职 degen、非投资建议，不满足必须由项目官方推特发布这一条件。）, @christiant5r（老牌交易所 Bitpanda 联合 CEO 的个人号，谈论的是公司安全事件与行情，属于老项目和公司高管个人账号。）, @dahaozi130（中文 AI 和安全资讯 KOL 的个人号，内容主要是转发 GitHub 开源仓库的解读，属于媒体或 KOL 账号，不是项目官方账号。）, @samanfarid（机器人公司 Formic 创始人个人号，内容属于纯实体机器人产业，与加密资产无关。）, @imsharonw（Web3 营销 KOL，也分享个人生活，内容是 AI 工具测评与跨文化观察，由个人账号而非项目官方发布。）, @johnnyspeedrun（创始人个人号，只提到「stealth」项目名，既没有项目官方账号，也没有任何参与入口或预告。）, @SaxAi_io（已上线运行的手机挖矿/邀请返佣平台，非极早期新项目）, @Riyad_X1（社区KOL/推广号，非项目官号）, @OrechydotFun（已发币上线并完成DEX付费，非极早期）, @crypto_ninjas（新闻媒体号，纯CAS20标准科普解读，不收）, @Spawn（游戏平台，游戏类不收）, @SazidOnX（空投推广KOL号，非项目官号）, @orca_build（AI Agent 桌面工具，基础设施类不收）, @CelestiaOrg（已迁移的旧账号，无推文）, @KaspaCurrency（非官方评论号，无推文）, @aervoapp（$AERV 已于两日前在 Pons 发射台正式发币上线，dev 份额也已销毁；这属于已发币上线，不满足未开盘打新门槛。）
- 404/失效 (1): @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2975)：ufNext=182, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
