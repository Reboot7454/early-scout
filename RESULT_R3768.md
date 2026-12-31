# RESULT R3768

- 时间：2026-12-31 20:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.461 -> 108.461 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2428 -> 2478 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=73 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2996277)

## 新收录 (5 张)

- alienrumblenft｜Alien Rumble｜@AlienRumbleNFT｜打新｜focus:false｜links.x=https://x.com/AlienRumbleNFT｜极早期NFT官号，创建2天仅2推，首帖'You're early.'互动2920/280，预热信号强
- useageeeent｜Ageeeent｜@UseAgeeeent｜打新｜focus:false｜links.x=https://x.com/UseAgeeeent｜极早期官号（tw=1）宣布Ageeeent上线，每币配AI新闻agent，仍可参与。
- cutlasspad｜Cutlass｜@CutlassPad｜台子/Meme｜focus:false｜links.x=https://x.com/CutlassPad｜极早期发射台官号（tw=57、fwing=5、2026-12-30 创建），官号自称 0% 抽成并预告即将上线，仍可参与。
- onetapsol｜OneTap｜@onetapsol｜台子/Meme｜focus:false｜links.x=https://x.com/onetapsol｜Solana 交易终端+发射台官号，官宣 Soon on @Pumpfun，tw=2、fwing=5 且仍可参与。
- dusqfi｜Dusq｜@dusqfi｜打新｜focus:false｜links.x=https://x.com/dusqfi｜项目官号仍然处于极早期，12-26 新建；Ink 链上的隐私借贷公开测试网已上线，并且可以免费参与；尚未发币，符合新收录的两条要求。

## 观察 / 拒绝

- watch (4): @Muppetsink（INK链NFT项目官号极早期有官网，但0推文无任何参与/开盘预告，仅bio定位，暂列观察）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium测试网AI agent swarm基础设施，官号明确部署Elysium并开放控制台，极早期可参与。）, @DohmFinance（DOHM 债券周已于 10 月 1 日结束、主网尚未上线，当前无可参与窗口，暂列观察。）, @useanydoor（官号 0 推文、无官网与简介信息，无法确认任何预告或参与方式，暂列观察。）
- reject (25): @MichaelSpyder_（个人旅行博主，内容是非洲旅行vlog，与加密打新无关）, @morganstanley72（刷量撸毛号，反复发地址与验证码，非项目官方）, @Morkiexyz（与同类刷量号一致，反复发地址与Code，无项目实体）, @vikthorityy（个人号转发为主，仅替他人BlockBondETH做带码推广，非项目官方）, @blingblinglolaa（GMGN团队成员个人KOL号，非新项目官号）, @Franky7（中文个人KOL，内容为新闻/电竞/活动推广，非项目官方）, @MMMusol（个人KOL号，内容是AI使用心得与宏观评论，非项目官方）, @bibisister0508（社区大使/个人KOL号，内容为互动与项目方联名，非项目官方）, @AttentionMining（已发币上线（$ATTN）的广告平台，属老项目非极早期打新。）, @Treggs6（个人KOL号，讨论Launch to Seed观点，非项目官号。）, @amiasmg（QED投资人个人号，非项目官号。）, @StarknetBro（Starknet社区KOL号，无项目官号预告。）, @MynerBtcMine（已在Raydium发币上线（MBTC），属已发币项目非极早期打新。）, @luciaprotocol（已发币$LCI并开启空投与TGE计划，属已上线项目非极早期。）, @QEDInvestors（VC机构号，非项目官号。）, @bestinslotxyz（BRC20/BRC2.0老牌基础设施团队，非极早期打新。）, @StarkMoustache（$STACHE 已发币上线约两个月、持币地址 175+，属已上线老 meme 号，非极早期。）, @Bakxys（LayerZero CBO Simon Baksys 的个人号，非项目官号且无打新事件。）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发币上线，属已上线成熟项目。）, @Ducatstable（Ducat 主网已于 12 月 16 日上线、代币与奖励计划已流通，非极早期打新。）, @blakecduncan（Alchemy 区块链基础设施员工的个人账号，非项目官号，无打新事件。）, @decentrek（Ethlabs 创始人 Derek Chiang 的个人号，属个人观点账号，无发行事件。）, @Chrwisman（该账号是创始人个人号；Spawnix 为 AI 智能体沙盒基础设施，不属于打新，且规则明确个人号和基础设施不收录。）, @echulshin（New Eden 联创个人号，非项目官号；发文为观点与产品动态，无 mint 或参与入口，个人号不收录。）, @LoopScale（Loopscale 已是运行中的成熟借贷协议，多条金库上线并接入外部资产，并非极早期，不能收录。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3769)：ufNext=2478, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
