# RESULT R3427

- 时间：2026-12-24 13:27 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.452 -> 115.451 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 963 -> 1013 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2938527)

## 新收录 (1 张)

- dragonxchain｜DragonX｜@DragonXchain｜挖矿｜focus:false｜links.x=https://x.com/DragonXchain｜官方自有隐私 PoW 链，100% 公平启动，RandomX CPU 挖矿仍可参与；刚接入 NordPool 仍在找首个区块，处于极早期

## 观察 / 拒绝

- watch (2): @Testnetly（测试网任务聚合/教程平台，自身无 mint 或预售、也没有发币信号；仅可作为测试网线索来源进行观察）, @HandlesLink（项目官方号且极早期（tw=28，fwing 低），但产品已上线且未见代币/mint/激励，列观察待发射线索。）
- reject (31): @grinchpolarbear（已发币$GRINCH并上线PumpFun，属已上线老项目，非极早期打新。）, @nikhilgeorge（个人号，内容为Substack写作，非项目官号。）, @Mazrul8（个人degen号，仅转发/喊单他人代币，非项目官号。）, @lastlightink（免费浏览器游戏，属游戏类，按规则不收。）, @0xZhuya（中文KOL/分析师个人号，非项目官号。）, @DennehyNiall（个人创始人/评论号，内容为行业观点，非项目官号。）, @nickstarz（个人安全/AI博主，非加密项目官号。）, @Official_Axil（RWA收益金库已上线运营，属老项目/基础设施，非极早期打新。）, @max_romana（个人AI/模拟生命视频博主，明确声明无加密，非项目官号。）, @merscovsol（MERS疫情新闻资讯号，非加密项目官号。）, @votesa（个人 KOL/交易员账号，以调侃内容和交易叙事为主，并非可参与的项目方）, @maestrobots（成熟 Telegram 交易机器人平台（5.7万粉），已上线多年、多链集成，属老项目基础设施）, @unseendotmoney（$UNSEEN 已发币流通并有销毁/市场价与永续合约，属已上线项目，按规则不收）, @pocketcoded（仅为 @pocketappx 的吉祥物账号，只有 1 条旧推，无任何发售/参与动作）, @SOCKETProtocol（成熟跨链基础设施（4.8万粉、2021年至今），无新发售动作，自称 LZ 未核验）, @mayan（成熟跨链兑换协议（3.5万粉、2022年至今，已有代币与稳定成交量），并非极早期）, @TacBuild（主网已上线、已完成代币置换，近期还发生跨链桥安全事件，属老项目风险期）, @UnaBehindMars（个人 KOL 号（自述 crypto KOL/妻子/投资者），内容以 TapeOut 叙事与行情感悟为主，并非项目方）, @misaENFP（OKX 品牌经理个人 KOL 号，属成熟平台员工个人号，非新项目官号，按规则不收。）, @zakk_okx（OKX Wallet/X Layer 团队成员个人号，成熟平台非极早期项目官号。）, @hetzerLin（AI 视频教学类个人 KOL 号，依靠 Misa 社群互动，无项目/发射信息。）, @nodemonkes（2023 年 Ordinals 10k 老项目，早已发行并成熟交易，不符合极早期门槛。）, @mingren86（160 粉的个人 KOL 号，只做 TapeOut/BEM 喊单分析，非项目官方推特。）, @Cokobar（尼日利亚/伦敦线下演出与活动票务推广号，与加密打新无关。）, @ray_mingyuan（个人 KOL 分析号，讨论 ORDOK 等二级行情，无任何官方发射信息。）, @bitcoin2themars（个人 KOL 号，连续喊单 TapeOut/BEM 与矿机，非项目官方推特。）, @Mrl_Ling（手办/cosplay 周边预售号，虽有 pre-order 与 coming soon 但非加密资产项目。）, @EShoreSpaceflt（个人航天爱好者账号，仅发布自制浏览器小游戏，无代币发行或可参与的加密打新，非项目官方融资。）, @nodemonkesbot（NodeMonkes Ordinals 老项目的销售播报机器人，非极早期、无新发行可参与。）, @martin23_sen（TapeOut/Firsto 生态的KOL推广号，$BEM已上线交易，属老项目社区宣传非极早期打新。）, @sendmoodz（Ekubo 个人贡献者账号，讨论成熟DEX与AI代理话题，无新代币或早期机会。）
- 404/失效 (1): @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3428)：ufNext=1013, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
