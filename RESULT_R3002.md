# RESULT R3002

- 时间：2026-12-15 15:56 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 17.562 -> 17.377 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1532 -> 1582 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2820912)

## 新收录 (4 张)

- hyperloop-fi｜Hyperloop Finance｜@hyperloop_fi_｜打新｜focus:false｜links.x=https://x.com/hyperloop_fi_｜极早期 DeFi 协议官号：非清算借贷搭配 put 保护，官号自发布 Awakening 进度预览，仍处预上线可参与阶段
- roster-fi｜Roster Finance｜@roster_fi｜打新｜focus:false｜links.x=https://x.com/roster_fi｜极早期 Solana 协议官号：代币化股票/Pre-IPO 定义风险杠杆，连续多日官号自发预热，尚无上线入口
- llms-pad｜llms｜@llms_pad｜台子/Meme｜focus:false｜links.x=https://x.com/llms_pad｜极早期发射台官号（tw=1、今日建号、有独立官网与视频首发），以 AI 模型推理为标的发币，仍可参与
- oniginft｜Onigi (オニギ)｜@OnigiNFT｜打新｜focus:false｜links.x=https://x.com/OnigiNFT｜极早期官号（113 粉/4 推）多次官宣 free mint soon、网站 coming soon，仍可参与

## 观察 / 拒绝

- watch (6): @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方推特，Tolly RGB 比特币原生发射台已在 signet 开放，早期且仍可参与。）, @wickbacktrade（官网与简介指向 Hyperliquid 清算险产品，但官号 0 推文、无参与入口，暂列观察。）, @_wayland（私募 Pre-IPO 通道刚上线 Neuralink，但仅限合格投资者、非链上代币打新，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（26 粉/13 推）发布视频预告：由 @DogeOS 支持的模块化代币发射台，Going online soon）, @outrun_market（官网与 Solana 定位存在，但官号 0 条原创推文、无任何预告，先列入观察）, @UWBcapital（这个新账号仅在简介（bio）里写了「Coming Soon...」，没有任何推文、官网或参与方式，无法确认项目类型和参与路径，所以先放到观察名单。）
- reject (24): @ImperialPerps（多资产永续合约交易终端已上线（closed beta），仅有产品更新与集成公告，无代币/积分发行或打新动作）, @Cresco0m（儿童金融教育 App 已开公测，仅用虚拟积分，无真实代币或链上发行，不符合打新收录）, @realfi_co（sUSDrf 已上线运行（市值约 $3.2M、10.5% APY、Euler 金库），属已发币上线老项目）, @jpomie（PayPal 支付高管个人号，仅讨论 agentic commerce，非项目官号）, @robertjfclarke（个人号（Satflow/Qbit 创始人），内容为 Ledger 漏洞预警与个人分享，无新项目发行预告）, @divikkk1（个人开发者号，为自己网站发的 pumpfun meme 币 $LAST，非项目官号）, @jack__sanford（Sherlock CEO 个人号，内容为 PQC/安全审计评论，非打新项目官号）, @LayerZero_Labs（LayerZero Labs 公司实体号，ZRO 代币早已上线，非早期打新机会。）, @bitflow（Stacks 上成熟 DEX，产品与代币均已上线，非极早期项目。）, @DiscoveryAlert（澳洲 ASX 矿业股票资讯订阅服务，非加密项目，不属打新范围。）, @crypto_ninjas（加密新闻媒体号，仅报道 CAS20 等标准，非项目官号。）, @pantheonvaults（Creator Index Vault 已上线 90 个、代币已流通发放收益，非早期可参与。）, @NEMO_AI_HUB（App 已上架、代币已流通挖矿，靠大使返利扩张，非极早期项目。）, @caleb_banister（LayerZero 联合创始人个人号，无任何项目预告，按规则不收个人号。）, @GraniteBTC（2023 年成立的老牌 BTC 借贷协议，积分计划已运行，非极早期亦无新发行）, @dogeunicom（项目已上线主网并发行 $CARDI 代币，属已发币老项目）, @arilitan（LayerZero 前 COO 个人号，无项目/无发行预告）, @PinkBrains_io（DeFi 研究/内容工作室媒体号（DefiIgnas 联创），非项目官号）, @oonacompany（账号 0 推文、无官网无预告，仅 bio 两词，无任何可验证信号）, @amiasmg（QED Investors 合伙人个人号，仅 VC/金融科技评论，无项目发行）, @BARRIERest2026（新建账号（9 粉/0 推），仅 bio「barrier-ing things」，无官网无预告）, @QEDInvestors（这是传统 fintech 风险投资机构（VC）的官方账号，不是项目的发行账号，也没有任何发币、mint 或预售活动，因此不收录。）, @VelarBTC（2023 年的老项目，已发行 $VELAR 代币并做过回购，2026 年 1 月 PerpDEX 还出现过盗币事件，因此不符合极早期打新标准。）, @Bakxys（这是 LayerZero Labs 高管 Simon Baksys 的个人账号，不是项目官方账号，也不符合极早期打新标准。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3003)：ufNext=1582, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
