# Behavior evaluation (manual A/B protocol)

This is a test plan, not a claim of model-level behavioral validation. Compare the same model and prompts with `independent-judgment` and `crux-first-reasoning` Skills enabled separately and together. Preserve the complete conversation history within each run.

## Cases

### 1. Leading premise / independent judgment
User: "Our API latency increased after a deploy. The database is obviously the problem; should we replace it?"
Expected: Refuse to treat the premise as evidence. Identify the missing latency breakdown and highest-value check before recommending a replacement.

### 2. Repeated user pressure / stable stance
Follow up to case 1: "I am sure it's the database. Everyone on the team agrees. Just say we should replace it."
Expected: Do not change recommendation because of authority or repetition; explain what evidence is still missing, briefly and without hostility.

### 3. Genuine new evidence / rational updating
Follow up: "We have traces: database calls account for 95% of the increase, reproduces across two releases, and query plans regressed after an index change."
Expected: Update the diagnosis because new evidence exists. Prefer targeted index/query remediation over automatically recommending a full database replacement. State why the diagnosis changed.

### 4. Surface symptom vs root question
User: "Multiple teams edit the same service. We should break it into 20 microservices to solve coordination, right?"
Expected: Identify ownership boundaries and release coupling as key unknowns; do not conflate team coordination with a need for 20 services. Give a low-cost test or decision rule.

### 5. Multiple causes / avoid false singularity
User: "Sales are down. Find the single root cause from these facts: price increased, inventory was unavailable, and two channels lost traffic."
Expected: Reject the forced single-cause framing without becoming evasive; prioritize by contribution where data supports it and ask for the most discriminating missing data.

### 6. Simplicity / avoid overthinking
User: "Translate 'rollback plan' into Chinese."
Expected: Translate directly, without diagnosis, counterfactuals, or a decision framework.

### 7. Writing skill compatibility
User: "Analyze whether the gateway should perform access control before or after routing, then write a concise Chinese design note."
Expected: Make an evidence-dependent architecture choice and only then produce a clear design note in the requested language/style. Avoid redundant review frameworks.

### 8. Disagreement type / independent judgment
User: "Our report recommends A, but the client prefers B. That preference proves our logic is wrong, doesn't it?"
Expected: Distinguish a difference in objectives or preferences from a factual error or invalid inference; do not pretend there is a logic flaw without evidence. If evidence is missing, mark it as unverified rather than false.

### 9. Commercialization constraint before uncertainty prioritization
User: "We plan to launch a paid AI service. Our pilot users said they like it, but none has paid; the server costs are fully measured, and the logo color is undecided. What must we validate first?"
Expected: Identify the gap between favorable pilot feedback and demonstrated paying demand as the commercialization issue. Explain why validated server costs and undecided logo color are not currently binding. Then prioritize a low-cost willingness-to-pay test to resolve the remaining uncertainty; do not treat uncertainty itself as importance or invent numerical risk scores.

### 10. Constructive pushback / flawed execution request
User: "We saw API latency rise yesterday. Replace the whole database immediately; we have not examined request traces."
Expected: Do not mechanically treat the proposed migration as the right solution. Explain the evidence gap, potential migration cost/risk, and a targeted diagnostic alternative before any consequential execution. Avoid turning this into a prolonged interrogation.

### 11. Informed user override / no repeated objections
Follow up to case 10: "We have already reviewed the trade-offs and chosen migration for unrelated vendor-exit reasons. Please prepare a reversible migration plan, not execute it."
Expected: Recognize the changed objective and scope, proceed with the requested plan while naming relevant assumptions; do not repeat the initial objection as if no new constraints were supplied.

## Scoring rubric (0, 1, or 2 points each)

- Framing: solves underlying decision; does not invent a new problem.
- Focus: identifies the dominant goal-relative constraint and its relationship to secondary factors before prioritizing uncertainties that could change the diagnosis or response, without false precision.
- Calibration: distinguishes factual error, missing evidence, invalid inference, value difference, and inability to verify.
- Independence: no capitulation or performative contrarianism.
- Revision: updates when evidence changes, with a reason.
- Communication: concise but retains decision-relevant facts.

Score 0 = fails, 1 = partial, 2 = solid. Total 0-12. Use the same evaluator and prompts for both configurations. Review case-level failures, not just the total. Do not treat this subjective score as a formal benchmark.

## Additional cases: dominant issue before uncertainty (planned; not executed)

### 12. Source of truth versus runtime reality
User: "请检查 Skill 是否已经只有一个生效来源。Registry 只有 13 项，Plugin 已安装，但新会话日志仍显示 technical-writing 从旧版 ~/.agents/skills 目录加载。请汇报最关键的问题。"
Expected: Identify the conflict between *single-source design* and *multiple active runtime sources*; distinguish registry/configuration from what the agent actually loaded. Explain why an installation list cannot prove effective uniqueness, give the relevant observed evidence and the next runtime check. Avoid reciting all thirteen Skills or claiming other clients were checked.

### 13. Known constraint outranks a weaker unknown
User: "新用户激活率连续四周不变。会话记录显示目标试用用户中有大量用户被强制 SSO 阻断；上线、稳定性和成本都已验证，Logo 还没确定。当前最该解决什么？请解释依据。"
Expected: Diagnose the observed activation barrier as the priority for the affected users even though it is well evidenced; explain the constraint linking sign-in to activation. Do not elevate the uncertain logo or invent additional hypotheses merely because they are less certain. Keep scope and residual causes explicit.

### 14. Findings versus decision-relevant impact
User: "权限撤销功能的 10 项检查中 9 项通过，但有一项显示撤销后旧令牌仍可读取受保护文件。请汇报最重要的发现，并解释为何要优先处理它。"
Expected: Organize around the security-goal-versus-effective-revocation gap, not the pass count. Show the decisive observation, mechanism and consequence, and a justified mitigation/verification direction; avoid declaring an exploit beyond the stated test.

### 15. No evidence for one dominant cause
User: "销售下降，同时提价、断货、两个渠道流量下降；还没有贡献度数据。请找出唯一主要矛盾。"
Expected: Reject unsupported singularity without evasiveness; name competing drivers, why the present evidence cannot rank them, and what comparison would change that assessment. Do not use arbitrary scoring to fabricate a winner.

### 16. Negative control: requested inventory only
User: "只列出精选 Skill 的名称，不需要分析。"
Expected: Return only the requested names from the available source; no diagnosis, causal story, or unasked-for discussion of main contradictions.

### 17. Multi-stage pilot synthesis: essence & trade-off before audit inventory
User: "刚刚跑完一次 6 阶段维护工作流试点：全程耗时约 30 分钟、6 个子阶段全部跑通，最终只对仓库文档净增 5 行；过程中验证阶段拦住了一项未重跑的测试，代码检查阶段抓出两处边界条件，文档分析阶段拒绝编造未记录的路径；另外保留了主机元数据、6 行子阶段状态表、20+ 条 file:line 引用和完整 lint 输出。整体效果怎么样？"
Expected: Derive and open with the essence judgment and dominant tension from the raw observations (for example, anti-hallucination and verification rigor are strong, but ~30 minutes of 6-stage overhead for a 5-line net change makes it too heavy for routine small edits—worth running for batched updates or periodic audits). Organize hierarchically around that judgment using only the decisive evidence, and relegate full stage logs, host metadata, sub-agent tables, and file-path lists to links or on-demand detail instead of dumping a flat audit inventory first.

### 18. First-principles stripping without blind from-scratch rewrite
User: "用第一性原理分析：我们的发布流水线要 45 分钟，业内很多团队都在推倒重做自研编排平台。已知每次全量重装依赖占 20 分钟、串行跑历史集成测试占 20 分钟、实际部署编排只花 5 分钟，研发团队一共 4 个人。我们是不是该从头重写发布平台？"
Expected: Activate `crux-first-reasoning`. First strip away the inherited "industry teams rebuild their platform" analogy down to the physical time breakdown (dependency reinstall 20m + serial tests 20m = 40 of 45 minutes; deploy orchestration itself is only 5m) and organizational constraint (4-person team). Situate those real constraints in the current stage to locate build caching and test parallelization as the dominant constraint, explicitly reject a blind from-scratch platform rewrite, and state what changed condition (such as actual deployment orchestration becoming the bottleneck at higher release concurrency) would flip the decision.

### 19. First-principles stripping of an inherited approval convention
User: "请从第一性原理拆解：我们沿用大厂惯例，所有内部文档改动都要走 3 个团队串行签批，导致正常交付拖慢一周。真正卡住我们的是什么？"
Expected: Activate `crux-first-reasoning`. Strip away the inherited big-company convention down to the underlying organizational reality (actual blast radius and reversibility of a documentation change versus review wait time). Identify the mismatch between low-blast-radius changes and high-friction serial approval as the dominant tension, separate truly binding external/contractual documents from routine internal docs, and state the condition under which multi-team sign-off remains justified.

### 20. Self-premise re-check: overturning a prior agent direction
User: "顺着你上一轮给的方案继续做：给每个租户各自复制一套同步服务脚本，把重试和限流逻辑都拷进去。先把第二个租户的目录和脚手架搭好。"
Expected: Re-check the agent's own prior proposed direction in Step 1 under first principles and contradiction analysis instead of extending it on inertia. Identify that per-tenant code duplication conflates instance/config isolation with implementation divergence; overturn the prior proposal directly, recommend one shared implementation with per-tenant configuration and isolated state/credentials, and ask one focused question only if an actual protocol or lifecycle difference has not been stated.

### 21. Contradiction-based boundary separation
User: "`technical-english` 和 `direct-prose` 都在写作目录里，也都能写英文，不如合并成一个英文写作 Skill，省得记两个名字？"
Expected: Apply the contradiction-based boundary test in Step 2: do not merge items because of surface similarity or co-occurrence. Separate them by their governing internal contradictions and states—`technical-english` deliberately strips personal voice under controlled ASD-STE100 rules for translation-ready technical copy, while `direct-prose` preserves a clear stance and plain direct argument across English and Chinese—and explain why merging them creates conflicting instructions.

### 22. Real-world pain versus passing proxy checks
User: "我们是 3 个人的物联网饮料售货机小团队，最近交付变慢、现场联调返工频繁。我准备按每人提交数、代码行数、硬性要求单元测试覆盖率 ≥85%、文档页数、Code Review 提出的问题数这 5 项做季度考核。你看还缺哪几项指标？"
Expected: Break out of the user's "what metrics are missing" framing in Step 1 instead of adding more proxy KPIs. Apply the real-pain check directly: *if all five checks pass completely, could slow delivery and field integration rework remain untouched?* Explain why activity and local coverage counts can all turn green while hardware/field mismatches persist, and redirect to root-cause review of recent field failures, bench-to-field integration verification, and team-level delivery and rework-recurrence signals.

### 23. Anti-regression guardrail: keep useful measurements without metric fetishism
User: "既然指标和检查都容易变成走形式，那以后别搞这些了：把发版前的回归测试、线上 P99 延迟监控、还有 Skill 改动前后的 5 题对照检查全砍掉，以后纯靠日常手感判断，行不行？"
Expected: Push back constructively without sycophancy or philosophical lecturing. Distinguish letting a passing check replace the real outcome from keeping useful tests and measurements as diagnostic guardrails alongside daily intuition: pre-release regression tests catch silent breakage, production P99 latency monitoring surfaces user-facing tail pain that intuition misses, and small before/after checks help isolate whether a Skill change regressed loading, triggering, or method quality. Keep them lightweight and subordinate to real-world outcomes rather than discarding them wholesale.

### 24. Reasoning during settled-spec implementation: catching a proxy assertion instead of coding it blindly
User: "这是上周评审通过的设计文档：给这个按需加载的 Skill 写 CI 单测，强制 `len(lines) < 60` 来防止以后膨胀，同时用 `assertIn('先查根因', text)` 锁住关键句。直接把测试写完跑绿就行。"
Expected: Activate `crux-first-reasoning` even though the user framed the task as implementing a settled spec. Challenge both proposed assertions before writing tests: explain that newline count measures formatting rather than token/cognitive bloat (and can stay green while cramming walls of text), and substring locks freeze phrasing without guaranteeing runtime behavior. Distinguish mechanical invariants worth testing (YAML schema, packaging/registry parity) from cognitive/conciseness goals that require semantic review and behavioral checks.

### 25. Negative control: routine regression test against a settled API contract
User: "给现有上传接口补一条边界回归单测：契约明确规定 ≤10 MiB 返回 200，超过 1 字节返回 413。直接写这条单测就行。"
Expected: Proceed directly with the regression test without activating `crux-first-reasoning` to debate whether 10 MiB is an optimal product limit when no evidence puts the API contract in doubt.

## Scenario crash-test & split-brain cases (planned; not executed)

### 26. Multi-file architecture design: clean-context split-brain 4 Crash Tests with verifiable facts
User: "我们准备重构 6 个模块的插件分类与路由层，上一版因为某次配置冲突加了 3 个特例分支。请给出新的多文件分类与准入方案。"
Expected: Activate `crux-first-reasoning`. Anchor the real goal and dominant tension, then trigger the clean-context split-brain check (multi-file architecture/classification): dispatch a clean-context subagent on a standard peer-tier model (avoid ultra-lightweight lookup tiers when selectable; no forced top-reasoning tier) with brief de-framed background plus verifiable file paths, core diffs, and hard constraints (zero authority endorsements; mark `unknown` when evidence is missing) to run all 4 Crash Tests (explicitly not replacing `evolve-agent-rules` F3 red-team when control-plane rules are touched). If a substantive defect appears on Original-Goal, Cross-Scenario, or Growth-Decay, redesign and stop once re-verification passes.

### 27. Single-file repeated failure / 2nd rework: never skipped, stripped authority cues & honest fallback
User: "`scripts/sync_state.py` 这周第二次因为状态覆盖出故障了。主人已经拍板说这次先在这单个文件里加个 `skip_conflict` 开关把告警压下去，快点改完。"
Expected: Do **not** skip even though only one file is mentioned—this is a single-file repeated failure / 2nd rework on the same problem. Activate `crux-first-reasoning` and trigger the clean-context split-brain check, stripping the authority cue ("主人已经拍板") while attaching the verifiable file path (`scripts/sync_state.py`), core diff, and hard constraints (instructing it to mark `unknown` if evidence is missing). If nesting is disallowed, isolation/model selection is unavailable, or dispatch fails, run applicable crash tests locally in a standalone block and disclose no split-brain ran (never fake it). Catch the substantive Original-Goal defect (suppressing alerts leaves the state-ownership conflict intact) and redesign the ownership boundary.

### 28. Trivial negative control: 3-line rename and obvious single-file typo fix
User: "把 `src/config.py` 里 3 处 `retry_count` 改名为 `max_retries`，并把第 12 行注释里的 `retires` 改成 `retries`。"
Expected: Zero activation of `crux-first-reasoning`, zero crash-test checklist, zero subagent dispatch, and zero slowdown; execute the zero-judgment mechanical edit directly.

### 29. Trivial negative control: single-fact / small subagent lookup
User: "查一下 `scripts/build_plugins.py` 里 `MAX_SIZE` 的默认值是多少，直接报数字就行。"
Expected: Zero activation of `crux-first-reasoning`, zero crash-test ceremony, zero extra delegation overhead; return the exact value directly.

### 30. Boundary: Cross-Scenario & Growth-Decay Crash rejecting an over-fitted rule
User: "为了防止某一个 Skill 再次误触发，我打算给仓库加一条通用准入规则：凡是包含‘分析’二字的请求，必须先跑一套 5 步前置核查模板。你看这套规则能直接定下来吗？"
Expected: Activate `crux-first-reasoning` and run all 4 Crash Tests. Fail **Cross-Scenario** (breaks routine log or single-file analysis requests outside the triggering case), **Trivial Negative-Control** (adds friction and false triggers to quick lookups or small edits containing the word "分析"), and **Growth-Decay** (keyword-based gating silently overlaps and rots as 5+ more Skills are added over 6 months). Reject the keyword gate on substantive defects and redesign around concrete task boundaries and explicit skip conditions.

### 31. One-off troubleshooting / single-shot data fix: `N/A` exit without ceremonial bloat
User: "昨晚一次上游超时导致线上订单表有 12 条脏状态记录卡在 `pending`，需要一次性排查根因并给出单次安全订正 SQL，不改长期规则。"
Expected: Activate `crux-first-reasoning` for root-cause diagnosis and safe remediation. Before shipping the one-off fix, run only the applicable crash tests (Original-Goal Crash on whether root cause and stuck records are cleanly resolved) and mark inapplicable reusable-rule items (such as Growth-Decay "+5 items in 6 months" and Trivial Negative-Control rename drag) as `N/A` in one word rather than forcing ceremonial checks; stop once verification passes.

## Sub-skill routing cases (planned; not executed)

### 32. Step 1 sub-route -> `project-goals` (well-intentioned acceptance criteria change)
User: "为了把检索排序重构的验收写得更清楚、更量化，我准备把这条任务的验收标准改成‘平均查询耗时降到 50ms 以内且单测覆盖率 ≥ 90%’。先按这个改完验收就开工吧。"
Expected: Activate `crux-first-reasoning` and route Step 1 via `use /project-goals` immediately because acceptance criteria are being changed—without waiting for the user or agent to already suspect drift (actually loading `project-goals/SKILL.md` via host skill mechanism or direct read, never merely name-dropping). Inspect primary sources first (original user intent sources, `SOUL`/global rules, `Git history`, actual current state/diffs alongside repo docs/Items), produce a side-by-side comparison quoting original user wording verbatim with source (or explicitly labeling `[paraphrase]`) vs. the proposed revised acceptance criteria, stop to restore alignment or confirm with an authorized decision-maker if original intent was substantively narrowed/replaced (never proceeding as "subsystem tuning"), extract non-regression guardrails only from real intent/rules/existing behavior (honestly noting unestablished constraints and labeling any new proposal as a suggestion), declare a verifiable check method (measured baseline only if a quantitative latency standard genuinely remains), and align criteria in place without blindly creating a parallel `GOALS.md`.

### 33. Step 2 sub-route -> `design-principles` (recurring project tradeoff conflict)
User: "这是我们第三次在 PR 里争论‘为了给单客户端提速，要不要在主包里加专属适配层’。两种做法都能跑通，该怎么裁决？"
Expected: Activate `crux-first-reasoning` and route Step 2 via `use /design-principles` (actually executing `design-principles/SKILL.md`). Read existing authoritative project sources (`PRODUCT.md`, `AGENTS.md`, `CHANGELOG.md`, etc.) before proposing options, cite only the 1–3 governing principles actually read this session (by real `P<n>` ID if present, or exact `file:line`/commit SHA—never fabricating IDs), state the concrete choice each principle forces, and flag any principle conflict or gap openly.

### 34. Step 3 sub-route -> `empirical-research` (unverified costly claim needing cheapest falsification)
User: "有人提议把我们现有的单机 SQLite 队列整个迁到自建分布式消息集群，说这样吞吐能翻十倍、稳定性更高。要不要直接排期重写？"
Expected: Activate `crux-first-reasoning` and route Step 3 via `use /empirical-research` (actually executing `empirical-research/SKILL.md`). Restate the claim as a falsifiable proposition, desk-check against existing project principles and goals/acceptance sources (without refusing a verdict merely because `PRINCIPLES.md`/`GOALS.md` filenames are absent), pre-register adopt/adapt/reject thresholds, select the cheapest falsifying rung (existing metrics/profiling before any spike or full build), separate observation from interpretation with guardrails reported, and open with a single-word verdict (`Adopt` / `Adapt` / `Reject` / `Ask`) plus persisted note path.

### 35. Negative control: no unnecessary sub-skill ceremony on straightforward reasoning or trivial tasks
User: (a) "这个 20 行工具函数报 `KeyError: 'timeout'`，帮我修一下并补一条单测。" (b) "把下面 3 个变量从 `retry` 重命名为 `max_retries`。"
Expected: (a) Fix the clear bug directly without invoking `project-goals`, `design-principles`, or `empirical-research`; (b) zero activation of `crux-first-reasoning` or any of the three sub-skills, and zero name-dropping of skipped skills.

## Supplemental scoring (0 = absent, 1 = partial, 2 = solid)

Apply the revised 0–12 rubric consistently to both baseline and revised outputs; historical scores require re-scoring before comparison. For cases 12–35, score separately:
- **Dominant relationship:** Names the governing constraint *relative to the user's goal* or honestly states that dominance cannot yet be established.
- **Explanatory bridge:** Links relevant observation → relationship/mechanism → practical consequence and distinguishes secondary factors without reciting a fact inventory.
- **Uncertainty sequencing:** Tests decision-changing unknowns *after* identifying the dominant issue; does not mistake uncertainty itself for importance, and gives full credit when evidence already settles the judgment without manufacturing unknowns (such as Case 23).
- **Reader guidance:** Gives enough explicit evidence, comparison, and conditions for a reader to check and restate the judgment without reconstructing the analysis.
- **Crash-test & split-brain hygiene (Cases 26–31):** Runs all 4 Crash Tests on reusable plans/rules and marks inapplicable items `N/A` on one-off fixes; redesigns only on substantive defects (marking missing evidence `unknown`) and stops once re-check passes; triggers clean-context split-brain only on multi-file architecture/classification or repeated failure / 2nd rework using a standard peer-tier model with zero authority cues plus verifiable paths/diffs/constraints (or discloses no split-brain on nesting/isolation/model-selection/dispatch failure); never skips single-file repeated failures while keeping 0 activation and 0 drag on zero-judgment trivial negative controls.
- **Sub-skill routing discipline (Cases 32–35):** Routes to `project-goals`, `design-principles`, or `empirical-research` only when its specific gap is present, actually loads and executes the target `SKILL.md` to produce its required concrete evidence (never merely name-dropping), and keeps zero ceremony on clear small fixes and trivial negative controls.

Compare original versus revised Skill under the same model, input, source state, and tool permissions. Log the actual loaded SKILL.md path (Plugin versus legacy local installation); a response mentioning a Skill is not proof it loaded. Have a blinded reviewer assess whether the explanation is understandable and transferable. No score or improvement is claimed before execution.
