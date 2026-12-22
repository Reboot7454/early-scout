# RESULT R3350

- 时间：2026-12-22 22:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.721 -> 116.718 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 230 -> 280 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=358, bytes=2877498)

## 新收录 (4 张)

- enoxswap｜ENOXSWAP / EnoxPad｜@enoxswap｜台子/Meme｜focus:false｜links.x=https://x.com/enoxswap｜BNB Chain 极早期发射台 EnoxPad（联合曲线发币→自动毕业到 PancakeSwap）开放 beta，官号明确「anyone can launch」，合约已验证，仍可参与。
- avioprotocol｜Avio｜@avioprotocol｜打新｜focus:false｜links.x=https://x.com/avioprotocol｜账号 12-20 才新建、仅 25 推，Discord #alpha-1 捕获；官号确认 $AVIO 于 12-22 刚上 Robinhood Chain 与 Base，并预告 clanker_world 发射，极早期且仍可参与。
- freedom-browser｜Freedom Browser｜@freedom_browser｜打新｜focus:false｜links.x=https://x.com/freedom_browser｜极早期官号（2026-11 建号、21 推），已开放公开 TestFlight 公测并明确为社区留份额，仍可参与。
- seanxeai｜Seanxe｜@seanxeai｜打新｜focus:false｜links.x=https://x.com/seanxeai｜官号 12-21 新建、当日宣布 $SEANXE 上线 Robinhood Chain 并发 CA，免费额度+钱包登录仍可参与，属极早期项目官号首发。

## 观察 / 拒绝

- watch (4): @Nodaltracesi（SI基础设施/Agent工具，非打新发射，官号无mint/预售预告）, @Blockpaws88（极早期像素项目但官号0推文，无任何预告或官网）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 极早期免许可 NFT 发射台（30 粉），官号确认主网已上线并开放 Genesis 付费 STRK 铸造，仍可参与。）, @FabricBloc（极早期 agent 支付护栏基础设施（23 粉），官号仅开放功能内测申请，暂无代币/铸造等参与信号，本轮列观察。）
- reject (26): @hryhorii77（个人开发者号（10万+推文），只聊 base 生态/代币化股票与 bankr 排行，无新项目发行或参与入口。）, @LorimerVentures（风险投资机构官号，只谈 enterprise/fintech 被投公司，无任何代币发行与参与路径。）, @stanisloou（个人 KOL/生态社区号（@clanker_world 社区），只做链上数据点评，非项目官号、无自身发行。）, @nataliebytes（个人 KOL 抽奖号，为 @TGRC_RH 做 giveaway，非项目官号、无自身发行。）, @Jiaming1104（娱乐模仿搞笑号，官号明确声明不融资、不发币、不涉金融，与打新无关。）, @MeowMrkat（艺术家个人号（Krocco 尚未发布、预告主体为 @keepitKrocco），无 mint/白名单/时间，非项目官号也无可参与入口。）, @ZhangFeijicz（助理娱乐号，明确声明「不发币、不炒币、拒绝一切金融活动」，无项目信息。）, @CubaneSpace（加密企业链基础设施（FHE+加密数据库），只做架构科普，无 mint/白名单/空投等参与入口；粉丝关注比也偏高。）, @packedcc（已上线运营的创作者终端/发射台，非极早期新项目）, @amiasmg（个人号，QED投资人，非项目官号）, @TycoonsGo（Web3社交游戏平台，游戏类不收）, @QEDInvestors（老牌风投机构官号，非打新项目）, @93bitmap（KOL/生态建设者个人号，非项目官号）, @RollAMate（EVVM已运营多年，基础设施类，非极早期打新）, @Bakxys（LayerZero CBO个人号，非项目官号）, @voutwallet（已上线运营的BTC RGB钱包，非极早期打新）, @Testnetly（测试网与空投任务教程聚合号，非项目方自身打新，且已持续运营多年、不属极早期。）, @LayerZero_Labs（LayerZero 官方国库号，ZRO 已发币上线属成熟项目，非极早期打新对象。）, @thomasmc（个人开发者号（@veritylab），内容为 Lean4 形式化与后量子签名研究，无打新或参与入口。）, @hackhackai（Solana AI 审计服务商，已商业化卖服务，无代币、铸造或可参与打新入口。）, @JoshuaSWarren（个人号，内容为开源本地 AI 推理工程（SelfForge/NeuralSplice），与加密打新无关。）, @blakecduncan（个人号（Alchemy 工程师），发以太坊 bundler/协议动态，无项目级打新入口。）, @usebido（Solana 上 B2B 采购软件，获 Colosseum 投资，无代币、白名单或任何打新参与入口。）, @Anonrouterai（AI 模型路由/API 服务，官号仅发产品上线与模型上新，无代币、mint、白名单或空投可参与，属基础设施类。）, @meridianinfer（极早期的 Solana 程序形式化验证开源工具开发日志，无代币/空投/白名单可参与，属基础设施类。）, @LoopScale（已上线运行的 Solana 借贷协议，交易量/锁仓成熟且曾发过事故复盘，属已发币上线的老项目。）
- 404/失效 (2): @solcmine, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3351)：ufNext=280, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
