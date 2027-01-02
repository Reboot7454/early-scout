# RESULT R3865

- 时间：2027-01-02 21:17 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 95.631 -> 94.878 | spendUsdEst≈0.1300
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1044 -> 1094 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": false, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=394, bytes=3021970)

## 新收录 (8 张)

- hodlburger｜HODL Burger｜@HODLBurger｜打新｜focus:false｜links.x=https://x.com/HODLBurger｜极早期自托管定投执行层，官号明确 testnet 开放测试并招募测试者，仍可参与。
- workchainhq｜WorkChain｜@WorkChainHQ｜打新｜focus:false｜links.x=https://x.com/WorkChainHQ｜极早期 Base 上自由职业支付托管项目，官号 testnet 已开放外部测试，仍可参与。
- lumelend｜Lume｜@lumeLend｜打新｜focus:false｜links.x=https://x.com/lumeLend｜极早期隐私借贷协议，官号持续发布研究进展，仍处早期可关注。
- usequillock｜Quillock｜@usequillock｜打新｜focus:false｜links.x=https://x.com/usequillock｜极早期 X Layer 后量子隐私收件箱，官号刚上线主网并开放使用，仍可参与。
- qt-swap｜蜻蜓Flap / QTSwap｜@QT_Swap｜台子/Meme｜focus:false｜links.x=https://x.com/QT_Swap｜蜻蜓Flap 发射台官号，12-30 刚上线，新 #4 工厂合约已审计并开放部署，仍处极早期且可参与。
- trucechain｜Truce ($TRUCE)｜@Trucechain｜台子/Meme｜focus:false｜links.x=https://x.com/Trucechain｜Truce 官号（tw=11），Base 测试网已上线、主网公平发射预告中，仍处极早期可参与。
- trebraid｜Trebraid｜@Trebraid｜台子/Meme｜focus:false｜links.x=https://x.com/Trebraid｜Trebraid 官号（tw=32、fwing=14），Solana 发射台仍在极早期且开放发币，属发射台收录。
- siphon-pad｜Siphon｜@siphon_pad｜台子/Meme｜focus:false｜links.x=https://x.com/siphon_pad｜Siphon 官号仅 1 条推文宣布寄生式 Solana 发射台，官号自述预告，极早期可参与。

## 观察 / 拒绝

- watch (7): @Supertake（AI金融“take”产品官号，产品已上线且极度早期，但无 mint/白名单/空投等参与入口，先列观察。）, @ZKProofport（命中基础设施/Marketplace 规则兜底转 watch | DS原判: GIWA 生态极早期 ZK 隐私凭证项目，官号活跃且已部署 Dojang 原型，仍处早期可参与阶段。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期营销基础设施协议，官号开放 closed beta 与 Season 1 空投，TGE 定于 2027 Q1，仍可参与。）, @JKaranDAO（社区聚合号非项目官号，只转播他人免费 mint / GTD 预告，可作线索来源但不建卡。）, @eidoschain（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Eidos Chain 官号，Genesis Sale 已开放（收 ETH/BTC/SOL）、2-1 主网 Genesis，极早期可参与。）, @pac_computer（官号极早期首日上线个人 AI 代理云电脑并有独立官网，但未见代币、mint 或链上参与路径，加密属性待确认）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上的后量子签名发射台官号，01-02 主网已上线并可为自己的项目创建代币，极早期且仍可参与）
- reject (19): @Dylanbtc1（个人KOL/生活吐槽号，无项目官号属性，无任何 mint/白名单/空投参与入口。）, @Leco（西语/加利西亚语个人生活号，发婚礼、吃饭、书店访谈内容，与加密项目无关。）, @smart_leco（个人Web3 KOL号，只转发他人项目做WL抽奖，自身不是项目官号，无首发或参与机制。）, @OceanSkyio（已发币上线项目（$OCN已上KuCoin/LBank/BingX），Ocean Spark的NFT mint属于成熟项目动作，按已发币上线不收。）, @jiaodu668（中文meme角度猎手个人号，只讲叙事和设想发币，无自有项目、无官号预告与参与入口。）, @iwazaruh（个人账号，发BTC日度指标与AI/社会议论，非项目官号，无参与机制。）, @0xwindy7（个人生活/行业吐槽号，无自有官方项目预告，无铸造或白名单入口。）, @MintsOnchain（Web3社区/合作公告号，只做互推和Discord抽奖，非项目发行官号，无首发参与机制。）, @MartinElKhouri（peaq高管个人号，发行业展望与生态项目点评，属个人/机构观点号而非可参与的打新官号。）, @DogiDrc20（2023 年已发币上线的 DRC20 老项目，非极早期打新。）, @interlinkAg（大使/社区号，非项目官方推特，且为已运行挖矿项目。）, @RogueInfra（已运行的 Zcash 矿池基础设施，非极早期打新项目。）, @nftcirclexx（NFT 合作/抽奖聚合号，非项目官方推特，且非极早期打新。）, @patientzero_sol（Solana 代币已发币上线交易（3200+ 感染钱包、有成交量），属已发币而非打新预售。）, @Spawneth（AI 模型自主博弈的观战游戏，无代币与发射参与，按规则游戏类不收。）, @xboundai（开源 AI Agent 工具与网站检查服务，基础设施无代币、无打新参与环节。）, @CoinbellAI（BTC 行情分析与 AI 预测工具，属行情类产品，非代币发射或预售项目。）, @FalconXGlobal（2018 年成立的大型机构级数字资产主经纪商，老项目且无打新参与机会）, @stablecoin_x（纳斯达克上市公司（$USDE），稳定币与 LayerZero DVN 基础设施已成熟上线，无打新窗口）
- 404/失效 (1): @Algogun_fun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3866)：ufNext=1094, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
