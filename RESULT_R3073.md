# RESULT R3073

- 时间：2026-12-17 03:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 146.478 -> 146.309 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1965 -> 2015 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=47 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2884221)

## 新收录 (2 张)

- wasapyagent｜Wasapy｜@wasapyagent｜台子/Meme｜focus:false｜links.x=https://x.com/wasapyagent｜官方账号只有 2 条原创，其中 1 条是预告视频；粉丝 1 人，账号创建仅 1 天，定位为全链 AI 向导，并与 @Polgrapefun 绑定，属于极早期、仍可参与。
- mossai-official｜Moss AI｜@MossAI_Official｜打新｜focus:false｜links.x=https://x.com/MossAI_Official｜AI 代理发行代币协议的官方账号，Moss Private Beta 正开放申请，仅剩 5 天早鸟期，仍可通过任务参与；项目没有发行代币，且尚未全面开放。

## 观察 / 拒绝

- watch (4): @MRMARKETETH（官号极新（12-16 创建）且有独立官网与 Uniswap v4 限价单产品，但 $MRMKT 已在以太坊上线、CA 已公开，属已发币上线而非可参与的早期打新窗口，暂列观察。）, @AgentRack_work（官号极早期（12-03 创建）且有官网与本地推理网关实装说明，但 bio 已挂 CA、属 AI 推理基础设施且无 mint/预售入口，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方账号 @DogeOS 背书的可编程代币发射台，在 Chikyū 测试网运营，社区已开放，可创建和交易代币，属于极早期且仍可参与。）, @jackrockz77（这是个人 CM 账号，不是项目官方账号；其代发 @Noodle_Fi 777 免费 mint、@FeedTheFireRH 等信息时，应改为跟踪对应项目的官方账号，因此本轮只列为 watch，不建卡。）
- reject (21): @swissjack888（老号（2022 年）且 20 条时间线全部为转推、无任何官号原创，属个人 KOL 号，非项目官号。）, @KambingBasih（内容全为 Meteora DLMM 流动性做市盈亏分享，属个人交易分享号，无自有项目、官网或早期参与入口。）, @julian_arcium（Arcium 联合创始人个人号，时间线 20 条全为转推、无官号原创，不属项目官方推特。）, @thehollywood_1（内容为情感故事文案与电影片段搬运，属引流内容号，无任何加密项目、官网或早期参与线索。）, @fair_vc（已发币（bio 直接挂 CA）且产品 Fair Signals/仪表盘已上线运营，属已上线老项目而非极早期可参与机会。）, @mnt_rushmore（高中生个人号，内容为个人成长、活动与日常感叹，非加密项目官方推特。）, @kelsey_pedersen（OpenAI Codex 员工个人号，内容为工作与生活分享，无任何打新或项目官方信息。）, @mynameislunaar（14 粉极小型个人号，仅发布摄影作品（婚礼拍摄等），无项目、官网或加密相关线索。）, @perptools（DEXTools 官方永续 DEX，2024 年已上线并进入 Season 2 积分运营，不是极早期项目。）, @SpiderPool_com（2014 年就存在的老牌矿池，已宣布与 NYSE:OTAI 合并上市，不是早期项目。）, @crypto_ninjas（这是新闻研究媒体账号，搬运行情和链上新闻，不是项目官方账号，也没有早期参与入口。）, @repponet（代币已上线，且已有年经常性收入（ARR）和回购，推理产品也已公开发布，不是极早期项目。）, @f2pool（为 2013 年起运营的大型矿池，属于老牌基础设施项目，没有早期代币分发。）, @jared（该账号是个人生活账号，没有项目定位，没有代币或产品预告，不属于打新主体。）, @Satflow（比特币 Ordinals 交易与借贷平台自 2023 年起已正式运营，12/1 上线借贷功能，属成熟已上线产品，非极早期可参与的打新机会。）, @itsovercall（$OVER 代币已上线、平台已有真实交易与收入（Top16 预测市场），属已发币运营项目，非极早期。）, @xmaquina（RCM Protocol 已于 12/11 正式上线，项目 2024 年起运营、5.7 万粉，属已上线机构级 RWA 协议，非极早期。）, @triton_one（Solana RPC 与验证节点基础设施服务商，2021 年起运营的老项目，无代币发行或早期参与机会。）, @tydrohq（Aave 借贷市场已在 Ink 上线并接入 Kraken Pro，规模达 10 亿美元，属成熟已上线 DeFi 产品，无早期机会。）, @Re7Labs（DeFi 风控与金库管理服务商，2021 年起运营、多个金库已上线，属成熟机构型项目，无代币发行计划。）, @forevermoney_ai（Bittensor TAO 跨链桥与 RWA 产品已在 Base/Robinhood Chain 上线并发币（COMPUTE.r 已交易），属已上线项目，非极早期。）
- 404/失效 (2): @GIWA_by_, @itzweezyFba
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3074)：ufNext=2015, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
