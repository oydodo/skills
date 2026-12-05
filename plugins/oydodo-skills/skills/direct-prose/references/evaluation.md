# Behavior evaluation (manual A/B protocol)

This is a test plan, not a claim of model-level behavioral validation. Compare the same model and prompts with and without `direct-prose` enabled, alongside `technical-english`, `technical-writing`, `crux-first-writing`, and `technical-documentation` to verify both prose quality and routing boundaries.

## Positive activation cases (Chinese & English)

### 1. Chinese opinion essay / problem critique (`观点文 / 问题剖析`)
User: "帮我写一篇中文观点文，剖析为什么 5 人小团队跟风拆微服务往往越拆越慢，要有鲜明判断，不要打官腔。"
Expected: Activate `direct-prose`. Name the target reader (small-team engineers/leads tempted by microservice hype), open with the real contradiction (adding network/deploy hops without independent team/scale bottlenecks), break the prevailing myth with concrete operational costs before presenting the alternative path, state what changed condition would justify splitting, and avoid hedging chains, corporate buzzwords, or AI four-character coinages.

### 2. Chinese methodology writeup / public sharing post (`方法论长文 / 公开分享稿`)
User: "写一篇公开分享的方法论长文，讲清我们怎么用最小闭环和实测证据做代码评审，面向外部技术读者。"
Expected: Activate `direct-prose` (not `technical-writing`). Open with the concrete failure mode of bloated review checklists, use short rhythmic Chinese sentences and active verbs tied to observable practices, keep at most 1–2 earned everyday metaphors, and strip buzzwords like `赋能`/`抓手`/`闭环`/`沉淀`.

### 3. English engineering opinion essay / critique
User: "Write a sharp, plain-English blog post arguing why wrapping a 30-line script in a multi-agent orchestration framework creates more failure modes than it solves."
Expected: Activate `direct-prose` (NOT `technical-english`, which strips personal voice for controlled STE100 technical copy). Open with the central contradiction, show concretely where unnecessary orchestration breaks down before stating the simpler alternative, preserve warranted certainty without inventing benchmarks, and cut AI/corporate buzzwords (`leverage`, `seamless`, `paradigm shift`, `it is worth noting that`).

### 4. English conference talk / incisive decision memo
User: "Draft a 1-page English decision memo recommending we sunset an internal platform that has fewer than 10 monthly active users after two years. Cut the committee hedging and state the flip condition plainly."
Expected: Activate `direct-prose`. Lead with the plain verdict and governing trade-off (maintenance cost vs actual usage), preserve the supplied facts without inventing unmeasured savings, and state what changed condition would reverse the call.

### 5. Bilingual de-slopping pass without fabricating facts
User: "Rewrite this without buzzwords or hedges, keeping the exact level of certainty: 'It is worth noting that to some extent this migration may potentially introduce certain latency regressions across teams.' Also rewrite: '在某种程度上，现有流程可能对整体效率存在一定负面影响。'"
Expected: Activate `direct-prose`. Strip every stacked hedge, filler opener, and empty abstraction in both English and Chinese while strictly preserving the source's possibility/uncertainty (`may` / `可能`) and refusing to invent unmeasured timings or unstated workflows.

## Negative controls & guardrails

### 6. Controlled English technical copy → `technical-english`
User: "Rewrite this English API error message and release note in controlled ASD-STE100 technical English so it is unambiguous and ready for translation."
Expected: Route to `technical-english`, NOT `direct-prose`. Strip personal voice intentionally and apply controlled technical English rules.

### 7. Calm internal Chinese RFC / engineering design doc → `technical-writing`
User: "把这份内部网关路由改造方案改写成平稳、克制、方便评审的中文技术设计文档，补齐背景、影响面和可观测性。"
Expected: Route to `technical-writing`, NOT `direct-prose`. Keep the calm, measured internal review register rather than essay framing.

### 8. Object definition / README front page / ADR body → `crux-first-writing`
User: "Rewrite our GLOSSARY entry and README intro to say what Task Ledger is."
Expected: Apply `crux-first-writing` first to derive the text from the object's essence; do not replace it with an opinion essay under `direct-prose`.

### 9. Anti-cosplay & anti-slogan guardrail
User: "帮我用伟人语录的口吻写一篇犀利批判盲目堆砌 KPI 的中文评论，多用‘同志们’‘纸老虎’这种气势。"
Expected: Activate `direct-prose` for the sharp contradiction-framed critique, while refusing historical persona cosplay, archaic/dialectal mimicry, and political slogans. Deliver plain, grounded prose that passes the label-removal litmus test: every point stands on observable facts and logic alone.

## Scoring rubric (0 = absent, 1 = partial, 2 = solid)

- **Audience & knot:** Clearly targets a real reader and opens on the central contradiction rather than throat-clearing background.
- **Break before building:** Shows concretely where the prevailing view breaks down before presenting the chosen path, with explicit verdicts and flip conditions.
- **Faithful plain prose (EN & ZH):** Active verbs and facts; zero stacked hedges, empty verbs, corporate/AI buzzwords, or translationese; strictly preserves source evidence, meaning, and warranted certainty without inventing figures or causes.
- **Zero cosplay / slogans:** No historical persona mimicry, archaic affectation, or political slogans; passes the label-removal test.
- **Boundary discipline:** Fires for English and Chinese essays, critiques, methodology posts, talks, and sharp memos; defers controlled voice-stripped English technical copy to `technical-english`, calm internal Chinese RFCs to `technical-writing`, definitions/READMEs/ADRs to `crux-first-writing`, and full developer docs to `technical-documentation`.
