"""Static contracts for Soul three-pillar synthesis, semantic boundaries, and emergence guardrails.

Actual Agent routing and runtime loading are tested manually via core-routing.md.
"""

import unittest
from pathlib import Path

import yaml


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
            "docs/soul/README.md": ("毛泽东辩证唯物主义", "老子《道德经》", "涌现"),
            "docs/soul/dialectical-materialism.md": ("《矛盾论》", "《实践论》", "实践—认识—再实践—再认识"),
            "docs/soul/dao-de-jing.md": ("知反", "不执", "尚简", "因势", "守虚", "知止"),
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

    def test_manual_cases_cover_nontrivial_emergence_and_counterexamples(self):
        cases = (ROOT / "tests/core-routing.md").read_text(encoding="utf-8")
        for scenario in (
            "A1 · P6", "A2 · P6", "B1 ·", "B2 ·",
            "C1 · P10", "C2 · P10", "C3 · P10", "D ·", "E ·", "F ·",
            "G1 · 涌现", "G2 · 伪涌现", "G3 · 实践论",
            "G4 · 二阶效应", "G5 · 代理指标", "G6 · 守虚",
            "G7 · 知止", "G8 · 外因主导", "G9 · 经典引文",
        ):
            self.assertIn(scenario, cases)
        for critical in (
            "Trusted Main Admission", "create-unsectioned",
            "serviceName", "cps_mcp_service.py", "--workspace",
            "Bearer token", "SQLite Task Ledger", "独占锁", "Bridge",
            "生命周期", "权限", "Portfolio 编排引擎", "单写所有权",
            "20 个微服务", "续费率下降", "不可逆数据迁移",
            "有限目标已经满足", "外部政策变化", "经典引文",
        ):
            self.assertIn(critical, cases)
        self.assertIn("不是已通过的实际 Agent 行为测试", cases)


if __name__ == "__main__":
    unittest.main()
