# RESULT R3811

- 时间：2027-01-01 18:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 127（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 106.889 -> 106.87 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1461 -> 1511 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=23 nonNft=21 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=391, bytes=3002770)

## 新收录 (1 张)

- seatdotmoney｜SEATS｜@seatdotmoney｜打新｜focus:false｜links.x=https://x.com/seatdotmoney｜极早期官号（tw=2），官号自宣 Ink 上 2,027 席位、early access 已开放，仍可参与。

## 观察 / 拒绝

- watch (3): @conesdotfun（官号零推文、无任何预告或官网，无法确认项目定位与可参与性。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号；Pre-TGE 空投 Season1 正在开放，仍可参与，TGE 定在 2027 Q1，属于极早期。）, @InkBoundsNft（官号 0 推文、0 关注、无官网与任何预告，仅 bio 有项目定位，先列观察，等官号确认。）
- reject (22): @satstatsapp（已发币上线并持续做回购销毁，属已上线老项目，非极早期打新。）, @CryptoProwess（个人艺术家/KOL 号，讨论 CC0 与铭文观点，非项目官号。）, @CryptoRunnersGG（浏览器像素 RPG 游戏，明确无 NFT 无代币，游戏类不收。）, @drylinemix（个人艺术家号，发作品与日常，非项目官号。）, @WildLands__（浏览器游戏项目，属游戏类，按规则不收。）, @_bankr0bb3r（个人号，做 NFT 抽奖转发，非项目官号。）, @whynotowen（KOL/Alpha 猎人个人号，转发他人 mint 信息，非项目官号。）, @OpenExO（企业培训/咨询机构号，非加密打新项目。）, @leftclickbuynft（老牌艺术家成熟 IP（@leftclicklabz、@clubz_fun），发布的是第12期免费领取，不是极早期新发。）, @Treggs6（个人观点与推广号，只转发他人 Launch to Seed 项目，无自有官方极早期可参与发行。）, @sonsofsatoshi0（2024 年已运行的 Ordinals 合集老项目，近期无新发行或参与窗口。）, @BitcoinMinerPak（巴基斯坦矿机经销与科普号，“COMING SOON”指教育视频，不是代币/NFT 发行。）, @TheAntAcademy（NFT 教育/KOL 号，老项目（2022年），无放出的极早期发行与参与入口。）, @Tokenized99（Pi Network/手机挖矿推广号，全是邀请码与第三方挖矿 App，无官方发行。）, @AirdropKor_eth（个人空投/挖矿 KOL 号，只是转述 @flop_labs、@arcus_xyz 等第三方，非项目官号。）, @DennisFurrer（个人开发者号，Arena 为 Elysium 上的 PvP perp 产品，属硬排除类别，且无测试网/铸造入口。）, @EMPEROR158519（个人分析师/社区成员号，非任何项目官号，仅推广 TapeOut 生态已上主网产品，无自身可参与的新发行。）, @BadMommyMeta（个人 KOL/商务号，内容为新年祝福与 WL 名单发放，非项目官号且无自身新发行。）, @mycndota（个人开发者/刷分号，内容是自营挖矿与积分实测分享，非项目官号。）, @xing8047（个人比特币硬件 TapeOut 信徒号，仅少量有感短帖与大量转推，非项目官号、无可参与发行。）, @0x_in4nn（个人社区成员/推广号，转发为主，为 @bitcoin2themars/@TapeOutWorld 做二创宣传，非项目官号。）, @HausHoppe（比特币艺术家个人号，本人项目 OrdpoolSpace 已上线运作多时，近期无新 mint，非极早期。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3812)：ufNext=1511, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
