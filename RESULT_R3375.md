# RESULT R3375

- 时间：2026-12-23 11:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.235 -> 116.228 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1480 -> 1530 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=367, bytes=2893841)

## 新收录 (2 张)

- madmoodrebels｜Mad Mood Rebels｜@MadMoodRebels｜打新｜focus:false｜links.x=https://x.com/MadMoodRebels｜该项目是Robinhood Chain上的极早期NFT项目，官号已发Genesis Collection预告，Early Rebel注册和白名单入口开放，Mint TBA，符合「官号预告、极早期、仍可参与」的收录门槛。
- zeropad0｜Zeropad｜@zeropad0｜台子/Meme｜focus:false｜links.x=https://x.com/zeropad0｜极早期官号（tw=2、fwing=5）自宣LayerZero发射台已上线，仍可参与，符合收录。

## 观察 / 拒绝

- watch (2): @boroboro_roboto（该账号是新注册、0推文、无bio、无官网，无法确认项目主体与可参与动作，暂列观察，待下轮复核是否有官号预告。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期（32粉/5推友/2026-12-08建号）Starknet无许可NFT发射台，官号确认Genesis 3,333 付费STRK mint 已开且可参与。）
- reject (30): @DRPC777（该账号为个人KOL号，推文多为AI视频、预测类日常，没有项目方预告，也没有可参与的早期打新。）, @PayneLarkin3（该账号为英国政治话题个人号，与加密项目打新完全无关。）, @KrakenWalletHQ（该账号为Kraken Wallet官方产品号；产品已成熟上线，该账号并非极早期、仍可参与的打新项目。）, @0xAlee_9（该账号为个人艺术家号，自称在hookitfun发meme $LEO，且交易对与CA已上线，属已发币上线的个人项目而非极早期打新。）, @SoliXBT（该账号为个人开发者KOL号，内容主要是行情感想和第三方项目推广，它不是项目官号，也没有自身项目的打新预告。）, @briancheong（该账号为个人号，讨论AI代理协议AEP构想；没有可参与的代币、mint 或白名单机制，因此不构成打新项目。）, @chheplo（该账号是KissanAI创始人个人号，内容为AI农业模型和模型评测日常，没有加密打新或代币预告。）, @degentrix（该账号为Visa高管个人号，发布产品管理和AI行业观点，没有加密项目或打新预告。）, @TruePrintSeal（链上研究/情报平台，非打新发射或可参与早期项目，属基础设施类。）, @ZKGraph（已发币（Solana上pump地址）且已锁仓，属已上线项目，非极早期。）, @EKG369PLS（PulseChain DEX行情/筛选工具，属基础设施工具，非打新项目。）, @Testnetly（测试网任务聚合/教程平台，属基础设施与内容号，非打新。）, @Peplord（PulseChain生态KOL/资讯号，非项目官号，无打新动作。）, @CrusherHODL（PulseChain个人分析师/KOL号，非项目官号。）, @QRLedger（2017年老项目已发币（$QRL），非极早期。）, @bittensor（已上线成熟项目，官号仅转推无原创，非极早期。）, @PQabelian（2022年已发币（$ABEL）的量子抗性L1，非极早期。）, @QANplatform（2019年成立的老牌抗量子L1，测试网维护与主网审计，已有币，非早期可参与打新。）, @cellframenet（2018年老项目，当前仅为节点5.8稳定版发布与升级公告，非新打新。）, @quranium_org（已发币的抗量子L1项目，推文仅为理念宣传，无新mint或早期参与入口。）, @dr_pegger（个人宏观分析KOL，只谈PulseChain行情观点，无项目发射。）, @VexicanHexican（HEX/PulseChain社区个人KOL，内容为喊单与情绪帖，无新项目。）, @DeFiTriggs（PulseChain个人喊单KOL，内容为代币涨跌点评，无新项目发射。）, @yourfriendSOMMI（大型加密宏观YouTuber/KOL，只做行情评论，非项目方。）, @perptools（DEXTools旗下合约DEX，已发币上线并申请CMC收录，属成熟台子非早期打新。）, @zkcodex（已运营的钱包追踪/任务工具（GIWA Sepolia水龙头等），非新发射或可参与打新。）, @OfficialSUN（只有1条2025年玩笑推文（“kinda hot here!”），无项目官网定位、无代币/铸造/预告线索，属个人娱乐号，非打新项目。）, @conduitxyz（成熟企业级链基础设施服务商（2022年起、3万+粉），属基础设施类且非极早期，无新资产/开盘动作，按规则不收。）, @anza_xyz（Solana 核心工程团队官号，属基础设施与成熟组织，无代币发行或打新动作，按规则不收。）, @multisig（Squads 为成熟 Solana 多签基础设施（2万+粉，已与 Coinbase 合作），非极早期、无打新/铸造窗口，按规则不收。）
- 404/失效 (1): @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3376)：ufNext=1530, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
