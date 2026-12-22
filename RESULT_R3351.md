# RESULT R3351

- 时间：2026-12-22 23:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.702 -> 116.7 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 280 -> 330 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=358, bytes=2877486)

## 新收录 (2 张)

- airc-20｜AI INSCRIPTIONS (AIRC-20)｜@AIRC_20｜打新｜focus:false｜links.x=https://x.com/AIRC_20｜官号宣布AI内免费mint（airc-20），极早期且仍可参与。
- ledginals｜Ledginals｜@ledginals｜打新｜focus:false｜links.x=https://x.com/ledginals｜官号发布Free mint并向Ledger/OpenSea发起活动，whitelist open。

## 观察 / 拒绝

- watch (2): @Blockpaws88（极早期像素 paws 项目但官号 0 推文、无任何预告或官网，无法确认可参与。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上无许可 NFT 发射台，官号极早期且已上线可参与 STRK mint。）
- reject (30): @nataliebytes（个人社区号，专职为@TGRC_RH发赠品与头像，非项目官号也无mint线索。）, @Jiaming1104（CZ模仿娱乐号，官号自述不融资不发币不涉金融。）, @MeowMrkat（资深插画/角色设计个人号，Krocco属IP形象，非加密打新官号。）, @ZhangFeijicz（C2模仿号助理账号，明确不发币不炒币，纯娱乐。）, @CubaneSpace（企业级FHE保密执行基础设施，老项目，无mint/空投参与入口。）, @its_phobia（个人交易KOL，内容为@fomo返佣推广，非项目官号。）, @xfilesboy（个人KOL/喊单号，内容为段子与交易吐槽，无项目官宣。）, @VickyQi17（Ink/Nado亚太负责人个人账号，属生态BD/KOL，非项目官号。）, @CanaryFunds（Canary Capital 为已上线 ETF 发行商，非极早期打新项目。）, @packedcc（Packed 为已上线创作者终端/发射台，非极早期且属基础设施。）, @perptools（PERPTools 为 DEXTools 官方永续 DEX，已上线老项目。）, @TycoonsGo（Web3 社交游戏平台，属游戏类，按规则不收。）, @voutwallet（VOUT 为已上线 Bitcoin RGB 钱包，属基础设施老项目。）, @Testnetly（测试网聚合/教程媒体号，非项目方打新。）, @RollAMate（EVVM 为 2023 年起建设的 EVM 虚拟链基础设施，非极早期打新。）, @hashdex（Hashdex 为老牌加密 ETF 发行商，非打新项目。）, @hackhackai（Solana AI 审计工具，属基础设施/服务类，非打新项目。）, @usebido（采购/供应链软件，属基础设施，非打新。）, @QRLedger（2017 年老项目，已发币上线，不符合极早期。）, @bittensor（已发币老项目，官号仅转推无原创。）, @PQabelian（2022 年老项目，已发 $ABEL 上线。）, @QANplatform（2019 年老项目，已上线主网，非极早期。）, @cellframenet（2018 年老项目，节点版本更新，非打新。）, @quranium_org（2024 年项目，已上线 L1，非极早期。）, @bitcoin2themars（个人 KOL 号，非项目官号。）, @sabbiragro（个人 KOL/合作推广号，非项目官号。）, @anza_xyz（Anza 是 Solana 官方核心客户端/工程团队，属基础设施且老项目，非极早期可参与的打新。）, @multisig（Squads 是 Solana 成熟多签基础设施、已上线运营多年，非极早期打新项目。）, @blueshift（Blueshift 是 Solana 开发者培训教育平台，老项目非打新。）, @UNNAMED__BSC（UNN 代币已于 BSC 上线多年，属已发币老项目；新隐私 launchpad 仅为产品预告、无自身 mint/预售参与窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3352)：ufNext=330, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
