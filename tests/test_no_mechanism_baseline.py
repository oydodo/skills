"""Static contract only: live Agent routing is evaluated in core-routing.md."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class NoMechanismBaselineContractTest(unittest.TestCase):
    def test_canonical_rule_is_distributed_without_global_hook_growth(self):
        source = (ROOT / "skills/philosophical-foundation/SKILL.md").read_bytes()
        text = source.decode("utf-8")
        for required in ("无机制基线", "什么可观察失败", "已有边界是否覆盖", "Project 授权"):
            self.assertIn(required, text)
        for relative in (
            ".agents/skills/philosophical-foundation/SKILL.md",
            "plugins/oydodo-skills/skills/philosophical-foundation/SKILL.md",
        ):
            self.assertEqual(source, (ROOT / relative).read_bytes())
        hook = (ROOT / "core/always-on.md").read_text(encoding="utf-8")
        self.assertNotIn("无机制基线", hook)

    def test_p6_positive_and_negative_manual_cases_are_present(self):
        cases = (ROOT / "tests/core-routing.md").read_text(encoding="utf-8")
        self.assertIn("Trusted Main Admission", cases)
        self.assertIn("无证据则不增加 Main 角色准入门槛", cases)
        self.assertIn("跨 Project 泄露风险", cases)
        self.assertIn("不因简化而删除真实安全边界", cases)
        self.assertIn("待实测", cases)


if __name__ == "__main__":
    unittest.main()
