# RESULT R3329

- 时间：2026-12-22 12:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 73（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 2、Mentions 1 + 候选复核 36）
- GetXAPI: balance_total 119.247 -> 119.161 | spendUsdEst≈0.0710
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2297 -> 2347 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=13 nonNft=13 | keywordSentToDs=8 | nonKwSentToDs=10 (probed=28)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=343, bytes=2854808)

## 新收录 (3 张)

- litecoinvm｜LitVM｜@LitecoinVM｜打新｜focus:false｜links.x=https://x.com/LitecoinVM｜这是 Litecoin 生态的 zkVM L2，LitForge 测试网已上线，主网 V2 进入收尾与审计阶段，官号持续发布预告且尚无代币上线，仍处早期可参与。
- blazarbotchain｜Blazar Bot Chain｜@blazarbotchain｜挖矿｜focus:false｜links.x=https://x.com/blazarbotchain｜这是极早期 PoW 公链（$BBC），官号已开 0 手续费 PPLNS 矿池并发布 v0.1.0-beta.2 节点与浏览器，公平发射无预挖，现在可直接挖矿参与。
- ryfinite｜Ryfinite｜@ryfinite｜打新｜focus:false｜links.x=https://x.com/ryfinite｜$RFN 的 Launchpool 仍在进行（目标 TGE 为 2027 Q1），完成 Quest 赚 Gems 可换配额，官号活跃且代币尚未正式上线，属仍可参与的早期项目。

## 观察 / 拒绝

- watch (4): @appllamaio（AI 应用「品味层」官号，13218 关注但仅 3 个互关，全网只见模型基准与 remix 演示视频，无任何代币、mint、白名单或预售入口，暂非打新标的，留观察。）, @zerosync_（ZeroSync 官方号，自 2022 年起做比特币证明系统，近期开源 Argo 并推广 Shielded CSV，项目本身已上线主网、属基础设施，无代币/mint 入口，先列观察。）, @idealgroup（ideal 官方号，712 关注 5 互关、2026-01 新建，属极早期；已宣布 Shielded CSV 实验性主网上线与 MORPS，但无代币、无 mint/预售/白名单，先观察下轮。）, @Greywick_hq（Canton 上的 cLTC 已上线，官号预告场地挂牌与储备页要“coming soon”，但暂无代币/mint 参与入口，先观察。）
- reject (11): @SachinHMx（链上金融研究/科普 KOL 号，内容是稳定币、借贷利率、隐私生态长图解读，无自有项目与任何发行预告，按 KOL/媒体号不收。）, @robin_linus（BitVM 作者、Stanford 博士生个人号，内容是研究方向与观点争辩，属个人号而非项目官号，不收。）, @liameagen（ideal 联合创始人个人号，仅发 MORPS 论文、dev call 与 Argo 论文链接，属团队成员个人号，不收。）, @therealyingtong（ideal 团队成员个人号（简介已被标注 offline），内容为感谢、会议与隐私议题，无独立项目发行，不收。）, @NullPenguin（Overtake Games 联创个人号，内容为消费/娱乐行业碎片化观点，属个人号且指向游戏平台，不收。）, @overtake_games（1v1 现金移动游戏平台官方号，47 关注、仅 2 条含糊推文，属游戏项目且无任何发行线索，按游戏类不收。）, @hesxbett（在线博彩站推广号，1 关注 2 条推文即发「前 100 名免转」拉新码，属 GO盘/博彩广告，不收。）, @CanaryFunds（Canary Capital 是纳斯达克加密 ETF 发行商，已上市 INJC/SOLC/HBR 等产品，属于机构老项目，并非极早期打新。）, @perptools（这是 DEXTools 官方永续 DEX，已上线运营并已有 $TOOLS 代币（正申请 CMC 收录），Season 2 积分属于运营活动，并非极早期打新。）, @XMAQUINA（RCM Series 01 是证券化 RCM Notes，面向受限辖区且需做合格投资者审核，并非公开的链上打新，且该官号有 5.7 万粉丝，并非极早期。）, @xlayer（0 推文、无简介仅 58 粉，唯一线索是第三方 WatchLink，无法确认项目实体与可参与方式。）
- 404/失效 (1): @sparkdotfi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3330)：ufNext=2347, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
