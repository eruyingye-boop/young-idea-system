#!/usr/bin/env python3
"""Check the Young Idea System package without external dependencies."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED_SKILLS = [
    "obsidian-business-idea-generator",
    "obsidian-material-ingest",
    "obsidian-idea-shaper",
]

REQUIRED_TEMPLATE_DIRS = [
    "00_Inbox",
    "10_Sources",
    "20_Insights",
    "30_Business_Ideas",
    "40_Shaped_Outputs",
    "templates",
    "samples",
]

FORBIDDEN_STRINGS = [
    "/Users/" + "radineer202506/" + "My-Skill-Graph",
]


def main() -> int:
    root = Path(sys.argv[1]).expanduser().resolve() if len(sys.argv) > 1 else Path.cwd()
    errors: list[str] = []

    manifest_path = root / ".codex-plugin" / "plugin.json"
    if not manifest_path.is_file():
        errors.append("missing .codex-plugin/plugin.json")
    else:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"plugin.json is invalid JSON: {exc}")
            manifest = {}
        if manifest.get("name") != "young-idea-system":
            errors.append("plugin.json name must be young-idea-system")
        if manifest.get("skills") != "./skills/":
            errors.append("plugin.json skills must be ./skills/")
        interface = manifest.get("interface")
        if not isinstance(interface, dict):
            errors.append("plugin.json interface must be an object")
        elif not interface.get("defaultPrompt"):
            errors.append("plugin.json interface.defaultPrompt is required")

    for skill_name in REQUIRED_SKILLS:
        skill_path = root / "skills" / skill_name / "SKILL.md"
        if not skill_path.is_file():
            errors.append(f"missing skill: {skill_name}")
            continue
        text = skill_path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{skill_name} missing frontmatter")
        if f"name: {skill_name}" not in text:
            errors.append(f"{skill_name} frontmatter name mismatch")
        if "description: Use when" not in text:
            errors.append(f"{skill_name} description should start with Use when")

    template_root = root / "assets" / "obsidian-vault-template"
    if not (template_root / "START_HERE.md").is_file():
        errors.append("missing START_HERE.md")
    for dirname in REQUIRED_TEMPLATE_DIRS:
        if not (template_root / dirname).is_dir():
            errors.append(f"missing template directory: {dirname}")
    for sample in ("sample-x-post.md", "sample-youtube-note.md"):
        if not (template_root / "samples" / sample).is_file():
            errors.append(f"missing sample: {sample}")

    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.name == ".DS_Store":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for forbidden in FORBIDDEN_STRINGS:
            if forbidden in text:
                errors.append(f"forbidden private path in {path.relative_to(root)}")

    if errors:
        print("Package check failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Package check passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
