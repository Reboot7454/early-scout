# RESULT R3393

- 时间：2026-12-23 20:12 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.93 -> 115.929 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2380 -> 2430 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=370, bytes=2899207)

## 新收录 (2 张)

- ink20app｜ink20｜@ink20app｜打新｜focus:false｜links.x=https://x.com/ink20app｜极早期铭文协议官号（今日新建、仅 1 条推文）首发即开放登记地址与通知，仍可参与
- halley-market｜Halley Market｜@halley_market｜台子/Meme｜focus:false｜links.x=https://x.com/halley_market｜官号明确宣布Fair Launch倒计时2天、$HMT公平发射即将开启，仍可参与

## 观察 / 拒绝

- watch (1): @Qavvixyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（524 粉、fwing 8）刚上线 Solana 后量子发射台，持币免发射费且空投仍可参与）
- reject (31): @adalagent（AI视频SaaS产品号，无代币、mint或白名单等极早期参与线索，不属打新标的）, @Fxmoontrading（外汇、黄金喊单信号频道，非加密打新项目）, @cocoedasf_（个人内容创作者号，推文为日常闲聊，无项目或打新线索）, @icryptan（AI 视频模型评测与行业资讯号，无代币发行或极早期参与入口）, @ArewaGadgetPlug（个人生态贡献者或 KOL 号，只转发第三方 NFT 抽奖，非项目官号）, @Machiz（Lightspeed 风投 CMO 个人号，发投资观点与新官网营销内容，非打新项目）, @PlayAstrocade（AI 游戏创作平台已上线运营、无代币或打新入口，游戏类不收）, @Chinasuck（个人号（9 粉丝），仅发布自身领取铭文与空投的打卡帖，非项目官号）, @Selimtokenf9c（已售出103K SLM预售、KYC与挖矿进行中，属已发币老项目而非极早期可参与打新）, @Auto_Router（AI模型路由工具，非加密打新项目，无代币或mint线索）, @BruceBlue（个人KOL号，内容为AI/量子计算笔记与TapeOut研究，非项目官号）, @Testnetly（测试网聚合导航站，非极早期打新项目，无自有mint）, @ZKGraph（已在Solana与Starknet上线并锁定8.13%供应，属已发币上线项目）, @heypcbai（AI PCB设计工具，非加密打新项目，无代币或mint线索）, @SIMANLABS（加密服务/孵化公司，内容为合作公告与抽奖，非极早期打新项目）, @Peplord（PulseChain/HEX内容KOL号，非项目官号，无mint线索）, @OndoPerps（Ondo旗下永续合约产品已上线交易，属已上线老项目）, @CrusherHODL（PulseChain 个人分析师/KOL 号，发的是行情与他人项目点评，无自有代币、mint 或预售，非打新机会。）, @ProprXYZ（已运营的 perps/预测市场 prop 盘（宣称营收 750 万美元、已发薪），属已上线台子而非极早期打新，且无代币或 mint。）, @dr_pegger（PulseChain 生态个人分析号，原创极少且均为观点贴，无项目方代币/mint 动作。）, @VexicanHexican（HEX/PulseChain 社区个人号，内容为社区喊话与维权，无自有项目或发行。）, @DeFiTriggs（PulseChain 社区个人号，几乎全为转推，仅有喊单式原创，无项目发行。）, @yourfriendSOMMI（4.2 万粉加密行情 YouTuber 个人号，内容为市场情绪与观点，无项目方发行。）, @starkfiapp（Starknet 上的开源 DeFi 终端/CLI 工具，属基础设施类，官号只发版本更新，无代币、mint 或空投预告。）, @susanryanlin（中文生活/读书/行情日常分享个人号，无项目方身份与任何发行信息。）, @TheDinoVox（MultiversX 上已运营多年的 NFT/DEX 生态项目，有现成商店、农场与抽奖活动，非极早期，也无新 mint 预售。）, @0itsali0（MintedNFTs 创始人个人号，业务是收费(100 美元会员)自动 mint 机器人与喊单服务，非极早期可参与打新项目。）, @EShoreSpaceflt（航天摄影个人号，非加密项目，无任何代币或mint预告，不符合新收录两条。）, @SuperRare_Bears（老NFT项目已发币（$RARE等），非极早期，当前只有DAO和staking，无新mint。）, @Jehan_X_07（个人建设者账号，非项目官方推特，发布TapeOut生态进展但非项目官号。）, @EAPESCLUB（2021年老NFT蓝筹项目，已上线且为游戏生态，非极早期新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3394)：ufNext=2430, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
