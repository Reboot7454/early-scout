# RESULT R3313

- 时间：2026-12-22 04:05 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 47（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 1 + 候选复核 20）
- GetXAPI: balance_total 120.33 -> 120.277 | spendUsdEst≈0.0450
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1497 -> 1547 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=1 nonNft=1 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2886528)

## 新收录 (2 张)

- inkzifun｜Inkzi｜@inkzifun｜台子/Meme｜focus:false｜links.x=https://x.com/inkzifun｜Ink 链极早期发射台，官号 12-21 刚宣布主网 LIVE，并给出 $INKZI、$ZIX5 合约地址；该平台仍可参与，符合极早期发射台收录要求。
- wired-strategy｜Wired Strategy｜@wired_strategy｜台子/Meme｜focus:false｜links.x=https://x.com/wired_strategy｜Ink 主网上新发行的 $WSTRAT 策略代币，官方 12-22 凌晨才公布合约地址；该代币交易费用全部用于买入 $WIRED，属极早期、仍可参与的新开盘。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @Vechki（个人 KOL 账号，发布的内容为 Telegram 技巧、X 改版和 GPT 链接分享，无自有打新项目。）, @hesxbett（在线博彩赌场，已运营并招揽用户，仅发注册送转促销，非打新或发射台项目。）, @0xundess（个人 NFT mint 代打服务账号，只发布托管铸造记录并与其他代打者争论，并非项目方。）, @OntorWeb（个人账号因旧账号丢失而重新运营，内容为个人叙事，无任何项目、代币或上线预告。）, @SuperAppInc（AI 团队协作聊天产品，推特零推文且无任何加密资产、mint 或预售要素，属基础设施、AI 产品。）, @BlockScholes（2020 年成立的加密衍生品数据分析机构，只发布研报和波动率数据，属老牌基础设施或媒体。）, @twilightlabs（跨链私有现金与抵押品基础设施，仅 1 条观点推文，无代币、mint 或参与入口，属于基础设施。）, @natal1e_c（个人 VC 及开源硬件 vlog 账号，内容为 3D 打印小电脑日记，无项目代币或打新要素。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3314)：ufNext=1547, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
