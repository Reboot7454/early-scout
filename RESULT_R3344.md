# RESULT R3344

- 时间：2026-12-22 19:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 124（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 5、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 117.541 -> 117.402 | spendUsdEst≈0.1220
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3047 -> 3097 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=358, bytes=2878758)

## 新收录 (4 张)

- inkprotocolamm｜INK Protocol｜@inkprotocolamm｜台子/Meme｜focus:false｜links.x=https://x.com/inkprotocolamm｜Ink L2 上独立发射台，官号 2026-12-03 新建、仅 94 次开盘，仍可通过 Ink League 积分/Mosaic 奖励参与
- cascadeonink｜Cascade｜@Cascadeonink｜台子/Meme｜focus:false｜links.x=https://x.com/Cascadeonink｜官号明发视频预告「Cascade launchpad 即将上线 @inkonchain」，极早期（284 粉/29 推）且仍可参与
- ekkomarkets｜Ekko｜@ekkomarkets｜台子/Meme｜focus:false｜links.x=https://x.com/ekkomarkets｜极早期官号（tw=3、fwing=3）发布产品预告视频，Compute/AI 永续与预测市场仍可参与
- keeper-sol｜KEEPER｜@_keeper_sol｜台子/Meme｜focus:false｜links.x=https://x.com/_keeper_sol｜极早期 Solana 发射台，基于 Meteora 联合曲线，0% 平台费、创作者保留交易费；官号仅 2 条推文，官网已上线且仍可参与。

## 观察 / 拒绝

- watch (1): @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（tw=26、fwing=5）发布 Starknet 无许可 NFT 发射台预告视频，仍可参与）
- reject (29): @YokaiCapital（个人 quant KOL，内容全在喊单已上线、8500 持有人的 Solana Classic，非极早期可参与项目）, @nigel_brown75（英国政治宣传号（Reform UK），与加密打新无关）, @andy_the_thief（英国政治讽刺号，与加密打新无关）, @ClaraKit2（英国政治立场个人号，无加密项目）, @BritsAndProudUK（英国政治宣传号，非加密项目）, @twxapi（Twitter/X 数据搜索 API 基础设施服务，无代币/发射台，按规则基础设施不收）, @BhushitAgarwal（Circle 员工个人号，非项目官号）, @SpaceSRM（太空遮阳伞科研/公益组织，非加密项目）, @ManifestTrade（Solana 现货 CLOB 已上线运营，非极早期打新项目）, @packedcc（创作者终端已上线多链运营，非极早期打新）, @LayerZero_Labs（LayerZero 官方实体号，已发币 ZRO，非极早期）, @voutwallet（RGB 比特币钱包已上线运营，非极早期打新）, @Testnetly（测试网聚合媒体号，非项目方打新）, @RollAMate（EVVM 基础设施项目，非打新/发射台）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号）, @arilitan（LayerZero 前高管个人号，非项目官号）, @freedom_browser（去中心化移动浏览器产品，仅股权融资与 TestFlight 测试，无代币/铸造，属基础设施不收。）, @trustit01（空投/返佣聚合个人号，转发 VeryChat、Gido 等挖矿推广与拉新链接，非项目官号。）, @hackhackai（Solana 生态 AI 审计服务商，B2B 安全产品，无代币发行或铸造入口。）, @zeno_traders（AI 永续合约 Prop Firm 自营挑战平台，2025 年已运营，无代币发行线索。）, @amiasmg（QED Investors 合伙人个人号，仅有 VC 观点与转发，非项目官号。）, @usebido（采购软件初创 Bido，官号明确没有代币，获 Colosseum 投资，属产品公司。）, @QEDInvestors（Fintech 风险投资机构官号，发布行业报告与播客，非打新项目。）, @cultdot_fun（Solana AI 发射台 CULT，$CULT 已于 12-21 上线 pump.fun、白名单关闭，错过收录窗口。）, @Bakxys（LayerZero Labs CBO 个人号，主要为 ATLAS 等代言转发，非独立项目官号。）, @MattD18612280（个人号，非项目官号；EscapeHub 已上线（Google Play App+网页），可免费发币，不在极早期，无 mint/预售可参与窗口。）, @blakecduncan（Alchemy 工程师个人号，推文为以太坊/后量子/开发者技术评论，无项目发行或打新预告。）, @TheInsumerModel（InsumerAPI 为已上线的钱包条件校验 API，按次收费 0.05 美元，属基础设施，无代币发行或早期可参与窗口。）, @LoopScale（Solana 订单簿借贷协议已上线运营多年、3.6 万粉，属成熟老项目，无早期打新窗口。）
- 404/失效 (2): @Lift, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3345)：ufNext=3097, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
