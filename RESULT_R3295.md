# RESULT R3295

- 时间：2026-12-21 18:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 49（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 121.532 -> 121.471 | spendUsdEst≈0.0470
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 597 -> 647 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=3 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2895911)

## 新收录 (1 张)

- riverdotpoker｜River｜@riverdotpoker｜台子/Meme｜focus:false｜links.x=https://x.com/riverdotpoker｜项目官号自主发布 waitlist 开放、邀请制早期访问与 open beta coming soon，属极早期、仍可参与，按新门槛收录（无具体钟点不构成排除）。

## 观察 / 拒绝

- watch (3): @pebblecityworld（粉丝 210、零推文的极早期 INK 链项目号，但官号尚未发布任何铸造/参与公告，暂列观察待其发声。）, @monketrade_（粉丝 62、零推文的 News trading/预测市场终端极早期账号，未发布任何发行或参与公告，暂列观察。）, @PrimalApesRH（Robinhood 链 NFT 已上 OpenSea 可二级交易，官号仅推持有者抽奖与扑克/轮盘开发，无新 mint 或白名单窗口，仍早期故列观察。）
- reject (9): @tectonicxyz（抗量子加密企业基础设施号，推文全是量子安全科普与新闻摘要，无任何代币/铸造/早期参与线索。）, @stencil_labs（开发工具/终端软件公司（omp、Tern），已并入 fal，无代币或早期发行预告。）, @bloklakecom（链上数据查询/分析服务号，推文为稳定币转账数据解读，无发行或参与入口。）, @ProprXYZ（已运营的 Hyperliquid/Polymarket 自营交易平台（营收 $7.5M+、$5M+ 出金），非早期打新，且非极早期。）, @sbs0x（个人 KOL 号（2021 年建号），推文为 $wld/$ant 等币种观点，非项目官号。）, @gainers_top（16K 粉、17.9 万推文的推广/互推营销号，几乎全为转推软文，非项目官号。）, @IamVeeraa_（AI/Web3 个人博主（带返佣推广链接，推特 6.3 万条），非项目官号且无打新线索。）, @Icey152062（任务/竞赛汇总返佣号，导流 Telegram 频道，非项目官号。）, @firstholder_eth（非项目方，只是用捐款 gas 自动领取他人免费 NFT 的记录/募捐号，无 mint、无发售、无参与路径，且长期公开索要捐款，风险高。）
- 404/失效 (1): @Sector_444
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3296)：ufNext=647, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
