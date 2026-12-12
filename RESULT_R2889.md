# RESULT R2889

- 时间：2026-12-13 07:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 39.643 -> 39.483 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2116 -> 2166 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=81 nonNft=74 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=438, bytes=2997460)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @ClayStonKz（艺术号持续发GClay预热视频，但无mint时间、白名单等可参与信息，先列观察。）, @unvault（全链NFT平台正进行FCF预售mint，但平台成熟且mint受Pass门控，列观察。）
- reject (26): @RPTGx（个人KOL链上分析号，无项目方打新预告）, @eCalmAlpha（交易社群/工具推广号，非极早期项目）, @sfxnz（个人AI/技术分享号，无项目发行）, @WhatMathMeans（理论物理个人号，与加密打新无关）, @hertzlinechart（已发币上线主网运行的MM项目，非极早期）, @sagrawal（创始人个人号，推广已上线交易平台）, @curious_mind21（个人观点号，无项目发行）, @remi_gai（创始人个人号，推广已上线隐私网络）, @Esk3nder（VC个人号，无项目发行）, @maxime_bucaille（VC投资人个人号，无打新）, @RogueInfra（已运营的Zcash矿池服务，仅提供费率折扣，无新代币发行或可参与打新。）, @BreathOfEstova（Monad上已开Public Alpha的免费MMO游戏，属游戏类，非打新项目。）, @ProjectShiesty（交易工具与Auto Mint Bot已上线、NFT已mint完，非极早期可参与项目。）, @DeVinci__Bot（已运行的Elysium/Robinhood链喊单Bot，非新部署或打新项目。）, @playcambria（代币$RSGP已上线交易、游戏已运营，属老项目非极早期打新。）, @VampsOnChain（官号bio显示4,444枚已4分钟mint完，免费mint已结束不再可参与。）, @CCFF00club（自身ERC-6551会员合集已发行，现仅向持仓者发放合作方free mint名额，无自身新铸造。）, @TGRC_RH（Goat Ranch合集已发行并有地板价，当前仅社区抽奖与合作白名单，非极早期打新。）, @rwaperp（RWA永续平台已上线并已进入reduce-only，属成熟产品非早期打新。）, @Payward（Kraken母公司，2013年老牌传统金融/加密基础设施，非极早期打新项目。）, @NoosProtocol（NOOS代币已上线并持续挖矿/销毁，生态成熟，非极早期。）, @PuffinHubx（ICP上meme币+游戏生态已上线运营至36周，非极早期。）, @flarememecoins（Flare网络meme币数据统计/科普账号，非发行方或早期项目。）, @qivaliseu（欧洲大银行主导的欧元稳定币倡议，机构级基础设施，非可参与早期打新。）, @Anchorage（老牌数字资产托管机构，2018年成立，基础设施非打新。）, @RWA_xyz（代币化资产数据看板/合规工具，媒体数据类非项目发行方。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2890)：ufNext=2166, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
