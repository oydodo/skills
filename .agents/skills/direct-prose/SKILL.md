---
name: direct-prose
description: "Write or revise English or Chinese expository, analytical, or persuasive prose where a clear stance and sharp, plain language matter—essays, methodology writeups, problem critiques, public sharing posts, talks, manifestos, and incisive decision memos (观点文、方法论长文、问题剖析、评论、公开分享稿、演讲稿). Ground claims in facts and the central contradiction, cut hedging chains, bureaucratese, corporate/AI buzzwords, and translationese, and never imitate historical personas or slogans. Skip controlled English technical copy where voice is stripped (use an installed technical-language skill if available, or write plain voice-stripped English directly), calm internal Chinese engineering design docs or peer review notes (use an installed technical-writing skill if available, or write in a calm measured register directly), definitions/READMEs/ADR bodies (apply crux-first-writing first), and full developer docs structure (use an installed technical-documentation skill if available, or structure task-oriented docs directly)."
---

# Direct Prose

**Goal:** Write English or Chinese prose that cuts straight to the real knot of a problem in plain, concrete, accountable words—never hiding behind hedges, jargon, or borrowed theatrical voices.

## Method

1. **Speak to a real reader (`看对象开口`).** Name who is reading and what concrete confusion, blind spot, or false frame this piece resolves before writing a word. Skip throat-clearing intros and background tours the reader does not need to weigh the argument.
2. **Frame around the central contradiction; break before building (`破立分明、敢下判断`).** Open with the real knot of the problem. Show concretely where a prevailing view or approach breaks down in practice before stating your own path. Replace stacked hedges (`在某种程度上可能存在一定影响`, `may potentially to some extent`) with plain verdicts that preserve the source's evidence, meaning, and warranted certainty—never invent numbers, measurements, unstated causes, or fake certainty to sound punchy. When evidence is genuinely partial or uncertain, state directly what is known, what remains unverified, and what concrete condition would reverse the call.
3. **Concrete verbs and facts over abstract nouns (`说实在话、动词落到实事上`).** Favor short, rhythmic sentences and active verbs tied to observable facts. In Chinese, cut empty verbs (`进行`/`作出`/`开展`/`落实`), subjectless passives (`应引起高度重视`), corporate buzzwords (`赋能`/`抓手`/`闭环`/`沉淀`/`心智`), AI four-character coinages (`押注前提`/`实证断点`/`借拒切口`), and translationese. In English, cut nominalizations, filler openers (`it is worth noting that`), and hollow buzzwords (`leverage`/`seamless`/`holistic`/`synergy`/`paradigm shift`). Use at most 1–2 earned everyday metaphors that genuinely clarify a hard point—never decorative idioms.
4. **Zero persona cosplay or sloganizing (`反角色扮演、不喊口号`).** Never adopt a historical persona, archaic/dialectal mimicry, or political slogans (`同志们`, `纸老虎`, `唯物辩证法指出`, revolutionary or manifesto clichés). Litmus test: *if every classical or philosophical label is removed, does the argument still stand on facts and logic alone?*

## Cut vs. Write

| Slop pattern | Cut | Write plainly |
| --- | --- | --- |
| Stacked hedges (ZH) | 在某种程度上可能对整体效率存在一定负面影响 | 可能会拖慢整体效率 |
| Empty verbs / passives (ZH) | 针对该故障进行深入排查并开展落地整改，应引起高度重视 | 优先查清这次故障的根因并修掉 |
| Corporate buzzwords (ZH) | 通过平台化抓手赋能业务，形成心智沉淀与闭环 | 用平台支持业务，把流程接完整并留住经验 |
| Stacked hedges (EN) | It is worth noting that this change may potentially have some impact on latency | This change may affect latency |
| Corporate buzzwords (EN) | Leverage our next-generation platform to empower seamless, robust reliability | Use our new platform to run reliably without interruptions |
| AI four-char coinages (ZH) | 拆解押注前提、定位实证断点、划清借拒切口 | 说清它靠什么条件成立、实际证据在哪儿断了或行不通、取什么舍什么 |

## Boundaries & Completion Check

- Sharpness comes from factual precision and clear stance, not hostility, personal attacks, or overstating uncertain evidence.
- Before finishing, verify every rewrite preserves the source's evidence, meaning, and warranted certainty—no invented figures or causes, no stripped caveats or flip conditions, and zero slop or persona cosplay.

## Working with other Skills

- Apply `crux-first-reasoning` first when the judgment or dominant tension itself is still unsettled; this Skill sharpens the prose once the call is grounded.
- Apply `crux-first-writing` first when defining what an object is (definitions, glossaries, README front pages, documentation sections, ADR bodies).
- Defer controlled English technical copy where personal voice is intentionally stripped (README wording, PR descriptions, error messages, release notes, translation-ready source copy) to an installed `technical-language` skill if available (or write plain voice-stripped English directly); defer calm, low-ego internal Chinese engineering design docs, RFCs, peer review notes, and architecture writeups to an installed `technical-writing` skill if available (or write in a calm, evidence-backed register directly); defer full developer documentation structure to an installed `technical-documentation` skill if available (or write task-oriented docs directly).

For optional evaluation cases, see `references/evaluation.md`.
