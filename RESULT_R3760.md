# RESULT R3760

- 时间：2026-12-31 16:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.582 -> 108.579 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2028 -> 2078 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=79 nonNft=74 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=400, bytes=3005142)

## 新收录 (1 张)

- stablepadxlayer｜StablePad｜@StablePadXlayer｜台子/Meme｜focus:false｜links.x=https://x.com/StablePadXlayer｜X Layer 稳定币发射台官方号刚宣布上线，仅 48 粉/4 推，极早期且任何人可立即参与自创稳定币并分享收益。

## 观察 / 拒绝

- watch (2): @PrivateLayerxyz（这是 X Layer 上 ZK 隐私 USDC 支付的极早期官号（1 条推、2 个粉丝），但官号未给出 mint、空投或 whitelist 等任何参与入口，因此先列入观察。）, @RunningJarvis（这是 Starknet 上 AI 人设项目的极早期官号（发布 $STRK 相关段子视频/图文内容），但未见 mint、空投或任何可参与入口，因此列入观察。）
- reject (31): @seenaNFT（这是像素艺术家的个人号，只替 @OtherkingdomNFT 宣传白名单，不是项目官方账号。）, @thenrthfox（这是个人 KOL/collab manager，推文全是转推，没有原创信息，也没有项目方动作。）, @0xnag1（这是个人账号，发些碎念段子和行情碎语，账号自述为 Chibbywrld 创意总监，不是项目官方账号。）, @spark888（这是中文个人账号，做交易复盘和行情随笔，不是项目官方账号，也没有新发资产预告。）, @Franky7（这是个人账号，主要做体育和 AI 话题，并在 Polymarket 做交易，不是项目官方账号。）, @MMMusol（这是个人账号，发布 AI 和美股宏观内容（并且是 @SWUFEBA 创始人），不是项目官方账号。）, @bibisister0508（这是个人/KOL 账号，主要做社群，并担任 BitgetWallet 大使，日常内容是行情和生活，不是项目官方，也没有具体发行预告。）, @sr_faucet（这是一个 Solana meme 项目，已经发币并上线交易（自称已有约 4-6 万持有人），不属于极早期，也不存在仍可参与的首发。）, @Treggs6（个人KOL号，讨论Launch to Seed与代币观点，非项目官号且无自身可参与打新。）, @caissonone（X Layer发射台已上线运营并已发$ONE代币，属已上线老项目，非极早期。）, @StarknetBro（Starknet社区meme/社群号，仅发图片与口号，无项目预告或可参与打新。）, @saturn_credit（已上线运营的链上信贷产品，已部署数千万资金，非极早期打新。）, @tudum（无推文、无简介、无项目信息，无法判断。）, @luciaprotocol（已发$LCI并开启Season 1空投与TGE计划，属已上线项目，非极早期。）, @amiasmg（QED投资人个人号，仅转推与观点，非项目官号。）, @StarkMoustache（已发$STACHE代币并上线贴纸等，属已发币项目，非极早期。）, @deltaausd（已上线运营的合成稳定币产品，TVL约34万美元，非极早期。）, @QEDInvestors（风投机构官号，发布行业报告与观点，非打新项目。）, @Bakxys（LayerZero CBO 个人号，发布公司业务观点，非独立项目官号，也无极早期新发行。）, @LayerZero_Labs（LayerZero 官方主体账号，ZRO 已发币并大额回购，属成熟老项目，非极早期仍可参与。）, @ZimbabweReview（津巴布韦宏观经济与税收政策解读媒体号，非加密项目，也无打新行为。）, @blakecduncan（Alchemy 智能账户工程师个人号，分享技术观点与开发动态，无项目发行或打新。）, @LoopScale（Loopscale 已在多链上线的订单簿借贷协议，TVL 与产品成熟，属已有项目而非极早期打新。）, @HalseyHuth（MoonPay/PayBox 构建者个人号，内容为行业观察与招聘转发，非项目官号。）, @xariaskye（个人账号，时间线以各类返利邀请链接为主；其提到的 Xons Family 属第三方项目，本人非项目官号。）, @PayBox（PayBox 为已上线多端（iOS/Android/Web）的 AI Agent 钱包产品，4.5 万关注，属成熟项目而非极早期打新。）, @newgodev（个人 Web3 安全研究员账号，发布开源小工具与日常内容，无项目发行或打新。）, @kleffew94（个人号（x402 共同作者、前 Coinbase/Replit 员工），非项目官方号，按规则不收个人号。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官方账号，且 LayerZero 早已发币成熟。）, @arilitan（前 LayerZero COO 的个人号，非项目官方，无早期可参与项目。）, @antseed（AI 推理网络项目，已发行 ANTS 代币并上线质押/AIP 治理，属已发币上线非极早期，且非打新类。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3761)：ufNext=2078, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
