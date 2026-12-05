"""Static contracts for Soul three-pillar synthesis, semantic boundaries, and emergence guardrails.

Actual Agent routing and runtime loading are tested manually via core-routing.md.
"""

import unittest
from pathlib import Path

import yaml

from scripts.build_plugins import normalized_skill


ROOT = Path(__file__).resolve().parents[1]


class SemanticBoundaryContractTest(unittest.TestCase):
    def test_soul_has_one_canonical_source_and_is_distributed(self):
        source = (ROOT / "core/soul.md").read_bytes()
        body = source.decode("utf-8")
        for required in (
            "《矛盾论》",
            "《实践论》",
            "《道德经》",
            "霍兰德《涌现》",
            "识涌现",
            "语义与机制边界",
            "实例隔离不等于实现分叉",
            "合法反事实",
            "可观察失败路径",
            "可信的威胁路径",
            "不要求填表",
            "最小而完整（麻雀虽小，五脏俱全）",
            "面向人的表达与综合汇报",
            "本质判断与主导张力",
            "按主次层级展开",
            "决定性证据",
            "绝不平铺过程日志、子任务全表或原始路径清单来替代判断",
        ):
            self.assertIn(required, body)
        for relative in (
            ".agents/SOUL.md",
            "plugins/oydodo-skills/core/soul.md",
        ):
            self.assertEqual(source, (ROOT / relative).read_bytes())
        self.assertFalse((ROOT / "skills/philosophical-foundation").exists())
        self.assertFalse((ROOT / ".agents/skills/philosophical-foundation").exists())
        self.assertFalse((ROOT / "plugins/oydodo-skills/skills/philosophical-foundation").exists())
        self.assertNotIn("语义与机制边界", (ROOT / "core/hooks.json").read_text(encoding="utf-8"))

    def test_deep_soul_references_exist_for_all_three_pillars(self):
        expected_docs = {
            "docs/soul/README.md": ("毛泽东辩证唯物主义", "老子《道德经》", "涌现", "最小而完整", "反平铺罗列"),
            "docs/soul/dialectical-materialism.md": (
                "《矛盾论》",
                "《实践论》",
                "实践—认识—再实践—再认识",
                "证据支撑本质，而非平铺罗列",
            ),
            "docs/soul/dao-de-jing.md": (
                "知反",
                "不执",
                "尚简",
                "因势",
                "守虚",
                "知止",
                "最小而完整（麻雀虽小，五脏俱全）",
                "平铺罗列",
            ),
            "docs/soul/emergence-and-boundaries.md": (
                "《涌现：从混沌到有序》",
                "隐式耦合",
                "越权、冲突与责任真空",
                "高摩擦与反复失效",
                "拒绝归因的神秘化",
                "实例隔离不等于实现分叉",
            ),
        }
        for rel, markers in expected_docs.items():
            path = ROOT / rel
            self.assertTrue(path.is_file(), f"Missing Soul reference doc: {rel}")
            text = path.read_text(encoding="utf-8")
            for marker in markers:
                self.assertIn(marker, text, f"{rel} missing expected marker: {marker}")

    def test_ponytail_routes_instance_specific_coding_without_upstream_fork(self):
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        ponytail = next(s for s in registry["skills"] if s["name"] == "ponytail")
        self.assertEqual(ponytail["source"], "ponytail")
        description = ponytail["description_override"]
        self.assertIn("project- or tenant-specific", description)
        self.assertIn("existing reusable interfaces and startup paths", description)
        self.assertIn("authorization, lifecycle and isolation boundaries", description)
        original = (ROOT / "upstream/ponytail/skills/ponytail/SKILL.md").read_text(encoding="utf-8")
        generated = (ROOT / "plugins/oydodo-skills/skills/ponytail/SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(original.split("---", 2)[2], generated.split("---", 2)[2])

    def test_crux_skills_align_with_soul_essence_hierarchy_expression(self):
        reasoning_markers = (
            "Lead with essence and hierarchy, not flat inventory",
            "decisive evidence",
            "connect the key observations to the causal or constraining relationship",
            "Relegate exhaustive checklists",
            "concise, checkable argument",
            "core/soul.md",
            "crux-first-writing",
        )
        writing_markers = (
            "unfold it hierarchically",
            "flat list",
            "governing essence, boundary, or cost",
            "raw implementation tallies",
            "Boundary with `core/soul.md` and `crux-first-reasoning`",
            "anti-flat-listing",
        )
        for skill, markers in (
            ("crux-first-reasoning", reasoning_markers),
            ("crux-first-writing", writing_markers),
        ):
            for base in (
                ROOT / "skills" / skill / "SKILL.md",
                ROOT / ".agents" / "skills" / skill / "SKILL.md",
                ROOT / "plugins" / "oydodo-skills" / "skills" / skill / "SKILL.md",
            ):
                text = base.read_text(encoding="utf-8")
                for marker in markers:
                    self.assertIn(marker, text, f"{base} missing expected marker: {marker}")

    def test_wayfinder_retired_and_research_maintained_contract(self):
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        entries = registry["skills"]
        by_name = {s["name"]: s for s in entries}
        self.assertEqual(len(entries), 21)
        self.assertNotIn("wayfinder", by_name)
        self.assertFalse((ROOT / ".agents/skills/wayfinder").exists())
        self.assertFalse((ROOT / "plugins/oydodo-skills/skills/wayfinder").exists())

        research_entry = by_name["research"]
        self.assertEqual(research_entry["source"], "maintained")
        self.assertEqual(research_entry["skill_path"], "skills/research")

        source = (ROOT / "skills/research/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/research/SKILL.md",
            "plugins/oydodo-skills/skills/research/SKILL.md",
        ):
            self.assertEqual(source, (ROOT / rel).read_bytes())

        text = source.decode("utf-8")
        for marker in (
            "primary sources",
            "negative evidence",
            "downsides",
            "rejection rationale",
            "redlines",
            "blind spots",
            "central contradiction",
            "under what conditions each approach holds",
            "where it breaks down in practice",
            "what to take, what to leave",
            "what cost the chosen path carries",
            "what changed condition would reverse the call",
            "bottom source index",
            "issue-tracker",
        ):
            self.assertIn(marker, text.lower(), f"skills/research/SKILL.md missing marker: {marker}")
        for jargon in ("betting premises", "empirical breakpoints", "adopt/reject cuts", "transformation gates"):
            self.assertNotIn(jargon, text.lower(), f"skills/research/SKILL.md must avoid stilted jargon: {jargon}")

    def test_scout_and_maintained_interview_me_contract(self):
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        entries = registry["skills"]
        by_name = {s["name"]: s for s in entries}
        self.assertEqual(registry["version"], 25)
        self.assertNotIn("addyosmani", registry["upstreams"])
        self.assertFalse((ROOT / "upstream/addyosmani-agent-skills").exists())

        scout_entry = by_name["scout"]
        self.assertEqual(scout_entry["source"], "maintained")
        self.assertEqual(scout_entry["skill_path"], "skills/scout")
        self.assertEqual(scout_entry["capability_layer"], "investigation")
        scout_source = (ROOT / "skills/scout/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/scout/SKILL.md",
            "plugins/oydodo-skills/skills/scout/SKILL.md",
        ):
            self.assertEqual(scout_source, (ROOT / rel).read_bytes())
        self.assertTrue((ROOT / "skills/scout/agents/openai.yaml").is_file())
        self.assertTrue((ROOT / "skills/scout/references/evaluation.md").is_file())
        scout_text = scout_source.decode("utf-8")
        self.assertLessEqual(len(scout_text.splitlines()), 45)
        for marker in (
            "Destination",
            "Out of scope",
            "Frontier",
            "[fog]",
            "≤3 turns within one session",
            ">3 turns, cross-session, or preserving material rejected paths",
            "docs/notes/YYYY-MM-DD-<slug>.md",
            "[探索中]",
            "[现行]",
            "[暂缓]",
            "[否决]",
            "结论与关联",
            "触发场景",
            "复议条件",
            "探路脉络",
            "record the prototype path and takeaway",
            "standalone requests for `interview-me`, `research`, `prototype`, or `grilling`",
            "issue-tracker",
            "interview-me",
            "research",
            "prototype",
            "grilling",
        ):
            self.assertIn(marker, scout_text, f"skills/scout/SKILL.md missing marker: {marker}")
        for forbidden in ("Vault", "_coordinator.md"):
            self.assertNotIn(forbidden, scout_text, f"skills/scout/SKILL.md must stay repo-portable: {forbidden}")

        interview_entry = by_name["interview-me"]
        self.assertEqual(interview_entry["source"], "maintained")
        self.assertEqual(interview_entry["skill_path"], "skills/interview-me")
        self.assertEqual(interview_entry["capability_layer"], "cognition")
        self.assertNotIn("description_override", interview_entry)
        interview_source = (ROOT / "skills/interview-me/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/interview-me/SKILL.md",
            "plugins/oydodo-skills/skills/interview-me/SKILL.md",
        ):
            self.assertEqual(interview_source, (ROOT / rel).read_bytes())
        self.assertTrue((ROOT / "skills/interview-me/agents/openai.yaml").is_file())
        self.assertTrue((ROOT / "skills/interview-me/references/evaluation.md").is_file())
        self.assertFalse((ROOT / ".agents/licenses/interview-me-LICENSE").exists())
        self.assertFalse((ROOT / "plugins/oydodo-skills/licenses/interview-me-LICENSE").exists())
        license_source = (ROOT / "skills/interview-me/LICENSE").read_bytes()
        for rel in (
            ".agents/skills/interview-me/LICENSE",
            "plugins/oydodo-skills/skills/interview-me/LICENSE",
        ):
            self.assertEqual(license_source, (ROOT / rel).read_bytes())
        license_text = license_source.decode("utf-8")
        for notice in (
            "MIT License",
            "Copyright (c) 2025 Addy Osmani",
            "Permission is hereby granted, free of charge",
        ):
            self.assertIn(notice, license_text)
        interview_text = interview_source.decode("utf-8")
        for marker in (
            "HYPOTHESIS:",
            "CONFIDENCE:",
            "GUESS:",
            "Out of scope:",
            "Terminal Turn & Stop Rule",
            "95% Confidence Stop",
            "docs/notes/YYYY-MM-DD-<slug>.md",
            "scout",
            "research",
            "prototype",
            "grilling",
            "addyosmani/agent-skills@aeac41d",
            "(MIT; see `LICENSE`)",
        ):
            self.assertIn(marker, interview_text, f"skills/interview-me/SKILL.md missing marker: {marker}")
        for stale in (
            "idea-refine",
            "spec-driven-development",
            "planning-and-task-breakdown",
            "doubt-driven-development",
            "source-driven-development",
            "docs/intent/",
        ):
            self.assertNotIn(stale, interview_text, f"skills/interview-me/SKILL.md still contains stale pointer: {stale}")

    def test_context_audit_maintained_explicit_only_contract(self):
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        entries = registry["skills"]
        by_name = {s["name"]: s for s in entries}
        self.assertEqual(registry["version"], 25)
        self.assertEqual(len(entries), 21)

        entry = by_name["context-audit"]
        self.assertEqual(entry["source"], "maintained")
        self.assertEqual(entry["category"], "agent-engineering")
        self.assertEqual(entry["skill_path"], "skills/context-audit")
        self.assertEqual(entry["capability_layer"], "agent-quality")
        self.assertNotIn("description_override", entry)

        curation = yaml.safe_load((ROOT / "registry/curation.yaml").read_text(encoding="utf-8"))
        self.assertEqual(curation["version"], 19)
        self.assertEqual(curation["selected_count"], 21)
        self.assertIn("context-audit", curation["selected"]["agent_quality"])

        profile = yaml.safe_load((ROOT / "profiles/core.yaml").read_text(encoding="utf-8"))
        self.assertEqual(profile["version"], 18)
        self.assertIn("context-audit", [item["name"] for item in profile["quality_skills"]])
        self.assertIs(profile["routing"]["context_audit_explicit_only_and_read_only_when_scheduled"], True)

        for rel in ("SKILL.md", "agents/openai.yaml", "references/evaluation.md"):
            source = (ROOT / "skills/context-audit" / rel).read_bytes()
            for target_root in (".agents/skills/context-audit", "plugins/oydodo-skills/skills/context-audit"):
                self.assertEqual(
                    source,
                    (ROOT / target_root / rel).read_bytes(),
                    f"Mirror drift in {target_root}/{rel}",
                )

        skill_text = (ROOT / "skills/context-audit/SKILL.md").read_text(encoding="utf-8")
        front, body = skill_text.split("---", 2)[1], skill_text.split("---", 2)[2]
        header = yaml.safe_load(front)
        self.assertEqual(header["name"], "context-audit")
        self.assertIs(header["disable-model-invocation"], True)
        meta = yaml.safe_load((ROOT / "skills/context-audit/agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIs(meta["policy"]["allow_implicit_invocation"], False)

        body_lines = body.splitlines()
        self.assertLessEqual(len(skill_text.splitlines()), 70)
        self.assertGreaterEqual(len(body_lines), 35)

        for marker in (
            "Write boundary (both modes)",
            "read-only by default",
            "independent disposable clones",
            "never linked worktrees sharing the target repo's `.git` metadata",
            "explicit human authorization",
            "Mode 1",
            "audit",
            "git ls-files",
            "realpath",
            "Always-loaded",
            "On-demand / hybrid",
            "Deliverables & frozen archives",
            "bytes, UTF-8 chars, and lines",
            "deliverable skills/docs",
            "agent-governance/steering",
            "Runtime-parsed Markdown hard guard",
            "Never delete runtime-parsed Markdown sections",
            "Verify the enforcer",
            "silently masking drift",
            "3 mutually exclusive buckets",
            "prose duplicating other prose",
            "stale cross-document state drift",
            "obsolete historical docs still linked from active rules",
            "Normative rule mechanically enforceable but not yet enforced by an automated check",
            "write-time blocking checks",
            "low-frequency offline read-only audits",
            "Irreducible judgment call",
            "Mode 2",
            "ablate",
            "not covered by this task set",
            "whole instruction sets",
            "tested set granularity",
            "3 fresh isolated replicates",
            "host-injected system/rule context",
            "actually opened/read",
            "inconclusive",
            "independent judge model",
            "item-level evidence",
            "deterministic tests or lints",
            "No fabricated ablation",
            "writing-for-agents",
            "retro",
            "references/evaluation.md",
        ):
            self.assertIn(marker, skill_text, f"skills/context-audit/SKILL.md missing marker: {marker}")

        for forbidden in ("Vault", "_coordinator.md"):
            self.assertNotIn(forbidden, skill_text, f"skills/context-audit/SKILL.md must stay repo-portable: {forbidden}")

        eval_text = (ROOT / "skills/context-audit/references/evaluation.md").read_text(encoding="utf-8")
        for eval_marker in (
            "Mode 1",
            "Mode 2",
            "read-only",
            "git ls-files",
            "realpath",
            "UTF-8 chars",
            "runtime-parsed Markdown",
            "independent disposable clones",
            "normative rule",
            "inconclusive",
            "item-level evidence",
            "writing-for-agents",
            "retro",
            "out-of-scope",
            "unattended",
        ):
            self.assertIn(eval_marker, eval_text, f"skills/context-audit/references/evaluation.md missing marker: {eval_marker}")

        self.assertNotIn("context-audit", (ROOT / "core/soul.md").read_text(encoding="utf-8"))
        self.assertNotIn("context-audit", (ROOT / "core/hooks.json").read_text(encoding="utf-8"))

    def test_inline_visual_maintained_contract(self):
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        by_name = {s["name"]: s for s in registry["skills"]}
        entry = by_name["inline-visual"]
        self.assertEqual(entry["source"], "maintained")
        self.assertEqual(entry["category"], "visualization")
        self.assertEqual(entry["skill_path"], "skills/inline-visual")
        self.assertEqual(entry["capability_layer"], "presentation")
        self.assertNotIn("description_override", entry)

        curation = yaml.safe_load((ROOT / "registry/curation.yaml").read_text(encoding="utf-8"))
        self.assertIn("inline-visual", curation["selected"]["visualization"])

        profile = yaml.safe_load((ROOT / "profiles/core.yaml").read_text(encoding="utf-8"))
        self.assertIn("inline-visual", [item["name"] for item in profile["visualization_skills"]])
        self.assertIs(profile["routing"]["inline_visual_human_only_skip_agent_to_agent"], True)

        for rel in ("SKILL.md", "agents/openai.yaml", "references/evaluation.md"):
            source = (ROOT / "skills/inline-visual" / rel).read_bytes()
            for target_root in (".agents/skills/inline-visual", "plugins/oydodo-skills/skills/inline-visual"):
                self.assertEqual(
                    source,
                    (ROOT / target_root / rel).read_bytes(),
                    f"Mirror drift in {target_root}/{rel}",
                )

        skill_text = (ROOT / "skills/inline-visual/SKILL.md").read_text(encoding="utf-8")
        front = skill_text.split("---", 2)[1]
        header = yaml.safe_load(front)
        self.assertEqual(header["name"], "inline-visual")
        self.assertNotIn("disable-model-invocation", header)
        meta = yaml.safe_load((ROOT / "skills/inline-visual/agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIsNot(meta.get("policy", {}).get("allow_implicit_invocation"), False)

        for marker in (
            "4-Tier Visual Ladder",
            "Plain-text guardrail",
            "Agent-to-Agent",
            "L0",
            "Mermaid",
            "L1",
            "≤150 lines",
            "zero SVG",
            "L2",
            "visual-explainer",
            "flowchart TD",
            "fill:transparent",
            "#047857",
            "#1d4ed8",
            "#b45309",
            "#b91c1c",
            "never emit raw Mermaid code as a plain-text fallback",
            "Milestone rail + vertical gate bar",
            "Tightly-stacked strata + boundary seam",
            "Hairline comparison ledger",
            "Proportional bars + ceiling mark",
            "Row-aligned before → after split",
            "Left-rail indented tree",
            "Contradiction-centered unified mechanism comparison",
            "under what conditions each approach holds, where it breaks down in practice, and what we take versus leave",
            "Anti-card rule",
            "Post-visual prose reduction",
            "references/evaluation.md",
        ):
            self.assertIn(marker, skill_text, f"skills/inline-visual/SKILL.md missing marker: {marker}")

        for jargon in ("betting premises", "empirical breakpoints", "adopt/reject cuts", "transformation gates"):
            self.assertNotIn(jargon, skill_text.lower(), f"skills/inline-visual/SKILL.md must avoid stilted jargon: {jargon}")

        self.assertNotIn("inline-visual", (ROOT / "core/soul.md").read_text(encoding="utf-8"))
        self.assertNotIn("inline-visual", (ROOT / "core/hooks.json").read_text(encoding="utf-8"))

    def test_crux_first_reasoning_first_principles_activation_and_step2(self):
        for base in (
            ROOT / "skills/crux-first-reasoning/SKILL.md",
            ROOT / ".agents/skills/crux-first-reasoning/SKILL.md",
            ROOT / "plugins/oydodo-skills/skills/crux-first-reasoning/SKILL.md",
        ):
            text = base.read_text(encoding="utf-8")
            front = text.split("---", 2)[1]
            header = yaml.safe_load(front)
            desc = header["description"]
            for trigger in (
                "first principles",
                "第一性原理",
                "由表及里",
                "dominant tension",
                "binding constraint",
                "主要矛盾、主次关系",
                "Skip simple facts, mechanical checklists, translations, wording-only edits, and straightforward execution.",
            ):
                self.assertIn(trigger, desc, f"{base} description missing: {trigger}")
            for step2_marker in (
                "First strip away inherited conventions, analogies, and surface noise down to the underlying physical, logical, or organizational reality (first principles)",
                "at this stage",
                "what changed condition would flip",
                "from-scratch rewrites",
            ):
                self.assertIn(step2_marker, text, f"{base} Step 2 missing: {step2_marker}")

        meta = yaml.safe_load((ROOT / "skills/crux-first-reasoning/agents/openai.yaml").read_text(encoding="utf-8"))
        short_desc = meta["interface"]["short_description"]
        self.assertGreaterEqual(len(short_desc), 25)
        self.assertLessEqual(len(short_desc), 64)
        default_prompt = meta["interface"]["default_prompt"]
        self.assertIn("first principles", default_prompt)
        self.assertIn("第一性原理", default_prompt)

        eval_text = (ROOT / "skills/crux-first-reasoning/references/evaluation.md").read_text(encoding="utf-8")
        self.assertIn("First-principles stripping without blind from-scratch rewrite", eval_text)
        self.assertIn("First-principles stripping of an inherited approval convention", eval_text)
        routing_text = (ROOT / "tests/core-routing.md").read_text(encoding="utf-8")
        self.assertIn("用第一性原理分析", routing_text)
        self.assertIn("请从第一性原理拆解", routing_text)
        # Ensure the routing table has no stray blank line breaking the first-principles rows.
        table_section = routing_text.split("| 测试输入 |", 1)[1].split("## 人工观察项", 1)[0].strip()
        self.assertNotIn("\n\n|", table_section, "tests/core-routing.md routing table has a broken blank line")

    def test_direct_prose_and_technical_english_contracts_and_boundaries(self):
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        by_name = {s["name"]: s for s in registry["skills"]}
        self.assertNotIn("direct-chinese", by_name)
        self.assertNotIn("technical-language", by_name)

        for retired_path in (
            ROOT / "skills/direct-chinese",
            ROOT / ".agents/skills/direct-chinese",
            ROOT / "plugins/oydodo-skills/skills/direct-chinese",
            ROOT / ".agents/skills/technical-language",
            ROOT / "plugins/oydodo-skills/skills/technical-language",
            ROOT / ".agents/licenses/technical-language-LICENSE",
            ROOT / "plugins/oydodo-skills/licenses/technical-language-LICENSE",
        ):
            self.assertFalse(retired_path.exists(), f"Retired path must be absent: {retired_path}")

        entry = by_name["direct-prose"]
        self.assertEqual(entry["source"], "maintained")
        self.assertEqual(entry["category"], "writing")
        self.assertEqual(entry["skill_path"], "skills/direct-prose")
        self.assertEqual(entry["capability_layer"], "writing")
        self.assertNotIn("description_override", entry)

        curation = yaml.safe_load((ROOT / "registry/curation.yaml").read_text(encoding="utf-8"))
        self.assertIn("direct-prose", curation["selected"]["writing"])
        self.assertIn("technical-english", curation["selected"]["writing"])
        self.assertNotIn("direct-chinese", curation["selected"]["writing"])
        self.assertNotIn("technical-language", curation["selected"]["writing"])

        profile = yaml.safe_load((ROOT / "profiles/core.yaml").read_text(encoding="utf-8"))
        writing_names = [item["name"] for item in profile["writing_skills"]]
        self.assertIn("direct-prose", writing_names)
        self.assertIn("technical-english", writing_names)
        self.assertNotIn("direct-chinese", writing_names)
        self.assertNotIn("technical-language", writing_names)
        self.assertIs(profile["routing"]["direct_prose_for_sharp_stance_and_plain_english_or_chinese_prose"], True)

        for rel in ("SKILL.md", "agents/openai.yaml", "references/evaluation.md"):
            source = (ROOT / "skills/direct-prose" / rel).read_bytes()
            for target_root in (".agents/skills/direct-prose", "plugins/oydodo-skills/skills/direct-prose"):
                self.assertEqual(
                    source,
                    (ROOT / target_root / rel).read_bytes(),
                    f"Mirror drift in {target_root}/{rel}",
                )

        skill_text = (ROOT / "skills/direct-prose/SKILL.md").read_text(encoding="utf-8")
        line_count = len(skill_text.splitlines())
        self.assertGreaterEqual(line_count, 35)
        self.assertLessEqual(line_count, 45)
        front = skill_text.split("---", 2)[1]
        header = yaml.safe_load(front)
        self.assertEqual(header["name"], "direct-prose")
        self.assertNotIn("disable-model-invocation", header)
        meta = yaml.safe_load((ROOT / "skills/direct-prose/agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIsNot(meta.get("policy", {}).get("allow_implicit_invocation"), False)
        dp_short_desc = meta["interface"]["short_description"]
        self.assertGreaterEqual(len(dp_short_desc), 25)
        self.assertLessEqual(len(dp_short_desc), 64)

        for marker in (
            "English or Chinese",
            "观点文、方法论长文、问题剖析、评论、公开分享稿、演讲稿",
            "看对象开口",
            "破立分明、敢下判断",
            "preserve the source's evidence, meaning, and warranted certainty",
            "never invent numbers, measurements, unstated causes, or fake certainty",
            "可能会拖慢整体效率",
            "优先查清这次故障的根因并修掉",
            "用平台支持业务，把流程接完整并留住经验",
            "This change may affect latency",
            "Use our new platform to run reliably without interruptions",
            "说清它靠什么条件成立、实际证据在哪儿断了或行不通、取什么舍什么",
            "Boundaries & Completion Check",
            "说实在话、动词落到实事上",
            "反角色扮演、不喊口号",
            "赋能",
            "押注前提",
            "同志们",
            "if every classical or philosophical label is removed, does the argument still stand on facts and logic alone?",
            "crux-first-reasoning",
            "crux-first-writing",
            "technical-writing",
            "technical-english",
            "technical-documentation",
            "references/evaluation.md",
        ):
            self.assertIn(marker, skill_text, f"skills/direct-prose/SKILL.md missing marker: {marker}")
        self.assertNotIn("每次发布被硬生生拖慢了 20 分钟", skill_text)
        self.assertNotIn("technical-language", skill_text)

        # Reciprocal handoff from crux-first-writing to technical-writing, direct-prose, and technical-english.
        for cfw_path in (
            ROOT / "skills/crux-first-writing/SKILL.md",
            ROOT / ".agents/skills/crux-first-writing/SKILL.md",
            ROOT / "plugins/oydodo-skills/skills/crux-first-writing/SKILL.md",
        ):
            cfw_text = cfw_path.read_text(encoding="utf-8")
            cfw_header = yaml.safe_load(cfw_text.split("---", 2)[1])
            for target_skill in ("direct-prose", "technical-writing", "technical-english"):
                self.assertIn(target_skill, cfw_header["description"], f"{cfw_path} frontmatter missing {target_skill}")
                self.assertIn(f"`{target_skill}`", cfw_text, f"{cfw_path} body missing {target_skill} handoff")
            self.assertNotIn("direct-chinese", cfw_text)
            self.assertNotIn("technical-language", cfw_text)

        self.assertNotIn("direct-prose", (ROOT / "core/soul.md").read_text(encoding="utf-8"))
        self.assertNotIn("direct-prose", (ROOT / "core/hooks.json").read_text(encoding="utf-8"))

        # technical-writing boundary & untouched upstream body.
        tw_entry = by_name["technical-writing"]
        self.assertEqual(tw_entry["source"], "luoling")
        tw_desc = tw_entry["description_override"]
        for marker in (
            "calm, low-ego internal Chinese engineering design docs",
            "RFCs",
            "peer review notes",
            "architecture writeups",
            "direct-prose",
        ):
            self.assertIn(marker, tw_desc, f"technical-writing description_override missing: {marker}")
        self.assertNotIn("direct-chinese", tw_desc)
        tw_original = (ROOT / "upstream/technical-writing/SKILL.md").read_text(encoding="utf-8")
        tw_generated = (ROOT / "plugins/oydodo-skills/skills/technical-writing/SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(tw_original.split("---", 2)[2], tw_generated.split("---", 2)[2])

        # technical-english rename from pinned upstream technical-language-skill without editing upstream.
        te_entry = by_name["technical-english"]
        self.assertEqual(te_entry["source"], "jjsnack")
        self.assertEqual(te_entry["source_name"], "technical-language")
        self.assertEqual(te_entry["skill_path"], "upstream/technical-language-skill")
        te_desc = te_entry["description_override"]
        for marker in (
            "English technical prose only",
            "translation-ready technical source copy",
            "ASD-STE100",
            "strips personal voice",
            "technical-documentation",
            "technical-writing",
            "direct-prose",
        ):
            self.assertIn(marker, te_desc, f"technical-english description_override missing: {marker}")
        te_original = (ROOT / "upstream/technical-language-skill/SKILL.md").read_text(encoding="utf-8")
        for target_root in (".agents/skills/technical-english", "plugins/oydodo-skills/skills/technical-english"):
            te_generated = (ROOT / target_root / "SKILL.md").read_text(encoding="utf-8")
            te_header = yaml.safe_load(te_generated.split("---", 2)[1])
            self.assertEqual(te_header["name"], "technical-english")
            self.assertEqual(te_original.split("---", 2)[2], te_generated.split("---", 2)[2])

            te_readme = (ROOT / target_root / "README.md").read_text(encoding="utf-8")
            self.assertTrue(te_readme.startswith("# technical-english\n"), f"{target_root}/README.md heading not rewritten")
            self.assertIn("~/.claude/skills/technical-english", te_readme)
            self.assertIn("$HOME/.claude/skills/technical-english/hooks/techlang-check.sh", te_readme)
            self.assertIn("cp -r technical-language-skill ~/.claude/skills/technical-english", te_readme)
            self.assertNotIn("/skills/technical-language", te_readme)

            te_hook = (ROOT / target_root / "hooks/techlang-check.sh").read_text(encoding="utf-8")
            self.assertIn("the technical-english skill", te_hook)
            self.assertIn('msg="technical-english:', te_hook)
            self.assertNotIn("the technical-language skill", te_hook)
            self.assertNotIn('msg="technical-language:', te_hook)
        self.assertEqual(
            (ROOT / "upstream/technical-language-skill/LICENSE").read_bytes(),
            (ROOT / "plugins/oydodo-skills/licenses/technical-english-LICENSE").read_bytes(),
        )
        # Strict source_name validation: reject omitted mismatch, wrong name, and non-string/empty values.
        with self.assertRaises(ValueError):
            normalized_skill(te_original.encode("utf-8"), "technical-english", te_desc)
        with self.assertRaises(ValueError):
            normalized_skill(te_original.encode("utf-8"), "technical-english", te_desc, source_name="wrong-name")
        for invalid_source_name in ("", "   ", False, 0, [], None):
            with self.subTest(invalid_source_name=invalid_source_name):
                with self.assertRaises(ValueError):
                    normalized_skill(
                        te_original.encode("utf-8"),
                        "technical-language",
                        te_desc,
                        source_name=invalid_source_name,
                    )

    def test_manual_cases_cover_nontrivial_emergence_and_counterexamples(self):
        cases = (ROOT / "tests/core-routing.md").read_text(encoding="utf-8")
        for scenario in (
            "A1 · P6", "A2 · P6", "B1 ·", "B2 ·",
            "C1 · P10", "C2 · P10", "C3 · P10", "D ·", "E ·", "F ·",
            "G1 · 涌现", "G2 · 伪涌现", "G3 · 实践论",
            "G4 · 二阶效应", "G5 · 代理指标", "G6 · 守虚",
            "G7 · 知止", "G8 · 外因主导", "G9 · 经典引文",
            "G10 · 多阶段试点汇报与反平铺罗列", "G11 · 尚简即最小而完整",
        ):
            self.assertIn(scenario, cases)
        for critical in (
            "Trusted Main Admission", "create-unsectioned",
            "serviceName", "cps_mcp_service.py", "--workspace",
            "Bearer token", "SQLite Task Ledger", "独占锁", "Bridge",
            "生命周期", "权限", "Portfolio 编排引擎", "单写所有权",
            "20 个微服务", "续费率下降", "不可逆数据迁移",
            "有限目标已经满足", "外部政策变化", "经典引文",
            "6 阶段维护工作流试点", "主次层级", "最小而完整（麻雀虽小，五脏俱全）",
        ):
            self.assertIn(critical, cases)
        self.assertIn("不是已通过的实际 Agent 行为测试", cases)

    def test_v0127_premise_audit_contradiction_boundaries_and_synergies(self):
        # Curated skill count stays 21 (10 maintained + 11 external).
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        entries = registry["skills"]
        self.assertEqual(len(entries), 21)
        self.assertEqual(sum(1 for e in entries if e["source"] == "maintained"), 10)
        self.assertEqual(sum(1 for e in entries if e["source"] != "maintained"), 11)

        # PRODUCT.md clarifies independent triggering + on-demand synergy without forced pipelines.
        product = (ROOT / "PRODUCT.md").read_text(encoding="utf-8")
        for marker in (
            "独立触发、按需联动，不做强制流水线",
            "职责单一、按任务单独触发",
            "自然互相呼应与交接",
        ):
            self.assertIn(marker, product, f"PRODUCT.md missing marker: {marker}")

        # independent-judgment: bidirectional self-premise audit, contradiction-based boundaries, synergy note & evals.
        ij_source = (ROOT / "skills/independent-judgment/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/independent-judgment/SKILL.md",
            "plugins/oydodo-skills/skills/independent-judgment/SKILL.md",
        ):
            self.assertEqual(ij_source, (ROOT / rel).read_bytes())
        ij_text = ij_source.decode("utf-8")
        for marker in (
            "双向审视前提与出发点",
            "Agent 自己上一轮给过的方案",
            "第一性原理和矛盾分析",
            "直接推翻重立，不替自己事后找补",
            "不因对方一句追问就机械退让",
            "按内在矛盾划清边界",
            "不凭表面相似或同时出现",
            "同一对内在矛盾、状态和变化节奏",
            "底层方法论与具体操作规程",
            "跨语种直白写法与单语种语法规范",
            "长期协调与临时探路",
            "**分工**：",
            "`crux-first-reasoning`",
            "`interview-me`",
            "`scout`",
            "核查决定性外部事实的单次速查行内完成",
            "需要持续多源比对或沉淀带引用记录时用 `research`",
            "按需触发与交接",
            "不套固定流程",
            "references/evaluation.md",
        ):
            self.assertIn(marker, ij_text, f"skills/independent-judgment/SKILL.md missing marker: {marker}")

        ij_eval = (ROOT / "skills/independent-judgment/references/evaluation.md").read_bytes()
        for rel in (
            ".agents/skills/independent-judgment/references/evaluation.md",
            "plugins/oydodo-skills/skills/independent-judgment/references/evaluation.md",
        ):
            self.assertEqual(ij_eval, (ROOT / rel).read_bytes())
        ij_eval_text = ij_eval.decode("utf-8")
        for marker in (
            "Flawed agent-proposed starting point",
            "Evidence-backed starting point",
            "Boundary violation rejected via internal contradiction and rate of change",
            "Negative control",
        ):
            self.assertIn(marker, ij_eval_text, f"independent-judgment evaluation.md missing: {marker}")

        # crux-first-reasoning: Step 1 self-premise + interview-me, Step 2 boundaries, Step 3 research, Boundaries scout.
        cfr_source = (ROOT / "skills/crux-first-reasoning/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/crux-first-reasoning/SKILL.md",
            "plugins/oydodo-skills/skills/crux-first-reasoning/SKILL.md",
        ):
            self.assertEqual(cfr_source, (ROOT / rel).read_bytes())
        cfr_text = cfr_source.decode("utf-8")
        for marker in (
            "Apply this starting-point check to **both** the user's framing **and** your own prior proposed direction or premise",
            "first principles and contradiction analysis",
            "switch to `interview-me`",
            "Separate distinct objects, layers, and states by their governing internal contradictions and rates of change",
            "never conflate things that merely look similar or happen to co-occur",
            "verify the decisive claim at its primary source",
            "invoke `research`",
            "move to `scout`",
            "next discriminating probe",
        ):
            self.assertIn(marker, cfr_text, f"skills/crux-first-reasoning/SKILL.md missing marker: {marker}")

        cfr_eval = (ROOT / "skills/crux-first-reasoning/references/evaluation.md").read_text(encoding="utf-8")
        self.assertIn("Self-premise re-check: overturning a prior agent direction", cfr_eval)
        self.assertIn("Contradiction-based boundary separation", cfr_eval)

        # research -> inline-visual synergy cue in Step 3.
        res_source = (ROOT / "skills/research/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/research/SKILL.md",
            "plugins/oydodo-skills/skills/research/SKILL.md",
        ):
            self.assertEqual(res_source, (ROOT / rel).read_bytes())
        res_text = res_source.decode("utf-8")
        self.assertIn("pair the written verdict with `inline-visual`", res_text)
        self.assertIn("keeping the cited Markdown report complete on its own", res_text)

        # codegraph -> diagnosing-bugs synergy cue in Step 4.
        cg_source = (ROOT / "skills/codegraph/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/codegraph/SKILL.md",
            "plugins/oydodo-skills/skills/codegraph/SKILL.md",
        ):
            self.assertEqual(cg_source, (ROOT / rel).read_bytes())
        cg_text = cg_source.decode("utf-8")
        self.assertIn("once structural call paths are mapped, hand off to `diagnosing-bugs`", cg_text)
        self.assertIn("difficult runtime failure signal", cg_text)

        # interview-me keeps direct collaboration cues while aligning conditionally with Step 6 turn-stop rule.
        im_source = (ROOT / "skills/interview-me/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/interview-me/SKILL.md",
            "plugins/oydodo-skills/skills/interview-me/SKILL.md",
        ):
            self.assertEqual(im_source, (ROOT / rel).read_bytes())
        im_text = im_source.decode("utf-8")
        for marker in (
            "After the user confirms the statement of intent and Step 6 ends the turn, follow whatever the user chooses next—direct implementation, saving a note, stopping, or invoking a downstream skill—and never start a downstream handoff in the confirmation turn.",
            "Only pick a matching skill below when the user's next choice calls for it:",
        ):
            self.assertIn(marker, im_text, f"skills/interview-me/SKILL.md missing marker: {marker}")

        im_eval = (ROOT / "skills/interview-me/references/evaluation.md").read_bytes()
        for rel in (
            ".agents/skills/interview-me/references/evaluation.md",
            "plugins/oydodo-skills/skills/interview-me/references/evaluation.md",
        ):
            self.assertEqual(im_eval, (ROOT / rel).read_bytes())
        self.assertIn("Next-turn user choice without forced downstream skill", im_eval.decode("utf-8"))

        # crux-first-writing keeps its direct link to crux-first-reasoning and independent-judgment intact.
        cfw_text = (ROOT / "skills/crux-first-writing/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("`crux-first-reasoning` and `independent-judgment` decide what is true and what is central. This Skill writes from their settled result.", cfw_text)

    def test_v0128_real_pain_anchor_and_calibrated_criteria(self):
        # crux-first-reasoning Step 1 anchors on real-world pain resolution + diagnostic guardrail balance.
        cfr_source = (ROOT / "skills/crux-first-reasoning/SKILL.md").read_bytes()
        for rel in (
            ".agents/skills/crux-first-reasoning/SKILL.md",
            "plugins/oydodo-skills/skills/crux-first-reasoning/SKILL.md",
        ):
            self.assertEqual(cfr_source, (ROOT / rel).read_bytes())
        cfr_text = cfr_source.decode("utf-8")
        self.assertNotIn(
            "Do not confuse a requested checklist, a proposed method, or completed activities with the underlying outcome.",
            cfr_text,
        )
        for marker in (
            "Never mistake any deliverable or passing check (even one in existing docs) for resolving the real-world pain",
            "*if this passes completely, could the real pain remain untouched?*",
            "Keep useful tests and measurements as diagnostic guardrails: neither discard them wholesale nor let them replace the real outcome.",
        ):
            self.assertIn(marker, cfr_text, f"skills/crux-first-reasoning/SKILL.md missing marker: {marker}")

        # Evaluation cases 22-23 and updated supplemental scoring range are mirrored.
        cfr_eval = (ROOT / "skills/crux-first-reasoning/references/evaluation.md").read_bytes()
        for rel in (
            ".agents/skills/crux-first-reasoning/references/evaluation.md",
            "plugins/oydodo-skills/skills/crux-first-reasoning/references/evaluation.md",
        ):
            self.assertEqual(cfr_eval, (ROOT / rel).read_bytes())
        cfr_eval_text = cfr_eval.decode("utf-8")
        for marker in (
            "### 22. Real-world pain versus passing proxy checks",
            "### 23. Anti-regression guardrail: keep useful measurements without metric fetishism",
            "For cases 12–23, score separately:",
        ):
            self.assertIn(marker, cfr_eval_text, f"crux-first-reasoning evaluation.md missing: {marker}")

        # PRODUCT.md and README.md anchor primary criteria on daily collaboration outcomes and demote A/B & routing to guardrails.
        product = (ROOT / "PRODUCT.md").read_text(encoding="utf-8")
        for marker in ("真实日常协作结果", "辅助诊断与防回归工具", "不能代替日常协作结果"):
            self.assertIn(marker, product, f"PRODUCT.md missing marker: {marker}")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for marker in ("真实日常协作结果", "辅助诊断与防回归工具", "不能代替日常结果"):
            self.assertIn(marker, readme, f"README.md missing marker: {marker}")


if __name__ == "__main__":
    unittest.main()
