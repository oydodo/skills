"""Tests for the optional, fail-open SessionStart and SubagentStart Hooks (POSIX runtime)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.build_plugins import copy_core

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / "core" / "hooks.json"
CORE = ROOT / "core" / "soul.md"


def command(event: str = "SessionStart") -> str:
    data = json.loads(HOOK.read_text(encoding="utf-8"))
    (group,) = data["hooks"][event]
    (handler,) = group["hooks"]
    if event == "SessionStart":
        assert group["matcher"] == "^(startup|resume|clear|compact|fork)$"
    elif event == "SubagentStart":
        assert "matcher" not in group
    else:
        raise AssertionError(f"Unexpected hook event: {event}")
    assert handler["type"] == "command" and handler["timeout"] == 3
    return handler["command"]


class CoreHookTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="oydodo=hook test ")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def run_hook(self, event: str = "SessionStart", **extra_env):
        env = dict(os.environ)
        env.pop("CLAUDE_PLUGIN_ROOT", None)
        env.pop("PLUGIN_ROOT", None)
        env.update(extra_env)
        return subprocess.run(
            ["/bin/sh", "-c", command(event)],
            input="{}", text=True, capture_output=True,
            cwd=self.root, env=env, timeout=5,
        )

    def install_core(self, content=None):
        path = self.root / "core" / "soul.md"
        path.parent.mkdir(exist_ok=True)
        path.write_text(CORE.read_text(encoding="utf-8") if content is None else content,
                        encoding="utf-8")
        return path

    def assert_silent_success(self, r):
        self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))

    def assert_subagent_json(self, r, expected_context: str):
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        parsed = json.loads(r.stdout)
        self.assertEqual(set(parsed.keys()), {"hookSpecificOutput"})
        hso = parsed["hookSpecificOutput"]
        self.assertEqual(set(hso.keys()), {"hookEventName", "additionalContext"})
        self.assertEqual(hso["hookEventName"], "SubagentStart")
        self.assertEqual(hso["additionalContext"], expected_context)

    def test_claude_root_loads_core(self):
        self.install_core()
        r = self.run_hook("SessionStart", CLAUDE_PLUGIN_ROOT=str(self.root))
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout, CORE.read_text(encoding="utf-8"))

    def test_codex_root_loads_core(self):
        self.install_core()
        r = self.run_hook("SessionStart", PLUGIN_ROOT=str(self.root))
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout, CORE.read_text(encoding="utf-8"))

    def test_missing_root_is_silent(self):
        self.assert_silent_success(self.run_hook("SessionStart"))

    def test_missing_file_is_silent(self):
        self.assert_silent_success(self.run_hook("SessionStart", PLUGIN_ROOT=str(self.root)))

    def test_empty_file_is_silent(self):
        self.install_core("")
        self.assert_silent_success(self.run_hook("SessionStart", PLUGIN_ROOT=str(self.root)))

    def test_directory_instead_of_file_is_silent(self):
        (self.root / "core" / "soul.md").mkdir(parents=True)
        self.assert_silent_success(self.run_hook("SessionStart", PLUGIN_ROOT=str(self.root)))

    def test_cat_failure_is_silent(self):
        self.install_core()
        shim = self.root / "bin"
        shim.mkdir()
        fake_cat = shim / "cat"
        fake_cat.write_text("#!/bin/sh\nexit 17\n", encoding="utf-8")
        fake_cat.chmod(0o755)
        self.assert_silent_success(self.run_hook("SessionStart", PLUGIN_ROOT=str(self.root), PATH=str(shim)))

    def test_subagent_claude_root_loads_core_json(self):
        self.install_core()
        r = self.run_hook("SubagentStart", CLAUDE_PLUGIN_ROOT=str(self.root))
        self.assert_subagent_json(r, CORE.read_text(encoding="utf-8").rstrip("\n"))

    def test_subagent_codex_root_loads_core_json(self):
        self.install_core()
        r = self.run_hook("SubagentStart", PLUGIN_ROOT=str(self.root))
        self.assert_subagent_json(r, CORE.read_text(encoding="utf-8").rstrip("\n"))

    def test_subagent_escapes_special_characters_and_control_bytes(self):
        payload = (
            'Line 1: "quoted" & \\backslash\\ and \\\\double\\\\\n'
            "Line 2:\ttab\r\n"
            "Line 3: %s %n $HOME `id` 'single' \b\f\n"
            "Line 4: a\x01\x07\x0b\x1fb 中文《矛盾论》—🚀\n"
        )
        expected = (
            'Line 1: "quoted" & \\backslash\\ and \\\\double\\\\\n'
            "Line 2:\ttab\r\n"
            "Line 3: %s %n $HOME `id` 'single' \b\f\n"
            "Line 4: ab 中文《矛盾论》—🚀"
        )
        self.install_core(payload)
        r = self.run_hook("SubagentStart", CLAUDE_PLUGIN_ROOT=str(self.root))
        self.assert_subagent_json(r, expected)

    def test_subagent_missing_root_is_silent(self):
        self.assert_silent_success(self.run_hook("SubagentStart"))

    def test_subagent_missing_file_is_silent(self):
        self.assert_silent_success(self.run_hook("SubagentStart", PLUGIN_ROOT=str(self.root)))

    def test_subagent_empty_and_blank_lines_file_is_silent(self):
        for content in ("", "\n\n\n"):
            with self.subTest(content=content):
                self.install_core(content)
                self.assert_silent_success(self.run_hook("SubagentStart", PLUGIN_ROOT=str(self.root)))

    def test_subagent_directory_instead_of_file_is_silent(self):
        (self.root / "core" / "soul.md").mkdir(parents=True)
        self.assert_silent_success(self.run_hook("SubagentStart", PLUGIN_ROOT=str(self.root)))

    def test_subagent_unreadable_file_is_silent(self):
        path = self.install_core()
        path.chmod(0o000)
        self.addCleanup(path.chmod, 0o644)
        self.assert_silent_success(self.run_hook("SubagentStart", PLUGIN_ROOT=str(self.root)))

    def test_subagent_awk_failure_and_missing_awk_are_silent(self):
        self.install_core()
        shim = self.root / "bin"
        shim.mkdir()
        # Missing awk in restricted PATH: must fail open without partial JSON.
        self.assert_silent_success(self.run_hook("SubagentStart", PLUGIN_ROOT=str(self.root), PATH=str(shim)))
        # Failing awk that emits partial output before exiting non-zero: must clear output and fail open.
        fake_awk = shim / "awk"
        fake_awk.write_text("#!/bin/sh\nprintf '{\"partial\":'\nexit 17\n", encoding="utf-8")
        fake_awk.chmod(0o755)
        self.assert_silent_success(self.run_hook("SubagentStart", PLUGIN_ROOT=str(self.root), PATH=str(shim)))

    def test_closed_stdout_pipe_exits_zero_silently(self):
        # Use a large payload as well as a pre-closed pipe fd to ensure both
        # immediate EPIPE/SIGPIPE and Popen early p.stdout.close() exit 0 silently.
        self.install_core(CORE.read_text(encoding="utf-8") * 40)
        env = dict(os.environ)
        env.pop("CLAUDE_PLUGIN_ROOT", None)
        env["PLUGIN_ROOT"] = str(self.root)
        for event in ("SessionStart", "SubagentStart"):
            with self.subTest(event=event, mode="broken_pipe_fd"):
                read_fd, write_fd = os.pipe()
                os.close(read_fd)
                try:
                    proc = subprocess.Popen(
                        ["/bin/sh", "-c", command(event)],
                        stdin=subprocess.DEVNULL,
                        stdout=write_fd,
                        stderr=subprocess.PIPE,
                        cwd=self.root,
                        env=env,
                        text=True,
                    )
                finally:
                    os.close(write_fd)
                _, stderr = proc.communicate(timeout=5)
                self.assertEqual((proc.returncode, stderr), (0, ""))

            with self.subTest(event=event, mode="popen_close_stdout"):
                proc = subprocess.Popen(
                    ["/bin/sh", "-c", command(event)],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    cwd=self.root,
                    env=env,
                    text=True,
                )
                assert proc.stdout is not None
                proc.stdout.close()
                stderr = proc.stderr.read() if proc.stderr is not None else ""
                if proc.stderr is not None:
                    proc.stderr.close()
                proc.wait(timeout=5)
                self.assertEqual((proc.returncode, stderr), (0, ""))

    def test_build_copy_core_rejects_invalid_utf8_and_nul_bytes(self):
        base_bytes = CORE.read_bytes()
        for label, bad_bytes, expected_msg in (
            ("nul_byte", base_bytes + b"\x00", "NUL"),
            ("invalid_utf8", base_bytes + b"\xff\xfe", "UTF-8"),
        ):
            with self.subTest(case=label):
                fake_root = self.root / f"repo-{label}"
                (fake_root / "core").mkdir(parents=True)
                (fake_root / "core" / "soul.md").write_bytes(bad_bytes)
                (fake_root / "core" / "hooks.json").write_bytes(HOOK.read_bytes())
                stage = self.root / f"stage-{label}"
                with self.assertRaisesRegex(ValueError, expected_msg):
                    copy_core(stage, root=fake_root)

    def test_core_pointers_and_payload_budget(self):
        text = CORE.read_text(encoding="utf-8")
        self.assertIn("docs/soul/README.md", text)
        self.assertIn("github.com/oydodo/skills/blob/main/docs/soul/README.md", text)
        for skill in ("independent-judgment", "crux-first-reasoning"):
            self.assertIn(f"skills/{skill}/SKILL.md", text)
            self.assertIn(f"github.com/oydodo/skills/blob/main/skills/{skill}/SKILL.md", text)
        self.assertNotIn("](../", text)
        self.assertLessEqual(len(text.encode("utf-8")), 7000)

    def test_bundled_assets_match_sources(self):
        bundle = ROOT / "plugins" / "oydodo-skills"
        self.assertFalse((ROOT / "core" / "always-on.md").exists())
        self.assertFalse((bundle / "core" / "always-on.md").exists())
        self.assertEqual((bundle / "core" / "soul.md").read_bytes(),
                         CORE.read_bytes())
        self.assertEqual((ROOT / ".agents" / "SOUL.md").read_bytes(),
                         CORE.read_bytes())
        self.assertEqual((bundle / "hooks" / "hooks.json").read_bytes(),
                         HOOK.read_bytes())
        self.assertEqual((bundle / "CHANGELOG.md").read_bytes(),
                         (ROOT / "CHANGELOG.md").read_bytes())

    def test_versioned_changelog_matches_plugin_manifest(self):
        notes = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        bundle = ROOT / "plugins" / "oydodo-skills"
        current = json.loads((bundle / "plugin.json").read_text(encoding="utf-8"))["version"]
        versions = [line for line in notes.splitlines() if line.startswith("## [")]
        self.assertTrue(versions and versions[0].startswith(f"## [{current}] - "))
        self.assertTrue((ROOT / "AGENTS.md").is_file())


if __name__ == "__main__":
    unittest.main()
