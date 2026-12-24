"""Structural and disjointness contracts for registry/external.yaml."""
from __future__ import annotations

from pathlib import Path
import tempfile
import unittest

import yaml

from scripts.build_plugins import validate_external_boundaries

ROOT = Path(__file__).resolve().parents[1]
MAIN_REGISTRY = ROOT / "registry/skills.yaml"
EXTERNAL_REGISTRY = ROOT / "registry/external.yaml"

MIGRATED_EXTERNAL_SKILLS = {
    "ponytail",
    "grilling",
    "domain-modeling",
    "prototype",
    "diagnosing-bugs",
    "writing-for-agents",
    "retro",
    "visual-explainer",
    "technical-writing",
    "technical-documentation",
    "technical-english",
    "technical-language",
}

MATT_ALLOWED_SKILLS = {
    "grilling",
    "domain-modeling",
    "prototype",
    "diagnosing-bugs",
    "writing-for-agents",
    "retro",
    "tdd",
}


class ExternalRegistryContractTest(unittest.TestCase):
    def load_registries(self) -> tuple[dict, dict]:
        main_doc = yaml.safe_load(MAIN_REGISTRY.read_text(encoding="utf-8"))
        ext_doc = yaml.safe_load(EXTERNAL_REGISTRY.read_text(encoding="utf-8"))
        return main_doc, ext_doc

    def test_external_manifest_schema_and_execution_gate(self):
        _, ext_doc = self.load_registries()
        self.assertIsInstance(ext_doc, dict)
        self.assertGreaterEqual(ext_doc.get("version", 0), 1)

        gate = ext_doc.get("execution_gate")
        self.assertIsInstance(gate, dict)
        self.assertIs(gate.get("requires_user_confirmation"), True)
        self.assertIs(gate.get("auto_install"), False)
        self.assertTrue(isinstance(gate.get("rule"), str) and gate["rule"].strip())

        entries = ext_doc.get("entries")
        self.assertIsInstance(entries, list)
        self.assertTrue(entries)

        seen_ids: set[str] = set()
        seen_skills: set[str] = set()
        for entry in entries:
            entry_id = entry.get("id")
            with self.subTest(entry_id=entry_id):
                self.assertTrue(isinstance(entry_id, str) and entry_id.strip())
                self.assertNotIn(entry_id, seen_ids, f"Duplicate external entry id: {entry_id}")
                seen_ids.add(entry_id)

                self.assertIn(entry.get("group"), {"core_external", "writing_external"})
                self.assertEqual(entry.get("status"), "active")
                self.assertNotIn("decision_note", entry)
                self.assertTrue(isinstance(entry.get("repo"), str) and "/" in entry["repo"])
                self.assertTrue(isinstance(entry.get("url"), str) and entry["url"].startswith("https://"))
                self.assertTrue(isinstance(entry.get("license"), str) and entry["license"].strip())
                self.assertIn(entry.get("install_mode"), {"native_plugin", "selected_skills"})
                self.assertTrue(isinstance(entry.get("why_not_bundled"), str) and entry["why_not_bundled"].strip())

                skills = entry.get("skills")
                self.assertIsInstance(skills, list)
                self.assertTrue(skills)
                for skill in skills:
                    sname = skill.get("name")
                    self.assertTrue(isinstance(sname, str) and sname.strip())
                    self.assertNotIn(sname, seen_skills, f"Duplicate external skill name: {sname}")
                    seen_skills.add(sname)

                for cmd_field in ("install_commands", "verify_commands"):
                    cmd_map = entry.get(cmd_field)
                    self.assertIsInstance(cmd_map, dict)
                    self.assertTrue(cmd_map, f"{entry_id} missing {cmd_field}")
                    for surface, cmds in cmd_map.items():
                        self.assertIsInstance(cmds, list, f"{entry_id}.{cmd_field}.{surface} must be a list")
                        self.assertTrue(
                            any(isinstance(c, str) and c.strip() and not c.strip().startswith("#") for c in cmds),
                            f"{entry_id}.{cmd_field}.{surface} must contain at least one executable command",
                        )

    def test_disjoint_from_main_registry_and_mirrors_exclude_migrated_skills(self):
        main_doc, ext_doc = self.load_registries()
        main_names = {item["name"] for item in main_doc["skills"]}

        ext_names: set[str] = set()
        for entry in ext_doc["entries"]:
            for skill in entry["skills"]:
                ext_names.add(skill["name"])
                if skill.get("legacy_alias"):
                    ext_names.add(skill["legacy_alias"])

        self.assertTrue(
            main_names.isdisjoint(ext_names),
            f"Name collision between skills.yaml and external.yaml: {main_names & ext_names}",
        )
        self.assertTrue(
            main_names.isdisjoint(MIGRATED_EXTERNAL_SKILLS),
            f"Migrated third-party skills still present in registry/skills.yaml: {main_names & MIGRATED_EXTERNAL_SKILLS}",
        )

        for mirror in (ROOT / ".agents/skills", ROOT / "plugins/oydodo-skills/skills"):
            installed = {p.parent.name for p in mirror.glob("*/SKILL.md")}
            self.assertTrue(
                installed.isdisjoint(MIGRATED_EXTERNAL_SKILLS),
                f"Migrated third-party skills still present in {mirror}: {installed & MIGRATED_EXTERNAL_SKILLS}",
            )

    def test_specific_entry_guardrails(self):
        _, ext_doc = self.load_registries()
        by_id = {entry["id"]: entry for entry in ext_doc["entries"]}

        # ponytail: full native plugin, preserving upstream default always-on mode
        ponytail = by_id["ponytail"]
        self.assertEqual(ponytail["repo"], "DietrichGebert/ponytail")
        self.assertEqual(ponytail["install_mode"], "native_plugin")
        self.assertIs(ponytail.get("preserve_upstream_default_mode"), True)
        all_ponytail_cmds = "\n".join(
            cmd for cmds in ponytail["install_commands"].values() for cmd in cmds
        )
        self.assertNotIn("defaultMode", all_ponytail_cmds)

        # visual-explainer: upstream native plugin
        ve = by_id["visual-explainer"]
        self.assertEqual(ve["repo"], "nicobailon/visual-explainer")
        self.assertEqual(ve["install_mode"], "native_plugin")

        # mattpocock/skills: strictly 7 selected skills, never full-repo install
        matt = by_id["mattpocock-selected"]
        self.assertEqual(matt["repo"], "mattpocock/skills")
        self.assertEqual(matt["install_mode"], "selected_skills")
        self.assertIs(matt.get("forbid_full_repo_install"), True)
        matt_names = {s["name"] for s in matt["skills"]}
        self.assertEqual(matt_names, MATT_ALLOWED_SKILLS)
        for cmds in matt["install_commands"].values():
            for cmd in cmds:
                self.assertNotIn("--all", cmd)
                self.assertNotIn("plugin install", cmd)
                self.assertNotIn("plugin add", cmd)

        # 2 writing upstreams are active entries in writing_external
        writing_ids = {"technical-writing", "technical-language"}
        self.assertEqual(
            {eid for eid, e in by_id.items() if e["group"] == "writing_external"},
            writing_ids,
        )
        for wid in writing_ids:
            entry = by_id[wid]
            self.assertEqual(entry["group"], "writing_external")
            self.assertEqual(entry["status"], "active")
            self.assertNotIn("decision_note", entry)

        # Plain reference links (e.g. deepseek-harness) stay outside git submodules
        refs = {ref["id"]: ref for ref in ext_doc.get("references", [])}
        self.assertIn("deepseek-harness", refs)
        self.assertTrue(refs["deepseek-harness"]["url"].startswith("https://github.com/deepseek-ai/deepseek-harness"))

    def test_external_tools_directory_skill_boundary(self):
        main_doc, ext_doc = self.load_registries()
        main_by_name = {item["name"]: item for item in main_doc["skills"]}

        # external-tools must be a self-maintained directory skill in registry/skills.yaml.
        self.assertIn("external-tools", main_by_name)
        entry = main_by_name["external-tools"]
        self.assertEqual(entry["source"], "maintained")
        self.assertEqual(entry["skill_path"], "skills/external-tools")

        src_dir = ROOT / "skills/external-tools"
        for rel in ("SKILL.md", "agents/openai.yaml", "references/evaluation.md"):
            self.assertTrue((src_dir / rel).is_file(), f"Missing {src_dir / rel}")

        for mirror in (ROOT / ".agents/skills/external-tools", ROOT / "plugins/oydodo-skills/skills/external-tools"):
            self.assertTrue((mirror / "SKILL.md").is_file(), f"Missing mirrored SKILL.md in {mirror}")
            self.assertTrue((mirror / "agents/openai.yaml").is_file(), f"Missing mirrored openai.yaml in {mirror}")
            self.assertEqual(
                (mirror / "references/evaluation.md").read_bytes(),
                (src_dir / "references/evaluation.md").read_bytes(),
            )

        # Default-uninstalled heavy external software (e.g. craft-anything) belongs in
        # skills/external-tools/, NOT in registry/external.yaml entries or references.
        for entry_item in ext_doc.get("entries", []):
            blob = " ".join(
                str(v)
                for v in (
                    entry_item.get("id", ""),
                    entry_item.get("repo", ""),
                    entry_item.get("url", ""),
                    *(s.get("name", "") for s in entry_item.get("skills", [])),
                )
            ).lower()
            self.assertNotIn("craft-anything", blob, "craft-anything must not be listed in registry/external.yaml")
        for ref_item in ext_doc.get("references", []):
            blob = " ".join(
                str(v) for v in (ref_item.get("id", ""), ref_item.get("repo", ""), ref_item.get("url", ""))
            ).lower()
            self.assertNotIn("craft-anything", blob, "craft-anything must not be listed in registry/external.yaml references")

        # core/hooks.json must never auto-install or wire craft-anything.
        hooks_text = (ROOT / "core/hooks.json").read_text(encoding="utf-8").lower()
        self.assertNotIn("craft-anything", hooks_text)

    def test_external_boundary_validator_blocks_name_alias_and_undeclared_overlap_collisions(self):
        # Live repo passes deterministic external boundary checks.
        validate_external_boundaries(ROOT)

        def base_docs() -> tuple[dict, dict]:
            main_doc = {
                "version": 31,
                "auto_budget": {"max_auto_skills": 12, "max_auto_description_chars": 4000},
                "skills": [
                    {
                        "name": "research",
                        "source": "maintained",
                        "domain": "investigation",
                        "invocation": "auto",
                        "skill_path": "skills/research",
                    }
                ],
            }
            ext_doc = {
                "version": 1,
                "entries": [
                    {
                        "id": "ext-pack",
                        "skills": [
                            {
                                "name": "tdd",
                                "legacy_alias": "behavior-testing",
                                "aliases": ["red-green"],
                                "upstream_path": "skills/engineering/tdd",
                            }
                        ],
                    }
                ],
                "references": [{"id": "deepseek-harness"}],
            }
            return main_doc, ext_doc

        with tempfile.TemporaryDirectory() as tmp:
            empty_root = Path(tmp)

            # Baseline passes.
            m, e = base_docs()
            validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)

            # Negative 1: maintained name collides with external skill name.
            m, e = base_docs()
            m["skills"].append({"name": "tdd", "source": "maintained", "domain": "engineering", "invocation": "auto", "skill_path": "skills/tdd"})
            with self.assertRaisesRegex(ValueError, r"EXTERNAL REGISTRY BOUNDARY COLLISION.*'tdd'"):
                validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)

            # Negative 2: maintained name collides with external legacy_alias or aliases[].
            for colliding in ("behavior-testing", "red-green"):
                with self.subTest(colliding_alias=colliding):
                    m, e = base_docs()
                    m["skills"].append({"name": colliding, "source": "maintained", "domain": "engineering", "invocation": "auto", "skill_path": f"skills/{colliding}"})
                    with self.assertRaisesRegex(ValueError, r"EXTERNAL REGISTRY BOUNDARY COLLISION"):
                        validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)

            # Negative 3: maintained name collides with external upstream_path basename.
            m, e = base_docs()
            e["entries"][0]["skills"][0]["upstream_path"] = "skills/engineering/research"
            with self.assertRaisesRegex(ValueError, r"EXTERNAL REGISTRY BOUNDARY COLLISION.*upstream_basename"):
                validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)

            # Negative 4: maintained aliases[] collides with external skill name.
            m, e = base_docs()
            m["skills"][0]["aliases"] = ["tdd"]
            with self.assertRaisesRegex(ValueError, r"EXTERNAL REGISTRY BOUNDARY COLLISION.*'tdd'"):
                validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)

            # Negative 5: declared overlaps_with without explicit boundary_note -> FAIL; with boundary_note -> PASS.
            m, e = base_docs()
            m["skills"][0]["overlaps_with"] = ["tdd"]
            with self.assertRaisesRegex(ValueError, r"UNRESOLVED OVERLAP.*research <-> tdd"):
                validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)
            m["skills"][0]["boundary_note"] = "research handles primary-source evaluation; tdd handles test-first coding."
            validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)

            # Positive: explicit structural boundary_exemptions permits documented shared identifier.
            m, e = base_docs()
            m["skills"].append({
                "name": "red-green",
                "source": "maintained",
                "domain": "engineering",
                "invocation": "manual",
                "skill_path": "skills/red-green",
                "boundary_exemptions": ["red-green"],
            })
            validate_external_boundaries(empty_root, main_doc=m, ext_doc=e)


if __name__ == "__main__":
    unittest.main()
