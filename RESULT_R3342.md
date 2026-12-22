# RESULT R3342

- 时间：2026-12-22 18:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 115（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 5、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 117.954 -> 117.83 | spendUsdEst≈0.1130
- smartFollow: {"calls": 17, "newHits": 4, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2947 -> 2997 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2870773)

## 新收录 (1 张)

- alaro-fi｜Alaro｜@Alaro_Fi｜台子/Meme｜focus:false｜links.x=https://x.com/Alaro_Fi｜官号极早期（仅 1 条推、粉丝 23）且明确预告自家 ALARO 代币即将开盘，仍可参与

## 观察 / 拒绝

- watch (4): @CubaneSpace（加密执行公链处于 testnet 期，官网已上线，但官号没有空投、mint 或白名单等入口，暂时观察。）, @qshift_ink（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Ink 链上的发币发射台，官号极早期（2 条推文）已发 coming soon 预告视频，仍可参与。）, @OpenAlmondHQ（该账号极早期，有 1 条转推、无官网和无原创内容，官号尚未开口，暂时列观察并待下轮重判。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 官方 NFT 发射台，极早期（30 粉、25 推）且主线已上线、仍可铸造或发合集）
- reject (29): @fouadmatin（OpenAI 安全负责人的个人号，与加密打新无关。）, @officenoun（该 pumip.fun 上的 $OFFICENOUN、$FLOOR13 memecoin 已上线，属于艺术向项目，无新的发行窗口。）, @hk4788（该账号无任何推文、无官网，也无项目信息，疑似个人号，无法判断为可参与项目。）, @moto_the_shadow（该 Base 上 2000 个 free mint NFT 已全部 SOLD OUT，无参与窗口。）, @SOUCATnnws（该账号是粉丝搬运号，其 bio 内的 SOU 代币已在 pump.fun 上线，且不是项目官方号。）, @BhushitAgarwal（Circle 员工的个人号，推文为行业评论，与打新无关。）, @SpaceSRM（该账号是太空遮阳伞科研非营利组织，做周边商店销售，无加密或代币相关线索。）, @perptools（DEXTools 官方永续 DEX，$TOOLS 早已上线并正申请 CMC 收录，非极早期新标的）, @naviali386（纯空投/测试网推广返佣号，非项目官方推特）, @LayerZero_Labs（LayerZero 官方公司号，ZRO 早已发币上线，非极早期打新标的）, @voutwallet（2023 年起的成熟 BTC RGB 钱包产品，已运营上线，非极早期打新）, @RollAMate（EVVM 属链基础设施/协议研究项目，2023 起长期开发，非打新首发）, @Testnetly（测试网任务聚合与攻略媒体号，非项目自身发行，无打新标的）, @InscribeOnEdge（代币已上线并公布 pump CA，不再满足「极早期仍可参与」，且推文已转入 DEX X Spaces）, @caleb_banister（个人号（LayerZero 联合创始人日常），非项目官方发行号）, @freedom_browser（已融资€410k并上线TestFlight公测，属成熟产品非极早期打新）, @shipxlive（独立产品发布平台，非加密打新/发射台，无代币或mint）, @arilitan（个人号，前LayerZero高管，无项目打新信息）, @hackhackai（Solana AI审计工具，已获黑客松奖项，属基础设施非打新）, @usebido（采购软件项目，已获$250k投资，明确无代币，非打新）, @amiasmg（QED投资人个人号，无项目打新信息）, @cultdot_fun（$CULT已上线pump.fun并完成mint，已发币上线不收）, @trustit01（空投/挖矿推广聚合号，非项目官号）, @QEDInvestors（传统VC机构号，无加密打新内容）, @MattD18612280（EscapeHub已上线App，属已上线发射台，非极早期）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线，非早期打新官号。）, @inkprotocolamm（Ink 上发射台已发 $INKY 并运行 94 次发射，非极早期仍可参与。）, @blakecduncan（Alchemy 工程师个人号，讨论 ETH/AA，无项目发射或参与入口。）, @TheInsumerModel（InsumerAPI 已上线收费 API，属基础设施/工具，无 mint 或早期发射。）
- 404/失效 (1): @Lift
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3343)：ufNext=2997, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
