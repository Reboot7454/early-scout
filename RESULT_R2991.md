# RESULT R2991

- 时间：2026-12-15 10:25 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 20.456 -> 20.255 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 982 -> 1032 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=50 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=373, bytes=2813359)

## 新收录 (3 张)

- addpolynium｜Polynium｜@AddPolynium｜台子/Meme｜focus:false｜links.x=https://x.com/AddPolynium｜极早期官号（tw351、fwing5），Robinhood Chain DLMM 发射台，官号持续发布产品预告，仍可参与。
- halcorhq｜Halcor｜@halcorHQ｜打新｜focus:false｜links.x=https://x.com/halcorHQ｜极早期官号（tw71、fwing12），AI 工程工作室并已发 $HALC 代币，官号发布产品预告，仍可参与。
- poqum-wallet｜Poqum Wallet｜@Poqum_wallet｜打新｜focus:false｜links.x=https://x.com/Poqum_wallet｜官号发布后量子比特币钱包并已上线主网，属极早期可参与项目。

## 观察 / 拒绝

- watch (3): @uselystra（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（tw14、fwing2），官号发布产品预告视频与图片，AI 算力代币化项目仍可参与。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号发布 RGB 比特币原生发射台与 signet 测试网，仍可参与，属极早期打新。）, @hey_its_doodoo（新号无任何推文，仅bio称即将在以太坊推出，无官号预告内容可核实。）
- reject (24): @unsynned（个人号，内容为宗教与生活随笔，无项目或打新信息。）, @realfi_co（已上线稳定币产品并有 APY 数据，属已发币老项目，非极早期。）, @Oliver6768（个人 CEO 号，内容为 AI 产品演示，非项目官号。）, @0xhimark（个人号，内容为 milady 图片与闲聊，无项目预告。）, @Jun__Yoo（研究员个人号，内容为行业分析，非项目官号。）, @AliHamza3389（KOL 个人号，推广已发币 meme 挖矿，非极早期官号。）, @CoralCore_（NFT DAO 欢迎成员公告，无打新或代币预告，非极早期打新项目。）, @bitflow（Stacks 上成熟 DEX，已上线运营多年，非极早期打新。）, @crypto_ninjas（新闻媒体号，仅科普解读 CAS20 等标准，非项目官号。）, @QasedNetwork（$QSD 已发币上线并有池子，属已上线项目，非极早期。）, @GraniteBTC（已运营的比特币借贷协议，非极早期打新。）, @pantheonvaults（已上线 90 个 Creator Index Vault 的成熟产品，非极早期。）, @NoosProtocol（NOOS 已发币并运行主网排放，属已上线项目。）, @VelarBTC（已上线 DEX 且近期发生漏洞事件，非极早期打新。）, @one_bns（Stacks 上成熟 BNS 身份项目，非极早期打新。）, @ArkadikoFinance（2021年上线老项目，Stacks稳定币协议，已发币，非极早期。）, @zkcodex（钱包追踪工具，已上线运营，属基础设施非打新。）, @JackieWupimc（个人号，内容为玄学布道与TapeOut社区宣传，非项目官号。）, @stx（STXTools已更名Tenero的老项目，账号仅转推，非极早期。）, @FairOnBNB（BNB Chain上已发币$FAIR并持续分红，属已上线meme发射台，非极早期。）, @perptools（DEXTools旗下perp DEX，已上线运营，非极早期。）, @FelixWu88888（个人号，TapeOut社区线下活动主理人，非项目官号。）, @0xifreqs（链上研究KOL个人号，内容为数据分析与自建工具，非项目官号。）, @xing8047（个人号，内容为游戏推广与个人言论，非项目官号。）
- 404/失效 (5): @Orbitalxyz, @ship_armada, @getponte, @valuedotmarket, @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2992)：ufNext=1032, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
