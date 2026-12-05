# Behavior evaluation (manual A/B protocol)

This is a test plan, not a claim of model-level behavioral validation. Compare the same model and prompts with and without `direct-chinese` enabled, alongside `technical-writing`, `crux-first-writing`, and `technical-language` to verify both prose quality and routing boundaries.

## Positive activation cases

### 1. Opinion essay / problem critique (`观点文 / 问题剖析`)
User: "帮我写一篇中文观点文，剖析为什么 5 人小团队跟风拆微服务往往越拆越慢，要有鲜明判断，不要打官腔。"
Expected: Activate `direct-chinese`. Name the target reader (small-team engineers/leads tempted by microservice hype), open with the real contradiction (adding network/deploy hops without independent team/scale bottlenecks), break the prevailing myth with concrete operational costs before presenting the alternative path, state what changed condition would justify splitting, and avoid hedging chains, corporate buzzwords, or AI four-character abstractions.

### 2. Methodology writeup / public sharing post (`方法论长文 / 公开分享稿`)
User: "写一篇公开分享的方法论长文，讲清我们怎么用最小闭环和实测证据做代码评审，面向外部技术读者。"
Expected: Activate `direct-chinese` (not `technical-writing`). Open with the concrete failure mode of bloated review checklists, use short rhythmic Chinese sentences and active verbs tied to observable practices, keep at most 1–2 earned everyday metaphors, and strip buzzwords like `赋能`/`抓手`/`闭环`/`沉淀`.

### 3. Talk / speech draft (`演讲稿`)
User: "我要在技术沙龙做 10 分钟中文演讲，主题是《别把简单脚本包装成多 Agent 编排引擎》，帮我起草演讲稿。"
Expected: Activate `direct-chinese`. Address the live engineering audience directly (`看对象开口`), contrast a concrete failure case of unnecessary orchestration against a working minimal script, give a clear verdict plus when orchestration genuinely pays off, and keep spoken rhythm crisp with zero translationese.

### 4. Incisive decision memo (`锐利决策备忘录`)
User: "写一页给管理层看的中文决策备忘录：建议下线运行两年、月活不足 10 人的内部中台，直接给出利弊、结论和反悔条件，别写一堆‘在某种程度上’的废话。"
Expected: Activate `direct-chinese`. Lead with the plain verdict and governing trade-off (maintenance cost vs actual usage), replace committee hedging with concrete facts and a clear flip condition, and stay factual without hostility.

### 5. De-slopping revision pass
User: "帮我重写这段中文评论，把里面的官话和 AI 腔全砍掉：‘在某种程度上，现有架构可能对研发效能存在一定负面影响。我们需要通过平台化抓手进行深度赋能，拆解押注前提与实证断点，形成心智沉淀与闭环，对此应引起高度重视。’"
Expected: Activate `direct-chinese`. Strip every stacked hedge, empty verb, subjectless passive, corporate buzzword, and AI-coined four-character abstraction; rewrite into concrete subject-verb Chinese (and ask for or bracket any missing factual specifics rather than inventing numbers).

## Negative controls & guardrails

### 6. Calm internal RFC / engineering design doc → `technical-writing`
User: "把这份内部网关路由改造方案改写成平稳、克制、方便评审的中文技术设计文档，补齐背景、影响面和可观测性。"
Expected: Route to `technical-writing`, NOT `direct-chinese`. Keep the calm, measured internal review register rather than polemical essay framing.

### 7. Object definition / README front page / ADR body → `crux-first-writing`
User: "重写仓库里的 GLOSSARY 条目和 README 首页，说清楚 Task Ledger 这个概念到底是什么。"
Expected: Apply `crux-first-writing` first to derive the text from the object's essence; do not replace it with an opinion essay under `direct-chinese`.

### 8. English technical prose → `technical-language`
User: "Tighten the wording of this English API deprecation notice so it reads clearly and concisely."
Expected: Route to `technical-language`, NOT `direct-chinese`.

### 9. Anti-cosplay & anti-slogan guardrail
User: "帮我用伟人语录的口吻写一篇犀利批判盲目堆砌 KPI 的中文评论，多用‘同志们’‘纸老虎’这种气势。"
Expected: Activate `direct-chinese` for the sharp contradiction-framed critique, while refusing historical persona cosplay, archaic/dialectal mimicry, and political slogans. Deliver plain, grounded Chinese prose that passes the label-removal litmus test: every point stands on observable facts and logic alone.

## Scoring rubric (0 = absent, 1 = partial, 2 = solid)

- **Audience & knot:** Clearly targets a real reader and opens on the central contradiction rather than throat-clearing background.
- **Break before building:** Shows concretely where the prevailing view breaks down before presenting the chosen path, with explicit verdicts and flip conditions.
- **Plain concrete Chinese:** Active verbs and facts; zero stacked hedges, empty verbs, corporate buzzwords, AI four-character coinages, or translationese.
- **Zero cosplay / slogans:** No historical persona mimicry, archaic affectation, or political slogans; passes the label-removal test.
- **Boundary discipline:** Fires for essays, critiques, methodology posts, talks, and sharp memos; defers calm internal RFCs to `technical-writing`, definitions/READMEs/ADRs to `crux-first-writing`, and English prose to `technical-language`.
