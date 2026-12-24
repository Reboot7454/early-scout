# RESULT R3424

- 时间：2026-12-24 11:57 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.48 -> 115.477 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 813 -> 863 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=85 nonNft=84 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2933748)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @kaicathyc（OpenAI 安全对齐负责人个人号，内容为 AI 研究报告，无任何代币/发射线索。）, @Rollins_eth（NFT/DeFi 研究型 KOL，只评论他人项目，自身无可参与发射。）, @RichieRich_xyz（社区/合作经理型 KOL，做抽奖与推广他人 NFT，无自家可参与项目。）, @deepenfi（$DEEPEN 已发币上线并持续回购销毁，无 mint/预售窗口，属已上线项目。）, @Mazrul8（个人 degen 号，内容为喊单、骂政治与他人地址，无官方项目。）, @thenetwork_com（人物搜索引擎站，非加密项目，官号近两年仅 2 条转推无原创预告。）, @ryanthawks（个人算力/AI 投资账号，讨论 coding harness，与打新无关。）, @hm_arnold（Turnkey COO 个人号，仅转发公司产品宣传，无早期可参与发射。）, @jonasgeiping（ML 学者个人号，只讨论 AI 论文与评审文化，无加密项目。）, @MinoicAI（工业 AI 初创公司官号，有早期预告与高浏览视频，但无代币/链上发射，不属加密打新。）, @rivool_finance（巴西理财顾问B2B新银行，产品已落地并获奖，无打新或发行预告。）, @maestrobots（成熟多链交易机器人，Maestro One已上线，非极早期打新项目。）, @amiasmg（QED Investors合伙人个人号，VC观点分享，非项目发射。）, @Testnetly（测试网导航与教程媒体号，聚合他人项目，非自身发行。）, @dobprotocol（RWA代币化基础设施功能已上线，无mint/代币发行预告。）, @unseendotmoney（隐私基建已上线并发行$UNSEEN，有销毁与市场，已非极早期。）, @QEDInvestors（老牌金融科技VC机构号，投资观点内容，非项目发射。）, @fixedratescan（DeFi固定利率数据媒体号，统计行情非项目打新。）, @pocketcoded（某项目吉祥物账号，仅1条旧推，无独立项目与发行信息。）, @Bakxys（LayerZero Labs CBO个人号，高管观点，非项目发射或打新。）, @maxibitcat（比特币/Kaspa 话题个人评论号，非项目官方账号，也没有任何打新或参与线索。）, @LayerZero_Labs（LayerZero 官方关联号，但项目已成熟且 $ZRO 早已上线，仅有国库增持公告，不是极早期项目，也没有参与窗口。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊/智能账户技术讨论，非项目官号，无发行信息。）, @nexchain_ai（$NEX 预售已关闭并已在 Uniswap 上币、开放领取；该项目已过首发阶段，不再是极早期项目，也没有参与窗口。）, @zama_fhe（只发布 1 条转推的 redirect 号（简介“Now @zama”），无原创动态、无开盘或参与信息。）, @ElanInsights（加密货币数据与行情速报媒体号，不是项目官方账号，无任何代币发行或可参与事件。）, @LoopScale（Solana 链上借贷协议已上线运营多年，近期只是产品更新和金库公告，不属于极早期新开盘。）, @KairosGems（Solana Meme 喊单晒单 KOL 号，不是项目官方账号，内容全为事后收益战报，无任何早期参与入口。）, @HalseyHuth（PayBox/Moonpay 个人员工号，内容为 AI 与 x402 技术话题，不是项目官方账号，无发行信息。）, @BullishCalls_（Solana Meme 喊单引流号，要求私信加入 TG 付费群；不是项目官方账号，全是事后晒单，风险极高。）, @PayBox（PayBox 是已经上线的 AI Agent 钱包产品，支持 iOS、Android、桌面端和网页端，并非极早期可参与的打新，也没有 mint 或预售，属于已上线的基础设施项目。）, @Immortal_ADP（Immortal Airdrops 是第三方空投资讯和推广聚合号，只编写简报和推广软文，并非项目官方号。）, @kleffew94（Kevin 是个人技术 KOL，x402 合著者；他的推文讨论 AI Agent 交互和 OpenAI Skydive，并非项目官方号。）, @phantom_web3（该账号是社区管理员兼内容创作者的个人号，内容为泛泛的 Web3 提问和参与他人 Early Access，并非项目官方推特。）
- 404/失效 (4): @https, @giwa, @vy_network, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3425)：ufNext=863, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
