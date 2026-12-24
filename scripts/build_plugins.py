#!/usr/bin/env python3
"""Build both platform plugins from the single curated Skill registry.

Source of truth: registry/skills.yaml + skills/ + core/{soul.md,hooks.json} + CHANGELOG.md (+ any pinned upstream submodules).
Generated outputs: plugins/oydodo-skills/{skills,core,hooks,SOURCES.md,CHANGELOG.md} (plus licenses/ if third-party skills exist)
                   and .agents/{skills,SOUL.md,SOURCES.md,CHANGELOG.md} (plus licenses/ if third-party skills exist).
Only generated contents change; platform-specific manifests keep their identities.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import yaml

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "plugins" / "oydodo-skills"
PORTABLE = ROOT / ".agents"
MANIFESTS = ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json")
GENERATED_DIRS = ("skills", "licenses", "core", "hooks")
GENERATED_FILES = ("SOURCES.md", "CHANGELOG.md")
PORTABLE_DIRS = ("skills", "licenses")
PORTABLE_FILES = ("SOUL.md", "SOURCES.md", "CHANGELOG.md")
PORTABLE_SOURCES = {
    "SOUL.md": "core/soul.md",
    "SOURCES.md": "SOURCES.md",
    "CHANGELOG.md": "CHANGELOG.md",
}
PACKAGED_RELEASE_PATHS = (
    "plugins/oydodo-skills/skills",
    "plugins/oydodo-skills/licenses",
    "plugins/oydodo-skills/core",
    "plugins/oydodo-skills/hooks",
    "plugins/oydodo-skills/SOURCES.md",
    "plugins/oydodo-skills/README.md",
    "plugins/oydodo-skills/plugin.json",
    "plugins/oydodo-skills/.codex-plugin/plugin.json",
    "plugins/oydodo-skills/.claude-plugin/plugin.json",
    ".agents/skills",
    ".agents/licenses",
    ".agents/SOUL.md",
    ".agents/SOURCES.md",
)
MAX_SIZE = 25 * 1024 * 1024
VALID_INVOCATIONS = frozenset({"auto", "manual"})
VALID_DOMAINS = frozenset({
    "cognition",
    "investigation",
    "engineering",
    "writing",
    "presentation",
    "agent-ops",
})
FORBIDDEN_LEGACY_KEYS = frozenset({"category", "capability_layer"})
_UNSET = object()


def _positive_int(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{label} must be a positive integer, got: {value!r}")
    return value


def _string_list(value: object, label: str) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
        raise ValueError(f"{label} must be a list of non-empty strings, got: {value!r}")
    return [v.strip() for v in value]


def catalog(root: Path = ROOT) -> tuple[dict, list[dict]]:
    data = yaml.safe_load((root / "registry" / "skills.yaml").read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("registry/skills.yaml must be a YAML mapping")
    budget = data.get("auto_budget")
    if not isinstance(budget, dict):
        raise ValueError("registry/skills.yaml must declare auto_budget mapping")
    _positive_int(budget.get("max_auto_skills"), "auto_budget.max_auto_skills")
    _positive_int(budget.get("max_auto_description_chars"), "auto_budget.max_auto_description_chars")
    entries = data.get("skills")
    if not isinstance(entries, list) or not entries:
        raise ValueError("Skill registry must contain distinct named entries")
    names = [entry["name"] for entry in entries]
    if len(names) != len(set(names)):
        raise ValueError("Skill registry must contain distinct named entries")
    upstreams = data.get("upstreams") or {}
    for item in entries:
        name = item["name"]
        if not re.fullmatch(r"[a-z][a-z0-9-]*", name):
            raise ValueError(f"Invalid skill name: {name}")
        legacy_present = sorted(FORBIDDEN_LEGACY_KEYS & set(item))
        if legacy_present:
            raise ValueError(
                f"Skill {name} uses removed legacy classification field(s): {legacy_present}; "
                "use single orthogonal domain + invocation instead"
            )
        if item.get("domain") not in VALID_DOMAINS:
            raise ValueError(
                f"Skill {name} has invalid domain {item.get('domain')!r}; "
                f"expected one of {sorted(VALID_DOMAINS)}"
            )
        if item.get("invocation") not in VALID_INVOCATIONS:
            raise ValueError(
                f"Skill {name} has invalid invocation {item.get('invocation')!r}; "
                f"expected one of {sorted(VALID_INVOCATIONS)}"
            )
        if "aliases" in item:
            for alias in _string_list(item["aliases"], f"{name}.aliases"):
                if not re.fullmatch(r"[a-z][a-z0-9-]*", alias):
                    raise ValueError(f"Invalid alias for {name}: {alias!r}")
        if "source_name" in item:
            sn = item["source_name"]
            if not isinstance(sn, str) or not sn.strip() or not re.fullmatch(r"[a-z][a-z0-9-]*", sn):
                raise ValueError(f"Invalid source_name for {name}: {sn!r}")
        if item["source"] != "maintained" and item["source"] not in upstreams:
            raise ValueError(f"Unrecognized source for {name}")
    return data, entries


def parse_skill_frontmatter(raw: bytes | str, name: str) -> tuple[dict, str]:
    value = raw.decode("utf-8") if isinstance(raw, bytes) else raw
    match = re.match(r"\A---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*\r?\n", value)
    if not match:
        raise ValueError(f"Missing YAML frontmatter: {name}")
    header = yaml.safe_load(match.group(1))
    if not isinstance(header, dict):
        raise ValueError(f"Invalid YAML frontmatter mapping: {name}")
    return header, value[match.end():]


def validate_auto_budget(root: Path = ROOT, *, data: dict | None = None) -> dict:
    """Enforce physical always-on auto skill count and folded description char caps."""
    if data is None:
        data, entries = catalog(root)
    else:
        entries = data["skills"]
    budget = data["auto_budget"]
    max_skills = _positive_int(budget.get("max_auto_skills"), "auto_budget.max_auto_skills")
    max_chars = _positive_int(
        budget.get("max_auto_description_chars"),
        "auto_budget.max_auto_description_chars",
    )
    per_skill: dict[str, int] = {}
    for entry in entries:
        if entry["invocation"] != "auto":
            continue
        name = entry["name"]
        skill_md = root / entry["skill_path"] / "SKILL.md"
        header, _ = parse_skill_frontmatter(skill_md.read_bytes(), name)
        description = entry.get("description_override") or header.get("description")
        if not isinstance(description, str) or not description.strip():
            raise ValueError(f"Skill {name} has no description")
        per_skill[name] = len(description)

    auto_count = len(per_skill)
    total_chars = sum(per_skill.values())
    violations = []
    if auto_count > max_skills:
        violations.append(
            f"auto skill count {auto_count} exceeds max_auto_skills {max_skills} (+{auto_count - max_skills})"
        )
    if total_chars > max_chars:
        violations.append(
            f"auto description chars {total_chars} exceeds max_auto_description_chars {max_chars} (+{total_chars - max_chars})"
        )
    if violations:
        breakdown = ", ".join(f"{k}={v}c" for k, v in sorted(per_skill.items(), key=lambda kv: (-kv[1], kv[0])))
        raise ValueError(
            "AUTO CONTEXT BUDGET EXCEEDED: "
            + "; ".join(violations)
            + f". Breakdown ({auto_count} auto skills): {breakdown}"
        )
    return {
        "auto_count": auto_count,
        "max_auto_skills": max_skills,
        "total_auto_chars": total_chars,
        "max_auto_description_chars": max_chars,
        "per_skill": per_skill,
    }


def _check_skill_invocation_pair(skill_dir: Path, name: str, invocation: str, *, require_openai_yaml: bool) -> None:
    expected_manual = invocation == "manual"
    skill_md = skill_dir / "SKILL.md"
    header, _ = parse_skill_frontmatter(skill_md.read_bytes(), name)
    raw_dmi = header.get("disable-model-invocation", False)
    if not isinstance(raw_dmi, bool):
        raise ValueError(f"{skill_md}: invalid disable-model-invocation={raw_dmi!r} for {name}")
    if expected_manual and raw_dmi is not True:
        raise ValueError(
            f"INVOCATION DRIFT ({name}): registry invocation='manual' requires "
            f"disable-model-invocation: true in {skill_md}"
        )
    if not expected_manual and raw_dmi is True:
        raise ValueError(
            f"INVOCATION DRIFT ({name}): registry invocation='auto' forbids "
            f"disable-model-invocation: true in {skill_md}"
        )

    meta_path = skill_dir / "agents" / "openai.yaml"
    if not meta_path.is_file():
        if require_openai_yaml:
            raise ValueError(f"Missing OpenAI metadata for {name}: {meta_path}")
        return
    meta = yaml.safe_load(meta_path.read_text(encoding="utf-8"))
    if not isinstance(meta, dict):
        raise ValueError(f"Invalid OpenAI metadata for {name}: {meta_path}")
    if "policy" in meta:
        policy = meta["policy"]
        if not isinstance(policy, dict):
            raise ValueError(
                f"{meta_path}: invalid policy={policy!r} for {name}; expected mapping"
            )
        if "allow_implicit_invocation" in policy:
            allow_implicit = policy["allow_implicit_invocation"]
            if not isinstance(allow_implicit, bool):
                raise ValueError(
                    f"{meta_path}: invalid policy.allow_implicit_invocation={allow_implicit!r} "
                    f"for {name}; expected boolean"
                )
        else:
            allow_implicit = None
    else:
        allow_implicit = None
    if expected_manual and allow_implicit is not False:
        raise ValueError(
            f"INVOCATION DRIFT ({name}): registry invocation='manual' requires "
            f"policy.allow_implicit_invocation: false in {meta_path}"
        )
    if not expected_manual and allow_implicit is False:
        raise ValueError(
            f"INVOCATION DRIFT ({name}): registry invocation='auto' forbids "
            f"policy.allow_implicit_invocation: false in {meta_path}"
        )


def validate_invocation_policy(
    root: Path = ROOT,
    *,
    entries: list[dict] | None = None,
    check_mirrors: bool = False,
    mirror_dirs: tuple[Path, ...] | None = None,
) -> None:
    """Enforce single-source invocation consistency from registry/skills.yaml across sources and mirrors."""
    if entries is None:
        _, entries = catalog(root)
    targets = mirror_dirs or (root / ".agents" / "skills", root / "plugins" / "oydodo-skills" / "skills")
    for entry in entries:
        name = entry["name"]
        invocation = entry["invocation"]
        source_dir = root / entry["skill_path"]
        _check_skill_invocation_pair(
            source_dir,
            name,
            invocation,
            require_openai_yaml=(entry["source"] == "maintained"),
        )
        if check_mirrors:
            for mirror_root in targets:
                _check_skill_invocation_pair(
                    mirror_root / name,
                    name,
                    invocation,
                    require_openai_yaml=True,
                )


def _check_declared_overlaps(
    entries: list[dict],
    other_ids: set[str],
    label: str,
    other_label: str,
) -> None:
    for item in entries:
        item_id = item.get("name") or item.get("id") or "<unknown>"
        overlaps = item.get("overlaps_with")
        if overlaps is None:
            continue
        targets = _string_list(overlaps, f"{label}:{item_id}.overlaps_with")
        boundary = item.get("boundary_note") or item.get("boundary_exemption")
        has_boundary = isinstance(boundary, str) and bool(boundary.strip())
        for target in targets:
            if target not in other_ids:
                raise ValueError(
                    f"UNKNOWN OVERLAP TARGET ({label}:{item_id} -> {target!r}): "
                    f"not found in {other_label}"
                )
            if not has_boundary:
                raise ValueError(
                    f"UNRESOLVED OVERLAP ({label}:{item_id} <-> {target}): "
                    "declare explicit non-empty boundary_note or boundary_exemption"
                )


def validate_external_boundaries(
    root: Path = ROOT,
    *,
    main_doc: dict | None = None,
    ext_doc: dict | None = None,
    check_mirrors: bool = True,
    mirror_dirs: tuple[Path, ...] | None = None,
) -> None:
    """Enforce structural name/alias/upstream-basename disjointness and explicit overlap boundaries."""
    if main_doc is None:
        main_doc, _ = catalog(root)
    if ext_doc is None:
        ext_path = root / "registry" / "external.yaml"
        if not ext_path.is_file():
            raise ValueError(f"Missing external registry manifest: {ext_path}")
        ext_doc = yaml.safe_load(ext_path.read_text(encoding="utf-8"))
    if not isinstance(ext_doc, dict):
        raise ValueError("registry/external.yaml must be a YAML mapping")

    main_entries = main_doc["skills"]
    main_ids: dict[str, tuple[str, str]] = {}
    main_exemptions: dict[str, set[str]] = {}
    for item in main_entries:
        name = item["name"]
        exempt = set(_string_list(item.get("boundary_exemptions"), f"skills.yaml:{name}.boundary_exemptions"))
        main_exemptions[name] = exempt
        candidates = [(name, "name")]
        if item.get("source_name"):
            candidates.append((item["source_name"], "source_name"))
        for alias in _string_list(item.get("aliases"), f"skills.yaml:{name}.aliases"):
            candidates.append((alias, "alias"))
        for ident, kind in candidates:
            if ident in main_ids and main_ids[ident][0] != name:
                raise ValueError(
                    f"INTERNAL COLLISION in registry/skills.yaml: {ident!r} claimed by "
                    f"{main_ids[ident][0]} ({main_ids[ident][1]}) and {name} ({kind})"
                )
            main_ids[ident] = (name, kind)

    ext_ids: dict[str, tuple[str, str]] = {}
    ext_skill_and_alias_names: set[str] = set()
    ext_exemptions: dict[str, set[str]] = {}
    for entry in ext_doc.get("entries") or []:
        eid = entry["id"]
        entry_exempt = set(_string_list(entry.get("boundary_exemptions"), f"external.yaml:{eid}.boundary_exemptions"))
        ext_exemptions.setdefault(eid, set()).update(entry_exempt)
        entry_candidates: list[tuple[str, str, str]] = [(eid, eid, "entry.id")]
        for alias in _string_list(entry.get("aliases"), f"external.yaml:{eid}.aliases"):
            entry_candidates.append((alias, eid, "entry.alias"))
            ext_skill_and_alias_names.add(alias)
        for skill in entry.get("skills") or []:
            sname = skill["name"]
            skill_exempt = set(_string_list(skill.get("boundary_exemptions"), f"external.yaml:{sname}.boundary_exemptions"))
            ext_exemptions.setdefault(sname, set()).update(entry_exempt | skill_exempt)
            ext_skill_and_alias_names.add(sname)
            entry_candidates.append((sname, sname, "skill.name"))
            if skill.get("legacy_alias"):
                la = skill["legacy_alias"]
                if not isinstance(la, str) or not la.strip():
                    raise ValueError(f"Invalid legacy_alias for external skill {sname}: {la!r}")
                ext_skill_and_alias_names.add(la.strip())
                entry_candidates.append((la.strip(), sname, "skill.legacy_alias"))
            for alias in _string_list(skill.get("aliases"), f"external.yaml:{sname}.aliases"):
                ext_skill_and_alias_names.add(alias)
                entry_candidates.append((alias, sname, "skill.alias"))
            upath = skill.get("upstream_path")
            if isinstance(upath, str) and upath.strip() and upath.strip() != ".":
                base = Path(upath.strip()).name
                if base and base != sname:
                    entry_candidates.append((base, sname, "skill.upstream_basename"))

        for ident, owner, kind in entry_candidates:
            if ident in ext_ids:
                prev_owner, prev_kind = ext_ids[ident]
                same_single_entry = (
                    (kind == "entry.id" and prev_owner == eid)
                    or (prev_kind == "entry.id" and owner == eid)
                )
                if not same_single_entry and prev_owner != owner:
                    raise ValueError(
                        f"INTERNAL COLLISION in registry/external.yaml: {ident!r} claimed by "
                        f"{prev_owner} ({prev_kind}) and {owner} ({kind})"
                    )
            ext_ids[ident] = (owner, kind)

    for ref in ext_doc.get("references") or []:
        rid = ref["id"]
        ref_exempt = set(_string_list(ref.get("boundary_exemptions"), f"external.yaml:ref:{rid}.boundary_exemptions"))
        ext_exemptions.setdefault(rid, set()).update(ref_exempt)
        for ident, kind in [(rid, "reference.id"), *((a, "reference.alias") for a in _string_list(ref.get("aliases"), f"external.yaml:ref:{rid}.aliases"))]:
            if ident in ext_ids and ext_ids[ident][0] != rid:
                raise ValueError(
                    f"INTERNAL COLLISION in registry/external.yaml: {ident!r} claimed by "
                    f"{ext_ids[ident][0]} ({ext_ids[ident][1]}) and reference {rid} ({kind})"
                )
            ext_ids[ident] = (rid, kind)

    def _is_exempt(ident: str, main_owner: str | None, ext_owner: str | None) -> bool:
        return (
            (main_owner is not None and ident in main_exemptions.get(main_owner, set()))
            or (ext_owner is not None and ident in ext_exemptions.get(ext_owner, set()))
        )

    collisions = sorted(set(main_ids) & set(ext_ids))
    unexempted = []
    for ident in collisions:
        main_owner, main_kind = main_ids[ident]
        ext_owner, ext_kind = ext_ids[ident]
        if _is_exempt(ident, main_owner, ext_owner):
            continue
        unexempted.append(f"{ident!r} (skills.yaml {main_owner}:{main_kind} <-> external.yaml {ext_owner}:{ext_kind})")
    if unexempted:
        raise ValueError("EXTERNAL REGISTRY BOUNDARY COLLISION: " + "; ".join(unexempted))

    _check_declared_overlaps(
        main_entries,
        set(ext_ids),
        "skills.yaml",
        "registry/external.yaml (entries, skills, aliases, and references)",
    )
    ext_overlap_items = []
    for entry in ext_doc.get("entries") or []:
        ext_overlap_items.append(entry)
        ext_overlap_items.extend(entry.get("skills") or [])
    ext_overlap_items.extend(ext_doc.get("references") or [])
    _check_declared_overlaps(
        ext_overlap_items,
        set(main_ids),
        "external.yaml",
        "registry/skills.yaml (skills, source_name, and aliases)",
    )

    if check_mirrors:
        targets = mirror_dirs or (root / ".agents" / "skills", root / "plugins" / "oydodo-skills" / "skills")
        for mirror in targets:
            if not mirror.is_dir():
                continue
            installed = {p.parent.name for p in mirror.glob("*/SKILL.md")}
            leaked = []
            for name in sorted(installed & ext_skill_and_alias_names):
                main_owner = main_ids[name][0] if name in main_ids else None
                ext_owner = ext_ids[name][0] if name in ext_ids else None
                if main_owner is not None and _is_exempt(name, main_owner, ext_owner):
                    continue
                leaked.append(name)
            if leaked:
                raise ValueError(f"EXTERNAL SKILL LEAKED INTO MIRROR {mirror}: {leaked}")


def source_modules(root: Path | None = None) -> list[str]:
    data, entries = catalog(ROOT if root is None else root)
    return sorted({data["upstreams"][e["source"]]["module_path"]
                   for e in entries if e["source"] != "maintained"})


def run_git(*args: str, at: Path = ROOT) -> str:
    return subprocess.check_output(["git", "-C", str(at), *args],
                                   text=True, stderr=subprocess.PIPE).strip()


def pinned_commit(module_path: str) -> str:
    row = run_git("ls-tree", "HEAD", "--", module_path)
    if not row or "\t" not in row:
        raise ValueError(f"Not a pinned Git submodule: {module_path}")
    parts = row.split("\t", 1)[0].split()
    if len(parts) != 3 or parts[:2] != ["160000", "commit"]:
        raise ValueError(f"Not a submodule gitlink: {module_path}")
    path = ROOT / module_path
    if not (path / ".git").exists() and not (path / ".git").is_file():
        raise ValueError(f"Initialize pinned submodule first: {module_path}")
    installed = run_git("rev-parse", "HEAD", at=path)
    if installed != parts[2]:
        raise ValueError(f"Submodule {module_path} checked out at {installed}, "
                         f"but repository pins {parts[2]}")
    return installed


def files_under(source: Path, *, include_license: bool = False):
    if not source.is_dir() or source.is_symlink():
        raise ValueError(f"Missing or unsafe Skill source: {source}")
    # A Skill is a directory inside one plugin; an upstream's own plugin
    # manifests stay behind so the bundle holds exactly one plugin.
    ignored = {".git", ".github", ".gitignore", ".DS_Store",
               "__pycache__", "node_modules", ".pytest_cache", ".venv",
               ".claude-plugin", ".codex-plugin"}
    for path in sorted(source.rglob("*")):
        rel = path.relative_to(source)
        if any(part in ignored for part in rel.parts):
            continue
        if path.is_symlink():
            raise ValueError(f"Symlink in Skill source: {path}")
        if path.is_file() and (include_license or path.name not in {"LICENSE", "LICENSE.md"}):
            yield path, rel


def normalized_skill(
    original: bytes,
    name: str,
    description_override: str | None,
    source_name: str | object = _UNSET,
) -> bytes:
    header, body = parse_skill_frontmatter(original, name)
    if source_name is _UNSET:
        expected_source_name = name
    else:
        if not isinstance(source_name, str) or not source_name.strip():
            raise ValueError(f"Invalid source_name for {name}: {source_name!r}")
        expected_source_name = source_name
    if header.get("name") != expected_source_name:
        raise ValueError(f"Source SKILL.md name mismatch: {name}")
    description = description_override or header.get("description")
    if not isinstance(description, str) or not description.strip():
        raise ValueError(f"Skill {name} has no description")
    # Keep original body; preserve Claude user-only metadata when supplied.
    # Codex reads the equivalent invocation policy from agents/openai.yaml.
    manual = header.get("disable-model-invocation", False)
    if not isinstance(manual, bool):
        raise ValueError(f"Skill {name} has invalid disable-model-invocation")
    front = "---\nname: " + name + "\ndescription: " + json.dumps(
        description, ensure_ascii=False) + "\n"
    if manual:
        front += "disable-model-invocation: true\n"
    front += "---\n"
    return (front + body).encode("utf-8")

def rewrite_renamed_support_file(content: bytes, relfile: Path, source_name: str, name: str) -> bytes:
    """Rewrite skill install paths and skill-name advisories in packaged README.md and hooks/*.sh."""
    posix = relfile.as_posix()
    is_readme = posix == "README.md"
    is_hook_sh = len(relfile.parts) == 2 and relfile.parts[0] == "hooks" and relfile.suffix == ".sh"
    if not (is_readme or is_hook_sh):
        return content
    text = content.decode("utf-8")
    if is_readme:
        text = re.sub(rf"\A# {re.escape(source_name)}(?=\r?\n|$)", f"# {name}", text)
    text = text.replace(f"/skills/{source_name}", f"/skills/{name}")
    text = text.replace(f"the {source_name} skill", f"the {name} skill")
    text = text.replace(f'msg="{source_name}:', f'msg="{name}:')
    return text.encode("utf-8")


def copy_core(stage: Path, *, root: Path = ROOT) -> None:
    """Package one canonical Soul plus its fail-open SessionStart and SubagentStart hooks."""
    rules = root / "core" / "soul.md"
    hooks = root / "core" / "hooks.json"
    if any(not p.is_file() or p.is_symlink() for p in (rules, hooks)):
        raise ValueError("Missing or unsafe core/soul.md or core/hooks.json")
    raw = rules.read_bytes()
    if b"\x00" in raw:
        raise ValueError("Always-on soul must not contain NUL bytes")
    try:
        content = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("Always-on soul must be valid UTF-8") from exc
    for pointer in (
        "docs/soul/README.md",
        "skills/independent-judgment/SKILL.md",
        "skills/crux-first-reasoning/SKILL.md",
    ):
        if pointer not in content:
            raise ValueError(f"Always-on soul is missing reference: {pointer}")
    payload = json.loads(hooks.read_text(encoding="utf-8"))
    for event in ("SessionStart", "SubagentStart"):
        groups = payload.get("hooks", {}).get(event, [])
        if len(groups) != 1 or len(groups[0].get("hooks", [])) != 1:
            raise ValueError(f"Expected one fail-open {event} command hook")
        handler = groups[0]["hooks"][0]
        command = handler.get("command")
        if (handler.get("type") != "command" or not isinstance(command, str)
                or "core/soul.md" not in command or "exit 0" not in command):
            raise ValueError(f"Core {event} Hook must read the packaged soul and fail open")
        if event == "SubagentStart" and (
            "hookSpecificOutput" not in command or "additionalContext" not in command
        ):
            raise ValueError("SubagentStart Hook must emit hookSpecificOutput.additionalContext JSON")
    for source, relative in ((rules, "core/soul.md"), (hooks, "hooks/hooks.json")):
        dest = stage / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)


def make_tree(stage: Path) -> list[str]:
    data, entries = catalog(ROOT)
    pins = {module: pinned_commit(module) for module in source_modules(ROOT)}
    copy_core(stage, root=ROOT)
    history = ROOT / "CHANGELOG.md"
    if not history.is_file() or history.is_symlink():
        raise ValueError("Missing or unsafe canonical CHANGELOG.md")
    shutil.copy2(history, stage / "CHANGELOG.md")
    origin = []
    for entry in entries:
        name = entry["name"]
        rel = Path(entry["skill_path"])
        if rel.is_absolute() or ".." in rel.parts:
            raise ValueError(f"Unsafe source path: {rel}")
        source = ROOT / rel
        if entry["source"] != "maintained":
            module = Path(data["upstreams"][entry["source"]]["module_path"])
            if not source.is_relative_to(ROOT / module):
                raise ValueError(f"Skill {name} is outside its declared submodule")
        destination = stage / "skills" / name
        has_source_name = "source_name" in entry
        source_name = entry["source_name"] if has_source_name else None
        if has_source_name and (not isinstance(source_name, str) or not source_name.strip()):
            raise ValueError(f"Invalid source_name for {name}: {source_name!r}")
        count = 0
        for item, relfile in files_under(source, include_license=(entry["source"] == "maintained")):
            dest = destination / relfile
            dest.parent.mkdir(parents=True, exist_ok=True)
            content = item.read_bytes()
            if relfile.as_posix() == "SKILL.md":
                kwargs = {"source_name": source_name} if has_source_name else {}
                content = normalized_skill(
                    content,
                    name,
                    entry.get("description_override"),
                    **kwargs,
                )
            elif has_source_name and source_name != name:
                content = rewrite_renamed_support_file(content, relfile, source_name, name)
            dest.write_bytes(content)
            count += 1
        if not (destination / "SKILL.md").is_file():
            raise ValueError(f"Skill has no SKILL.md: {name}")
        if not (destination / "agents" / "openai.yaml").is_file():
            metadata = {"interface": {
                "display_name": name.replace("-", " ").title(),
                "short_description": " ".join(
                    (entry.get("description_override") or name.replace("-", " ")).split())[:110]
            }}
            dest = destination / "agents" / "openai.yaml"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(yaml.safe_dump(metadata, allow_unicode=True,
                                           sort_keys=False), encoding="utf-8")
        # Align Claude explicit-only flag and Codex invocation policy.
        skill_text = (destination / "SKILL.md").read_text(encoding="utf-8")
        skill_match = re.match(r"\A---[ \t]*\n([\s\S]*?)\n---[ \t]*\n", skill_text)
        if not skill_match:
            raise ValueError(f"Missing generated frontmatter: {name}")
        skill_header = yaml.safe_load(skill_match.group(1))
        if skill_header.get("disable-model-invocation", False):
            meta_path = destination / "agents" / "openai.yaml"
            meta = yaml.safe_load(meta_path.read_text(encoding="utf-8"))
            if not isinstance(meta, dict):
                raise ValueError(f"Invalid OpenAI metadata for {name}")
            policy = meta.setdefault("policy", {})
            if not isinstance(policy, dict):
                raise ValueError(f"Invalid invocation policy for {name}")
            if policy.get("allow_implicit_invocation") is not False:
                policy["allow_implicit_invocation"] = False
                meta_path.write_text(yaml.safe_dump(
                    meta, allow_unicode=True, sort_keys=False), encoding="utf-8")
        if entry["source"] == "maintained":
            url = "https://github.com/oydodo/skills"
            pin = "maintained in this repository"
        else:
            u = data["upstreams"][entry["source"]]
            url = u["url"].removesuffix(".git")
            pin = pins[u["module_path"]]
            license_file = ROOT / u["module_path"] / "LICENSE"
            if not license_file.is_file() or license_file.is_symlink():
                raise ValueError(f"Upstream license missing for {name}")
            out = stage / "licenses" / f"{name}-LICENSE"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(license_file.read_bytes())
        parts = []
        if entry.get("source_name") and entry["source_name"] != name:
            parts.append(f"Renamed from upstream {entry['source_name']}")
        if entry.get("description_override"):
            parts.append("curated trigger description" if parts else "Curated trigger description")
        parts.append("body unmodified" if parts else "Body unmodified")
        note = "; ".join(parts)
        origin.append(f"| {name} | [{entry['source']}]({url}) | {pin} | {note} |")
    has_third_party = any(entry["source"] != "maintained" for entry in entries)
    license_note = (
        "Third-party licenses are included under licenses/. "
        if has_third_party
        else "All bundled skills are maintained in this repository (per-skill upstream notices, if any, stay inside each skill directory). "
    )
    provenance = (
        "# Source provenance (generated)\n\n"
        "DO NOT edit here. Edit registry/skills.yaml, maintained skills, or any pinned "
        "submodule commits; the publish workflow regenerates this file.\n\n"
        "| Skill | Source | Pinned source | Packaging note |\n"
        "| --- | --- | --- | --- |\n"
        + "\n".join(origin)
        + "\n\n"
        + license_note
        + "No MCP servers are installed. Optional fail-open SessionStart and SubagentStart hooks "
        "load the core principles on supported local Agent runtimes.\n"
    )
    (stage / "SOURCES.md").write_text(provenance, encoding="utf-8")
    return [e["name"] for e in entries]


def signature(folder: Path, dirs=GENERATED_DIRS, files=GENERATED_FILES) -> dict[str, str]:
    """Hash all generated files under the managed directories and files."""
    result = {}
    for part in (*dirs, *files):
        path = folder / part
        if path.is_file():
            result[part] = hashlib.sha256(path.read_bytes()).hexdigest()
        elif path.is_dir():
            for child in path.rglob("*"):
                if child.is_file():
                    key = child.relative_to(folder).as_posix()
                    result[key] = hashlib.sha256(child.read_bytes()).hexdigest()
    return result


def portable_sig(folder: Path, *, from_bundle: bool = False) -> dict[str, str]:
    result = {}
    for name in PORTABLE_DIRS:
        result.update(signature(folder, (name,), ()))
    for dest, src in PORTABLE_SOURCES.items():
        path = folder / (src if from_bundle else dest)
        if path.is_file():
            result[dest] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def parse_semver(version: str) -> tuple[int, int, int]:
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"Expected stable X.Y.Z plugin version, got: {version!r}")
    major, minor, patch = (int(part) for part in version.split("."))
    return major, minor, patch


def next_patch(version: str) -> str:
    major, minor, patch = parse_semver(version)
    return f"{major}.{minor}.{patch + 1}"


def versions(root: Path = ROOT) -> tuple[str, list[tuple[Path, dict]]]:
    bundle = root / "plugins" / "oydodo-skills"
    manifests = []
    for name in MANIFESTS:
        path = bundle / name
        info = json.loads(path.read_text(encoding="utf-8"))
        if info.get("name") != "oydodo-skills":
            raise ValueError(f"Wrong plugin identity in {path}")
        manifests.append((path, info))
    found = {info["version"] for _, info in manifests}
    if len(found) != 1:
        raise ValueError(f"Plugin manifest versions disagree: {found}")
    version = found.pop()
    parse_semver(version)
    return version, manifests


def release_notes_for(version: str, *, root: Path = ROOT) -> str:
    """Return the exact versioned notes for GitHub Releases and handoff."""
    history = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    first = re.search(
        rf"(?m)^## \[{re.escape(version)}\] - [0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}}\s*$",
        history,
    )
    if first is None:
        raise ValueError(f"No CHANGELOG.md notes for release v{version}")
    next_release = re.search(
        r"(?m)^## \[[0-9]+\.[0-9]+\.[0-9]+\] - ",
        history[first.end():],
    )
    end = first.end() + next_release.start() if next_release else len(history)
    return history[first.start():end].strip() + "\n"


def packaged_content_changed(base_ref: str, *, root: Path = ROOT) -> bool:
    """Return True if any packaged release path differs from base_ref or has untracked files."""
    diff = subprocess.run(
        ["git", "-C", str(root), "diff", "--quiet", base_ref, "--", *PACKAGED_RELEASE_PATHS],
        capture_output=True,
        text=True,
    )
    if diff.returncode == 1:
        return True
    if diff.returncode != 0:
        raise ValueError(f"git diff against {base_ref} failed: {diff.stderr.strip()}")
    untracked = run_git(
        "ls-files", "--others", "--exclude-standard", "--", *PACKAGED_RELEASE_PATHS,
        at=root,
    )
    return bool(untracked)


def check_release_bump(base_ref: str, *, root: Path = ROOT) -> None:
    """Fail if packaged content changed vs base_ref without bumping to next_patch(base_version) and CHANGELOG."""
    head_version, _ = versions(root)
    if not packaged_content_changed(base_ref, root=root):
        print(f"OK: no packaged content changes vs {base_ref}; version v{head_version} unchanged")
        return
    base_manifest = json.loads(run_git("show", f"{base_ref}:plugins/oydodo-skills/plugin.json", at=root))
    base_version = base_manifest["version"]
    expected_version = next_patch(base_version)
    if head_version != expected_version:
        raise SystemExit(
            f"RELEASE VERSION MUST BE NEXT PATCH: packaged content changed vs {base_ref}, "
            f"expected v{expected_version} (from v{base_version}), got v{head_version}"
        )
    release_notes_for(head_version, root=root)
    print(f"OK: packaged content changed vs {base_ref}; version bumped v{base_version} -> v{head_version} with CHANGELOG")


def sync(check: bool) -> None:
    old_version, manifests = versions(ROOT)
    budget = validate_auto_budget(ROOT)
    validate_invocation_policy(ROOT, check_mirrors=False)
    validate_external_boundaries(ROOT, check_mirrors=False)
    mirror_dirs = (PORTABLE / "skills", BUNDLE / "skills")
    with tempfile.TemporaryDirectory(prefix="oydodo-build-") as temp:
        staging = Path(temp)
        names = make_tree(staging)
        size = sum(p.stat().st_size for p in staging.rglob("*") if p.is_file())
        if size > MAX_SIZE:
            raise ValueError(f"Skill content exceeds 25MB: {size}")
        before, after = signature(BUNDLE), signature(staging)
        # Diff the full on-disk inventory inside .agents/skills and .agents/licenses
        # so unregistered extra files fail --check and are pruned on --write, while
        # unrelated directories such as .agents/plugins/ stay untouched.
        portable_before = portable_sig(PORTABLE, from_bundle=False)
        portable_after = portable_sig(staging, from_bundle=True)
        changed = before != after
        portable_changed = portable_before != portable_after
        if check:
            if changed or portable_changed:
                label = "PLUGIN" if changed else "PORTABLE .agents"
                left, right = (before, after) if changed else (portable_before, portable_after)
                missing = sorted(set(right) - set(left))
                removed = sorted(set(left) - set(right))
                modified = sorted(k for k in left.keys() & right.keys()
                                  if left[k] != right[k])
                raise SystemExit(f"{label} OUT OF SYNC: missing={missing}, "
                                 f"removed={removed}, changed={modified}")
            validate_invocation_policy(ROOT, check_mirrors=True, mirror_dirs=mirror_dirs)
            validate_external_boundaries(ROOT, check_mirrors=True, mirror_dirs=mirror_dirs)
            print(
                f"OK: plugin and .agents mirror match; {len(names)} skills "
                f"({budget['auto_count']}/{budget['max_auto_skills']} auto, "
                f"{budget['total_auto_chars']}/{budget['max_auto_description_chars']}c); v{old_version}"
            )
            return
        if changed:
            next_version = next_patch(old_version)
            history = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
            latest = re.search(r"(?m)^## \[([0-9]+\.[0-9]+\.[0-9]+)\] - [0-9]{4}-[0-9]{2}-[0-9]{2}\s*$", history)
            if latest is None or latest.group(1) != next_version:
                raise ValueError(
                    f"CHANGELOG.md must start its release history with [{next_version}] "
                    "before publishing a changed Plugin"
                )
            for name in GENERATED_DIRS:
                shutil.rmtree(BUNDLE / name, ignore_errors=True)
                if (staging / name).is_dir():
                    shutil.copytree(staging / name, BUNDLE / name)
            for name in GENERATED_FILES:
                shutil.copy2(staging / name, BUNDLE / name)
            for path, info in manifests:
                info["version"] = next_version
                path.write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n",
                                encoding="utf-8")
            print(f"UPDATED: {len(names)} skills; v{old_version} -> v{next_version}")
        else:
            print(f"UNCHANGED: {len(names)} skills; v{old_version}")
        # .agents/skills is the native discovery path for Codex, Pi, and DSH.
        # Replace only managed dirs (.agents/skills, .agents/licenses); do not touch .agents/plugins/.
        if portable_changed:
            PORTABLE.mkdir(parents=True, exist_ok=True)
            for name in PORTABLE_DIRS:
                shutil.rmtree(PORTABLE / name, ignore_errors=True)
                if (staging / name).is_dir():
                    shutil.copytree(staging / name, PORTABLE / name)
            for dest, src in PORTABLE_SOURCES.items():
                shutil.copy2(staging / src, PORTABLE / dest)
            print(f"SYNCED: portable .agents distribution; {len(names)} skills")
        validate_invocation_policy(ROOT, check_mirrors=True, mirror_dirs=mirror_dirs)
        validate_external_boundaries(ROOT, check_mirrors=True, mirror_dirs=mirror_dirs)


def main() -> None:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true", help="Generate into the plugin")
    group.add_argument("--check", action="store_true", help="Fail on generated drift")
    group.add_argument("--list-submodules", action="store_true",
                       help="Print only selected pinned upstream submodule paths")
    group.add_argument("--release-notes", metavar="VERSION",
                       help="Print the matching CHANGELOG.md section for GitHub Releases")
    group.add_argument("--check-release-bump", metavar="BASE_REF",
                       help="Verify version and CHANGELOG bumped vs BASE_REF when packaged content changed")
    args = parser.parse_args()
    if args.list_submodules:
        modules = source_modules()
        if modules:
            print("\n".join(modules))
    elif args.release_notes:
        print(release_notes_for(args.release_notes), end="")
    elif args.check_release_bump:
        check_release_bump(args.check_release_bump)
    else:
        sync(check=args.check or not args.write)


if __name__ == "__main__":
    main()
