# RESULT R3745

- 时间：2026-12-31 09:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.73 -> 108.721 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1278 -> 1328 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=416, bytes=3022318)

## 新收录 (1 张)

- relaydataeth｜Ethereum Relay Data｜@RelayDataETH｜打新｜focus:false｜links.x=https://x.com/RelayDataETH｜极早期官号（tw=9、fwing=6），有独立官网，$ERD 已上线并持续开展 raid/PvP 玩法，仍可参与

## 观察 / 拒绝

- watch (2): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 X Layer 上的极早期发射台：官号持续更新，单笔即可建币，Uniswap v4 流动性永久锁定，现在仍可参与，符合极早期发射台收录条件。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号正在开放 closed beta，并已上线 pre-TGE 空投（代币尚未发行，TGE 日程为 2027 年第一季度），因此属于极早期且仍可参与的项目。）
- reject (31): @Bullishboyx（NFT 抽奖/转推型 KOL，非项目官号，无自身打新标的）, @farmingdotfun（游戏 MMO 项目，按规则游戏类不收）, @airdropfamer_（空投研究类内容创作者，非项目官号）, @TheBlackZedef（NFT 收藏/晒图个人号，无项目预告）, @Theendin_（个人号，内容为项目评测与推广，非官号）, @prophubpro（预测市场 prop firm 平台，非打新/发射台，属基础设施服务）, @degenscenes（NFT 资讯/alpha 聚合号，非项目官号）, @zacodil（NEAR 生态研究者个人号，内容为 Bittensor 事件分析，非项目官号）, @arminbuilds（OpenAI 员工个人号，非加密项目官号）, @prismprotocolhq（官号已经宣布主网上线，PRISM 代币也已流通（工具按 PRISM 付费、可桥接转入），因此项目属于已上线阶段，不再符合极早期、仍可参与的打新条件。）, @Treggs6（这是个人 KOL 账号，主要发布代币设计观点和 Seedplex 点评，不是项目自己的官方推特。）, @0xmehmeth（这是个人账号，只发过一条晒 flip.money waitlist 排名的帖子，其余都是转推，自身没有项目也没有打新动作。）, @newgodev（这是个人安全研究员账号，只发布开源工具和零散日常，没有代币、mint 或其他可参与事项。）, @zksecurityXYZ（这是密码学审计公司账号，发布审计成果和 zkao、VLean 研究，没有代币发行或任何早期参与入口。）, @AtlasPool_io（这是已经运营的 BTC 独立矿池服务号，只做连接矿机和运维公告，没有代币发行或早期份额可参与。）, @0xTugg（这是个人账号，主要记录日常，以及开发 pair.fund 时的随手内容，不是项目自己的官方推特。）, @interlinkAg（该账号是 InterLink 官方大使的个人推广号，不是项目自己的官方推特；而且 $ITLG 的移动挖矿与质押已经运行多时，不属于极早期。）, @noir_wallet（隐私钱包已上线运营、有融资背书，属成熟产品非极早期打新。）, @syntral_（AI agent 目录工具已上线，非代币/打新项目。）, @AnubisLayer1（主网 4 月已上线、有 DEX 交易量，属成熟 L1 非极早期。）, @ZeroScanNet（LayerZero Zero 链区块浏览器，基础设施类不收。）, @mfanyu17（个人行情 KOL 号，非项目官号。）, @gold_sharpie（大学橄榄球游戏 Mod 号，与加密无关。）, @gloamfi（隐私支付产品已上线并有白皮书，属成熟项目非极早期打新。）, @KrwqCash（韩元稳定币 2025 年已上线，属成熟项目。）, @ustarmax（Web3 创作者网络/媒体号，非打新项目。）, @Fantoumi（Shibu 艺术家个人号，非项目官号。）, @bitcoin2themars（个人KOL号（2011年老地址、中文行情观点），仅为TapeOut等做信心喊话，非项目官号，无新盘可参与。）, @0x0Oda（CT研究型个人号（76粉/3互关），内容为Starknet、Sky等既有项目观点聚合，无自有项目预告。）, @TheAntAcademy（2022年成立的NFT教育/数据分析KOL号，$TAA已发币且持有者441，主推其NFT合集mint，非极早期新项目官号。）, @Chinedux8ia（尼日利亚Enugu地方社交/时事个人号，推文全为当地财富炫耀与足球生活话题，与加密打新无关。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3746)：ufNext=1328, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
