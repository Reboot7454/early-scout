# RESULT R2975

- 时间：2026-12-15 02:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 132（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 4、Mentions 4 + 候选复核 40）
- GetXAPI: balance_total 24.533 -> 24.356 | spendUsdEst≈0.1300
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 182 -> 232 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=57 | keywordSentToDs=10 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=383, bytes=2843308)

## 新收录 (4 张)

- usedarius｜Darius｜@UseDarius｜打新｜focus:false｜links.x=https://x.com/UseDarius｜Robinhood Chain 上的极早期集中流动性项目，官号 12-14 刚建、官网、文档、TG 机器人齐全，已开始用 $DARIUS 和 clan key 曲线做链上发行，仍可参与。
- coup444｜Coup | sible (GiwaLaunch)｜@Coup444_｜GIWA｜focus:false｜links.x=https://x.com/Coup444_｜GIWA 测试网极早期建设者，自建 GiwaLaunch 测试网发射台仍在更新，可参与。
- ordilinktrade｜OrdiLink｜@OrdiLinkTrade｜台子/Meme｜focus:false｜links.x=https://x.com/OrdiLinkTrade｜官号仅建号 3 天，Solana 上 Ordinals 交易台已上主网并开启 72 小时零手续费，仍可参与。
- aervoapp｜Aervo｜@aervoapp｜打新｜focus:false｜links.x=https://x.com/aervoapp｜官号 12-12 建号，$AERV 刚在 Pons 发射并已烧掉全部 dev 份额，产品与回购燃烧刚启动，仍可参与。

## 观察 / 拒绝

- watch (1): @johnnyspeedrun（bio 自称 stealth 项目联合创始人且有官网，但官号没有发任何项目公告或 mint、上线预告，无法建卡，留待观察。）
- reject (15): @WCMC_Podcast（GPU 算力融资访谈播客，靠 YouTube 视频做内容，属于媒体，没有代币或发射项目。）, @kokos_p0v（个人生活账号（2020 年老号，内容为 TikTok、日常闲聊），没有项目或代币预告。）, @BioStone_chad（全职交易 KOL 账号，靠行情分析和喊单引流 Telegram，不是项目官方账号。）, @christiant5r（Bitpanda 联合 CEO 个人账号 2007 年老号，只发托管安全声明和 BTC 评论，没有新项目或打新线索。）, @dahaozi130（中文量化与 AI 工具博主，只做 GitHub 项目科普，没有加密项目官方身份或打新预告。）, @samanfarid（Formic 机器人公司创始人个人号，属于实体机器人和制造业，不是加密或打新项目。）, @imsharonw（Web3 与 AI 营销 KOL 个人号，以内容输出为主，不是项目官方账号，也没有发行预告。）, @Zergylord（Google DeepMind 研究员个人号，属于大厂 AI 研究内容，与加密或打新无关。）, @crypto_ninjas（加密新闻媒体号，只转载报道，非项目官号，无参与入口。）, @NoosProtocol（NOOS 已主网上线并持续排放与调整 DEX 池，属已发币项目，非极早期。）, @CelestiaOrg（旧迁移号，0 推文，简介明示账号已迁至 @Celestia。）, @KaspaCurrency（自称与 Kaspa 官方无关的评论号，0 推文，非项目官号。）, @rober（0 推文、无简介、无官网，无任何项目信号。）, @robertjfclarke（个人创始人号，仅发 Ledger taproot 安全提醒，非新项目官号。）, @unlostmoney（已上线运行的资产找回服务工具（基础设施），非极早期打新项目，无 mint/预售。）
- 404/失效 (1): @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2976)：ufNext=232, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
