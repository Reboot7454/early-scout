# RESULT R3541

- 时间：2026-12-27 01:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 113.566 -> 113.558 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 429 -> 479 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=22 nonNft=21 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=419, bytes=2999635)

## 新收录 (1 张)

- pupi-universe｜Pupi ($PUPI)｜@pupi_universe｜台子/Meme｜focus:false｜links.x=https://x.com/pupi_universe｜BNB 链 Meme 官号公布 Dec 28 公平发射日期，仍可参与。

## 观察 / 拒绝

- watch (4): @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: FLIQ.GG为新一代NFT发射台官方号，白名单开放仍可参与，官号极早期。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发币发射台官号，testnet 已全面开放可立即参与创建交易。）, @FLOPPYexplains（内容似为 FLOP testnet 挖矿的第三方解释号，官号身份未确认，暂观察。）, @cometdotapp（Solana 发币终端已上线运营、推文上千，非极早期且无新发行事件。）
- reject (24): @HarryBee_Yhu（Tier1 KOL个人号，推文为Parimatch、Privana等第三方推广，非项目官方推特。）, @KayonNew19（NFT研究员个人号，发帖为参与他人项目mint，非自有项目官方推特。）, @Hey_Nahid_（内容创作者个人号，推文为加密行情与第三方项目测评，非官方推特。）, @coven_xx（NFT玩家/KOL号，发帖为参与他人mint与打假点评，非自有项目官方推特。）, @stablemark_（Scam研究员/KOL个人号，内容为打假复盘与第三方项目盘点，非官方推特。）, @0xwillypicky（个人alpha号，为@robi20app分发GTD名额，非项目自身官方推特。）, @thequancat（$量子猫已发币上线并登OKX DEX热搜第一，属已上线代币，非极早期打新。）, @ku2125133390752（个人杂谈账号，内容为领铭文与行情闲聊，非项目官方推特。）, @IQIM_Caltech（加州理工量子信息研究所学术号，推文为科普科研，与加密打新无关。）, @tenoninfra（稳定币支付基础设施官号，非打新发行、无 mint 或可参与早期事件。）, @lakzonevn（第三方 Mint 日历聚合与 KOL 号，仅转发他人项目，非自身官方打新。）, @clanker_world（成熟 Base 发币平台，数万粉、数万推，已被大量使用，非极早期。）, @DebotZHT（Debot 中文官方交易工具号，属交易终端非打新项目。）, @basednouns（Based Nouns 已运营成熟，$CHIPS 代币已发上线，不在打新阶段。）, @ChipWorksRWA（$CHIPS 代币已带合约发币上线，属已上线项目不收。）, @Oneswapcc（Canton 链上已上线运行的官方 DEX（含维护公告、原生 USDC、会议活动），非早期可参与打新。）, @andrealopezuria（0 粉个人号，发自家 Base 代币合约与 Telegram 年龄赚币推广，代币已发。）, @goyabean_eth（个人 KOL 号（BasedMining/BasedNouns 持币者），所推 $CHIPS 已发币并给合约地址。）, @RaccooonForge（个人开发者号，分享 TapeCircle/TapeGit 工具更新，无打新或预售。）, @Debot_Official（2021 年成立的成熟链上交易终端官号，产品已上线，属基础设施非打新。）, @DefinitiveFi（已上线多链高级订单交易产品官号，推文均为功能宣传，非早期发行。）, @Jackie1101081（个人创始人号，发 AI 游戏与行业评论，非项目官方推特。）, @EMPEROR158519（个人分析师号，转发/评论 TapeOut 生态与游戏 Chipet，非项目官号且属游戏。）, @xing8047（个人 KOL 号，仅转推与一句 TapeOut 信仰发言，无项目官方信息。）
- 404/失效 (1): @holdcomp
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3542)：ufNext=479, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
