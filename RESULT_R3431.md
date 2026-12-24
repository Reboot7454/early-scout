# RESULT R3431

- 时间：2026-12-24 15:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 158（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.408 -> 115.403 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1163 -> 1213 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=83 nonNft=81 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=394, bytes=2943295)

## 新收录 (3 张)

- doughpools｜Dough｜@doughpools｜台子/Meme｜focus:false｜links.x=https://x.com/doughpools｜Solana 极早期发射台官号，平台仍可参与发币/质押/LP挖矿，符合两条新收录要求。
- launchgolems｜Golems｜@launchgolems｜台子/Meme｜focus:false｜links.x=https://x.com/launchgolems｜极早期Solana发射台，官号已发$GOLEM并持续更新AI代币机制，仍可参与。
- inkscription-ai｜Inkscription｜@Inkscription_ai｜挖矿｜focus:false｜links.x=https://x.com/Inkscription_ai｜极早期Ink链AI挖矿协议，官号明确MINT 10AM UTC开盘，仍可参与。

## 观察 / 拒绝

- watch (2): @dogcowCLARUS（$CLARUS 已发币并在 dexscreener 上线，属已上线 meme；账号极新列观察不建卡。）, @grinchpolarbear（$GRINCH 已在 PumpFun 发币并有 CA，纪录片直播带热度，但属已发币上线，列观察。）
- reject (29): @0xZhuya（个人中文量化/喊单 KOL 号，非项目官号。）, @rocketinspirit（个人加密分析号，非项目官号。）, @fvckingdegen（个人 degen/动画师账号，非项目官号。）, @max_romana（个人 AI 视频博主，简介明确 NO cryptos。）, @merscovsol（纯疫情新闻号，无加密项目、代币或可参与信息。）, @nikhilgeorge（个人账号/Substack 作者，非加密项目官号。）, @tydrohq（成熟借贷协议（TVL $1B、Kraken Pro 集成），非极早期打新。）, @maestrobots（成熟多链交易机器人，非极早期打新项目。）, @Testnetly（测试网聚合媒体/工具号，非项目官号打新。）, @unseendotmoney（已发币并上线多市场，属成熟项目非极早期。）, @pocketcoded（仅1条推文的吉祥物账号，无项目预告。）, @OpenUncensored（AI API服务商，非加密打新项目。）, @refuselessai（AI API服务商，非加密打新项目。）, @Tokenized99（Pi挖矿KOL个人号，非项目官号。）, @silkcompute（AI API服务商，非加密打新项目。）, @OrcaRouter（AI 模型网关/BYOK API 服务，无代币发行、mint 或打新预告，属基础设施不收。）, @aimlapi（聚合 1 万+模型的 AI API 平台，2024 年成立且无代币/发行线索，基础设施不收。）, @Anonrouterai（隐私/无审查 AI 路由 API，无代币、mint 或预售公告，仅基础设施。）, @Oathbreakerai（极早期但为 uncensored AI 会员/API 服务，无代币发行或 mint 线索，基础设施不收。）, @SOCKETProtocol（2021 年老项目，跨链流动性路由基础设施，非打新标的。）, @NoSafeAI（无审查 AI 模型 API 平台，极早期但无代币/mint/预售线索，基础设施不收。）, @crowllmapi（多模型 API 提供商，无代币、mint 或发射台线索，属基础设施不收。）, @AstoriasAi（极早期无审查 AI 服务号，无代币/发行/打新线索，基础设施不收。）, @AskMorse（私有 AI 平台（API/聊天），无代币发行或打新预告，属基础设施不收。）, @RouterHubSI（abliterated 模型 API 提供商，虽有免费额度但无代币/预售/mint，基础设施不收。）, @uncensoredlabs0（这是提供「无审查」大模型API的付费服务商，只发布模型上线与降价信息，没有代币、没有mint、也没有空投活动，属于纯AI基础设施。）, @LyberAI（该账号托管无审查模型的API服务商，发布的都是模型上线信息与速度对比营销，没有代币发行或早期参与机制。）, @hinokisecurity（账号只发布 CVE 漏洞情报与「进攻性安全模型」宣传，属于安全内容或产品号，没有加密代币或打新行为。）, @mayan（这是 2022 年就已上线的跨链聚合器，属于成熟老项目，并且仍停留在上线或推广阶段，不符合「极早期、仍可参与」的条件。）
- 404/失效 (2): @Lift, @OxZooro
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3432)：ufNext=1213, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
