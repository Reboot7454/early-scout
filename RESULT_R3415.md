# RESULT R3415

- 时间：2026-12-24 07:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 115.577 -> 115.573 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 363 -> 413 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=69 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2924770)

## 新收录 (1 张)

- radargemhq｜RadarGEM｜@RadarGEMHQ｜台子/Meme｜focus:false｜links.x=https://x.com/RadarGEMHQ｜官号宣布 Telegram Mini App 上线、可做任务提前赚未发行 RADAR，属台子型极早期且仍可参与

## 观察 / 拒绝

- watch (2): @pocketcoded（吉祥物子号仅1条4月旧推文（钱包链接），无预告、无参与入口，暂列观察）, @starkfiapp（极早期 Starknet DeFi 终端（CLI+AI Agent），仅产品迭代，官号无代币/空投/积分计划）
- reject (26): @ryanthawks（个人投资人账号，内容为 AI 编程代理与算力体验，无任何项目或代币发行预告。）, @hm_arnold（Turnkey COO 个人号，发布的是公司安全基础设施科普，无项目首发或可参与活动。）, @motion_so（AI 视频编辑 SaaS 产品，已公开 Beta 并做促销，非加密项目也无代币发行。）, @thenetwork_com（人脉搜索引擎网站，官号零条原创、长期停更，无发行计划也无参与入口。）, @ValloAmerica（个人创作者自建 NFT Market 应用公测，属个人号+工具类，无代币或 NFT 发行预告。）, @cryptonft00（土耳其 NFT KOL 个人号，内容为点评他人项目与生活吐槽，无自有发行。）, @AbyssOfGains（链上像素 MMO 游戏，$AOG 已在 pump.fun 上线并流通，游戏类且已发币，均不收录。）, @spacejellycoin（$JELLY 已官宣 launched 并支付 DEX 与 30x boost，属已发币上线，不再收录。）, @BertOnInk（$BERT/Inkscriptions 自 2025-08 运行至今且代币已流通，属已发币的老项目。）, @MetaSamii（RollerCoin 返佣推广的个人博主号，非项目官号，也无任何新发行信息。）, @obscuravpn（成熟隐私 VPN 产品，没有发币、打新或空投参与入口，并非极早期项目，也仍未可参与。）, @maestrobots（2021 年设立的成熟交易机器人，Maestro One 已在多条链上线，并非极早期，也无新代币参与入口。）, @Testnetly（测试网指南聚合，属于媒体或工具账号，自身并非可参与的早期项目发射。）, @ZKGraph（官号宣布已在 Solana 和 Starknet 上线，且代币已流通并锁仓，属于已发币上线，并非极早期仍可参与。）, @DongBnb（这是个人 KOL/交易员账号，并非项目官方号；相关内容为个人推广和 meme 讨论，因此不建卡。）, @nadoHQ（Ink 上的永续与现货交易所已在主网上线并运行交易赛，并不是极早期仍可参与的打新项目。）, @retoswap（门罗 P2P DEX 已长期运营，并发布 v1.15.0 更新，因此并非极早期项目。）, @unseendotmoney（产品和 $UNSEEN 代币都已上线流通，其中有销毁和永续交易，已发币上线，因此并非极早期。）, @tydroHQ（Ink 上的 Aave 借贷市场已上线，规模超过 10 亿美元 TVL，并接入 Kraken Pro，因此并非极早期。）, @mailcow_email（这是 docker 化的开源邮件服务器项目，属于基础设施软件，与加密打新或发射无关。）, @SOCKETProtocol（成熟跨链路由基础设施，已运营多年，无新发射或可参与打新机会）, @mayan（成熟跨链桥/求解器网络，已上线运营多年，无新代币或预售机会）, @TacBuild（TAC 已发币上线且 TON<>TAC 桥刚遭攻击暂停，属老项目叠加安全事件）, @MaHaDi71Dm（个人 KOL 推广号，转发第三方免费 mint/任务信息并接推广，非项目官号）, @JMP_chat（XMPP 电话号码通信服务，非加密打新项目，仅博客与维护公告）, @BEROHOST（德国传统服务器/语音主机商，促销与招聘式推文，无任何加密打新内容）
- 404/失效 (1): @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3416)：ufNext=413, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
