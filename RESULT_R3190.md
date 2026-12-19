# RESULT R3190

- 时间：2026-12-19 14:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 74（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 2、Mentions 1 + 候选复核 26）
- GetXAPI: balance_total 129.544 -> 129.462 | spendUsdEst≈0.0720
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1581 -> 1631 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=9 nonNft=9 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=25)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=421, bytes=2943117)

## 新收录 (1 张)

- robloxdevsolana｜The Roblox Dev｜@RobloxDevSOLANA｜台子/Meme｜focus:false｜links.x=https://x.com/RobloxDevSOLANA｜官号和官网当天刚上线，一个 AI agent 在 pump.fun 一边发布 Roblox 游戏一边挂币；SOL 奖励活动还在进行，仍可参与，属于极早期项目，应该收录。

## 观察 / 拒绝

- watch (1): @Irregularheadss（3,222 枚 Irregular Heads 已于 9/15 完成免费 mint，全部 reveal 完毕并更换了 OpenSea slug；项目不属于极早期，当前也没有可参与额度。12-19 只新发了一篇文章，后续动作待观察，暂不建卡。）
- reject (11): @p0kadevil86（这是 2021 年注册的个人号，发的内容是为 $Donut 社区做 TG 贴纸来拉盘，不是项目自己的官方推特。）, @kus_inaa（这是 NFT 藏家和 Space 主持的个人号，内容都是转发 Nylum 免费领取、NoodleFi 白名单这类第三方项目，不是项目自己的官方推特。）, @cruelhandeth（这是 Ink 生态团队成员的个人号，主要在讲 Kraken Launch、$TENEO 等别人的项目还有生态基金，不是新项目的官方推特。）, @blitzkrieg1999（这是土耳其的个人加密和 NFT 号，20 条里只有 3 条原创，主要是转推和参加别人的 allowlist，不是项目官号。）, @MazeOfGains（这是已经在运营的 Ink 链游，老游戏迁移后重新开放，不是新代币发射；按规则游戏类一般不收录。）, @saprmarks（这是 Anthropic 的 AI 安全研究员个人号，内容都是 AI 政策和安全研究，和加密打新无关。）, @guillaume_boni（这是儿童 AI 产品 Marble 的创始人个人号，内容都是 AI 产品的日常，不是加密打新项目。）, @alecwilcock（这是 ElevenLabs 负责社媒的个人号，内容都是 AI 音频和配音推广，不是加密打新项目。）, @srijitiyer（这是斯坦福 AI 研究的个人号，内容是 GPT 的演示和求职活动，不是加密项目官号。）, @hypecasinocc（$HYPEC 已公布合约并上线，还做了 16% 锁仓与结算验证，属于已发币项目；且它是 Hyperliquid 上的博彩平台，不是极早期可参与打新，剔除。）, @StarknetGaming（这是 Starknet 游戏资讯聚合与社区账号，自研的 Q-Day 只是免费、无需钱包的互动小游戏，属于游戏/媒体号，不是可打新项目，剔除。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3191)：ufNext=1631, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
