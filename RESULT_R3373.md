# RESULT R3373

- 时间：2026-12-23 10:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.255 -> 116.254 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1380 -> 1430 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=364, bytes=2889470)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @TruePrintSeal（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（fan48/fwing4）且自述 opens Jan 2027、founding spots 可 DM 参与，属官号自预告的早期项目。）, @ZKGraph（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet/Solana 上量子抗性代币发射协议，官号仅 4 条推文近期开始预热，属极早期发射台仍可参与。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet免许可NFT发射台主网已上线且Genesis铸造中，极早期仍可参与）
- reject (31): @degentrix（Visa高管个人号，仅行业观点，无项目或打新预告）, @rushb_game（浏览器游戏已上线运营，游戏类不收）, @DRPC777（个人KOL号，转推为主，无自有项目预告）, @SealCove_（AI代理工作市场，属基础设施，非打新标的）, @PayneLarkin3（英国政治个人号，与加密无关）, @quackle_io（AI代理互联基础设施，非打新标的）, @antonzoi（个人创始人号，内容为AI与数学项目，非打新）, @0xAlee_9（个人号推广自建memecoin，已上线交易，非极早期）, @SoliXBT（个人KOL号，推广第三方协议，无自有项目）, @briancheong（个人号讨论AI代理协议，无打新或mint预告）, @Quotrons404（ERC-404 收藏品已在 Ink 上线并在 OpenSea 二级交易，属已上线项目，无新 mint/参与窗口。）, @Brokers_on_Ink（4,444 经纪人 NFT 已 mint 并运行（Perps beta live），属已上线项目，无新 mint 窗口。）, @Testnetly（测试网指南与任务聚合工具长期运营，属已上线工具/基础设施，不极早期也无新发行窗口。）, @squinkfun（$SQUINK 代币与 Squink NFT 均已上线，属已发币项目，无新 mint 窗口。）, @CrowLabai（Solana memecoin 数据终端已长期运营，属已上线工具，不极早期且无可参与窗口。）, @Peplord（PulseChain 社区 KOL 个人号，非项目官方号，不符合收录对象。）, @CrusherHODL（PulseChain 社区 KOL 个人号，非项目官方号，不符合收录对象。）, @QRLedger（QRL 为 2017 年即上线的抗量子 L1 老项目已发币，不符合极早期要求。）, @bittensor（成熟AI去中心化网络官方号，非极早期，官号无原创推文）, @PQabelian（老牌抗量子L1，$ABEL代币早已上线，非极早期）, @QANplatform（抗量子L1老项目，主网代码审计阶段已发币，非极早期）, @cellframenet（2018年老项目官方号，当前为节点版本发布，非打新阶段）, @quranium_org（抗量子L1已上线发币，老项目非极早期）, @dr_pegger（PulseChain个人分析师号，非项目官方号）, @VexicanHexican（Hex/PulseChain社区个人号，非项目官方账号）, @DeFiTriggs（PulseChain个人社区账号，喊单为主无发行）, @yourfriendSOMMI（YouTube加密KOL个人号，非项目官方号）, @OfficialSUN（仅有1条2011年「kinda hot here」个人玩笑推文、1个关注，官网名 iburnyoualive.com 也非加密项目，无任何项目定位或官号预告，属个人/玩梗账号。）, @perptools（DEXTools 官方永续合约平台，5.5万关注、产品已上线并有 $TOOLS 与 CMC 上币申请、Season 2 积分活动，属已发币成熟项目而非极早期。）, @anza_xyz（Solana 核心工程团队（Agave/Codama 维护方），属协议基础设施公司，无代币发行或打新预告，按规则基础设施不收。）, @multisig（Squads 为 Solana 多签基础设施，近推文几乎全是转推、仅一条与 Coinbase 合作公告，属成熟基建项目，无打新或极早期预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3374)：ufNext=1430, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
