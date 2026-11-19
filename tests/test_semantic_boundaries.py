"""Static contracts only; actual Agent routing is tested manually via core-routing.md."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SemanticBoundaryContractTest(unittest.TestCase):
    def test_rule_has_one_canonical_source_and_is_distributed(self):
        source = (ROOT / "skills/philosophical-foundation/SKILL.md").read_bytes()
        body = source.decode("utf-8")
        for required in ("语义与机制边界", "独立行为", "合法反事实",
                         "可观察失败路径", "可信的威胁路径", "不要求填表"):
            self.assertIn(required, body)
        for relative in (
            ".agents/skills/philosophical-foundation/SKILL.md",
            "plugins/oydodo-skills/skills/philosophical-foundation/SKILL.md",
        ):
            self.assertEqual(source, (ROOT / relative).read_bytes())
        core = (ROOT / "core/always-on.md").read_bytes()
        self.assertIn("不将偶然相关性当作必然关系", core.decode("utf-8"))
        self.assertEqual(core, (ROOT / "plugins/oydodo-skills/core/always-on.md").read_bytes())
        self.assertNotIn("语义与机制边界", (ROOT / "core/hooks.json").read_text(encoding="utf-8"))

    def test_manual_cases_cover_nontrivial_and_counterexamples(self):
        cases = (ROOT / "tests/core-routing.md").read_text(encoding="utf-8")
        for scenario in ("A1 · P6", "A2 · P6", "B ·", "C ·", "D ·", "E ·", "F ·"):
            self.assertIn(scenario, cases)
        for critical in ("Trusted Main Admission", "create-unsectioned",
                         "serviceName", "Bridge", "生命周期", "权限"):
            self.assertIn(critical, cases)
        self.assertIn("不是已通过的实际 Agent 行为测试", cases)


if __name__ == "__main__":
    unittest.main()
