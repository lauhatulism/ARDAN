#!/usr/bin/env python3
"""Dependency-free checks for ARDAN skill frontmatter and plugin manifests."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []


def error(message: str) -> None:
    ERRORS.append(message)


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        error(f"{path.relative_to(ROOT)}: missing YAML frontmatter opening ---")
        return {}

    rest = text[3:]
    if rest.startswith("\r\n"):
        rest = rest[2:]
    elif rest.startswith("\n"):
        rest = rest[1:]
    else:
        error(f"{path.relative_to(ROOT)}: opening --- must be on its own line")
        return {}

    closer = None
    for marker in ("\n---\n", "\n---\r\n", "\n---"):
        idx = rest.find(marker)
        if idx != -1:
            closer = (idx, marker)
            break
    if closer is None:
        error(f"{path.relative_to(ROOT)}: missing YAML frontmatter closing ---")
        return {}

    block = rest[: closer[0]]
    fields: dict[str, str] = {}
    for raw_line in block.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            error(f"{path.relative_to(ROOT)}: invalid frontmatter line: {raw_line!r}")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
            value = value[1:-1]
        if not key:
            error(f"{path.relative_to(ROOT)}: empty frontmatter key")
            continue
        fields[key] = value
    return fields


def load_json(path: Path) -> object | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        error(f"{path.relative_to(ROOT)}: file not found")
    except json.JSONDecodeError as exc:
        error(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
    return None


def check_skills() -> list[str]:
    skills_root = ROOT / "skills"
    if not skills_root.is_dir():
        error("skills/: directory not found")
        return []

    names: list[str] = []
    # Published skills only. templates/ is not under skills/ and is checked separately.
    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        error("skills/: no skill folders found")
        return []

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        rel = skill_md.relative_to(ROOT)
        if not skill_md.is_file():
            error(f"{rel}: missing SKILL.md")
            continue
        fields = parse_frontmatter(skill_md)
        name = fields.get("name", "").strip()
        description = fields.get("description", "").strip()
        if not name:
            error(f"{rel}: frontmatter is missing name")
        if not description:
            error(f"{rel}: frontmatter is missing description")
        if not fields.get("version", "").strip():
            error(f"{rel}: frontmatter is missing version")
        if name and name != skill_dir.name:
            error(
                f"{rel}: frontmatter name {name!r} does not match folder name {skill_dir.name!r}"
            )
        if name:
            names.append(name)
    return names


def resolve_source(source: str) -> Path | None:
    if not isinstance(source, str) or not source:
        return None
    if source in {".", "./"}:
        return ROOT
    if source.startswith("./"):
        return (ROOT / source[2:]).resolve()
    return (ROOT / source).resolve()


def check_manifests(skill_names: list[str]) -> None:
    plugin_path = ROOT / ".claude-plugin" / "plugin.json"
    market_path = ROOT / ".claude-plugin" / "marketplace.json"
    plugin = load_json(plugin_path)
    market = load_json(market_path)

    plugin_name = None
    if isinstance(plugin, dict):
        plugin_name = plugin.get("name")
        if not isinstance(plugin_name, str) or not plugin_name.strip():
            error(".claude-plugin/plugin.json: missing name")
            plugin_name = None
        if not str(plugin.get("version", "")).strip():
            error(".claude-plugin/plugin.json: missing version")
        author = plugin.get("author")
        if not isinstance(author, dict) or not str(author.get("name", "")).strip():
            error(".claude-plugin/plugin.json: missing author.name")
        skills_field = plugin.get("skills")
        if skills_field is not None:
            paths = skills_field if isinstance(skills_field, list) else [skills_field]
            for item in paths:
                if not isinstance(item, str):
                    error(".claude-plugin/plugin.json: skills entries must be strings")
                    continue
                resolved = resolve_source(item)
                if resolved is None or not resolved.is_dir():
                    error(f".claude-plugin/plugin.json: skills path does not exist: {item}")
    elif plugin is not None:
        error(".claude-plugin/plugin.json: expected a JSON object")

    if isinstance(market, dict):
        market_name = market.get("name")
        if not isinstance(market_name, str) or not market_name.strip():
            error(".claude-plugin/marketplace.json: missing name")
        owner = market.get("owner")
        if not isinstance(owner, dict) or not str(owner.get("name", "")).strip():
            error(".claude-plugin/marketplace.json: missing owner.name")
        plugins = market.get("plugins")
        if not isinstance(plugins, list) or not plugins:
            error(".claude-plugin/marketplace.json: plugins must be a non-empty array")
        else:
            found_plugin = False
            for index, entry in enumerate(plugins):
                prefix = f".claude-plugin/marketplace.json: plugins[{index}]"
                if not isinstance(entry, dict):
                    error(f"{prefix} must be an object")
                    continue
                entry_name = entry.get("name")
                source = entry.get("source")
                if not isinstance(entry_name, str) or not entry_name.strip():
                    error(f"{prefix} is missing name")
                if not isinstance(source, str) or not source.strip():
                    error(f"{prefix} is missing source")
                    continue
                resolved = resolve_source(source)
                if resolved is None or not resolved.is_dir():
                    error(f"{prefix} source does not exist: {source}")
                    continue
                try:
                    resolved.relative_to(ROOT)
                except ValueError:
                    error(f"{prefix} source resolves outside the repo: {source}")
                    continue
                for skill_name in skill_names:
                    skill_md = resolved / "skills" / skill_name / "SKILL.md"
                    if not skill_md.is_file():
                        error(
                            f"{prefix} source {source} does not contain skills/{skill_name}/SKILL.md"
                        )
                if plugin_name and entry_name == plugin_name:
                    found_plugin = True
            if plugin_name and not found_plugin:
                error(
                    ".claude-plugin/marketplace.json: no plugin entry matches "
                    f"plugin.json name {plugin_name!r}"
                )
    elif market is not None:
        error(".claude-plugin/marketplace.json: expected a JSON object")



def check_dash_punctuation() -> None:
    """Fail if prose files use em dash (U+2014) or en dash (U+2013). ASCII hyphens are fine."""
    targets: list[Path] = [ROOT / "README.md", ROOT / "CITATION.cff"]
    skills_root = ROOT / "skills"
    examples_root = ROOT / "examples"
    templates_root = ROOT / "templates"
    github_root = ROOT / ".github"
    if skills_root.is_dir():
        targets.extend(sorted(skills_root.rglob("SKILL.md")))
    if examples_root.is_dir():
        targets.extend(sorted(p for p in examples_root.glob("*.md") if p.is_file()))
    if templates_root.is_dir():
        targets.extend(sorted(templates_root.rglob("*.md")))
    if github_root.is_dir():
        targets.extend(sorted(github_root.rglob("*.yml")))
    for path in targets:
        if not path.is_file():
            error(f"{path.relative_to(ROOT)}: file not found")
            continue
        rel = path.relative_to(ROOT)
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if chr(0x2014) in line or chr(0x2013) in line:
                error(f"{rel}:{lineno}: contains em-dash or en-dash punctuation")



# Numbered ## headings differ by language; compare by section number.
SECTION_HEADING_MAP = {
    "1": ("Owned Constraints", "Owned Constraints"),
    "2": ("Anchor gaya", "Style anchors"),
    "3": ("Alur kerja per adegan", "Scene-by-scene workflow"),
    "4": ("Adegan Intim 18+", "Intimate scenes 18+"),
    "5": ("Mode Adversarial Editor", "Adversarial editor mode"),
    "6": ("Anti-slop yang dipertahankan", "Anti-slop kept in place"),
    "7": ("Versi paralel A, B, C, dst.", "Parallel versions A, B, C, and so on"),
    "8": ("English mode", "English mode"),
    "9": ("Larangan", "Prohibitions"),
}

ID_SKILL = ROOT / "skills" / "zeya-fiction-voice" / "SKILL.md"
EN_SKILL = ROOT / "skills" / "zeya-fiction-voice-en" / "SKILL.md"
TEMPLATE_SKILL = ROOT / "templates" / "author-voice-template" / "SKILL.md"


def numbered_sections(path: Path) -> dict[str, str]:
    found: dict[str, str] = {}
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## ") and len(line) > 3 and line[3].isdigit():
            rest = line[3:]
            if ". " not in rest:
                error(f"{path.relative_to(ROOT)}:{lineno}: numbered heading is missing a dot+space")
                continue
            number, title = rest.split(". ", 1)
            if not number.isdigit():
                error(f"{path.relative_to(ROOT)}:{lineno}: numbered heading is not an integer section")
                continue
            if number in found:
                error(f"{path.relative_to(ROOT)}:{lineno}: duplicate section {number}")
            found[number] = title.strip()
    return found


def count_anchor_passages(path: Path) -> tuple[int, int]:
    numbered = 0
    en_slots = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## Anchor ") and ":" in line:
            numbered += 1
        elif line.startswith("## EN anchor"):
            en_slots += 1
    return numbered, en_slots


def check_bilingual_sync() -> None:
    """Fail if the ID and EN skills drift in version, section map, or anchor count."""
    if not ID_SKILL.is_file() or not EN_SKILL.is_file():
        error("bilingual sync: expected skills/zeya-fiction-voice and skills/zeya-fiction-voice-en")
        return
    id_fields = parse_frontmatter(ID_SKILL)
    en_fields = parse_frontmatter(EN_SKILL)
    id_ver = id_fields.get("version", "").strip()
    en_ver = en_fields.get("version", "").strip()
    if id_ver != en_ver or not id_ver:
        error(
            f"bilingual sync: skill versions differ or are missing "
            f"(zeya-fiction-voice={id_ver!r}, zeya-fiction-voice-en={en_ver!r})"
        )

    id_sections = numbered_sections(ID_SKILL)
    en_sections = numbered_sections(EN_SKILL)
    expected_numbers = list(SECTION_HEADING_MAP.keys())
    if list(id_sections.keys()) != expected_numbers:
        error(
            "bilingual sync: zeya-fiction-voice numbered sections are "
            f"{list(id_sections.keys())}, expected {expected_numbers}"
        )
    if list(en_sections.keys()) != expected_numbers:
        error(
            "bilingual sync: zeya-fiction-voice-en numbered sections are "
            f"{list(en_sections.keys())}, expected {expected_numbers}"
        )
    for number, (id_title, en_title) in SECTION_HEADING_MAP.items():
        got_id = id_sections.get(number)
        got_en = en_sections.get(number)
        if got_id is not None and got_id != id_title:
            error(
                f"bilingual sync: section {number} in zeya-fiction-voice is "
                f"{got_id!r}, expected {id_title!r}"
            )
        if got_en is not None and got_en != en_title:
            error(
                f"bilingual sync: section {number} in zeya-fiction-voice-en is "
                f"{got_en!r}, expected {en_title!r}"
            )

    id_anchors, id_en_slots = count_anchor_passages(ID_SKILL)
    en_anchors, en_en_slots = count_anchor_passages(EN_SKILL)
    if id_anchors != en_anchors:
        error(
            f"bilingual sync: anchor passage counts differ "
            f"(zeya-fiction-voice={id_anchors}, zeya-fiction-voice-en={en_anchors})"
        )
    if id_en_slots != en_en_slots:
        error(
            f"bilingual sync: EN-anchor slot counts differ "
            f"(zeya-fiction-voice={id_en_slots}, zeya-fiction-voice-en={en_en_slots})"
        )


def check_author_voice_template() -> None:
    """The template is a fork skeleton, not a shipped plugin skill."""
    rel = TEMPLATE_SKILL.relative_to(ROOT)
    if not TEMPLATE_SKILL.is_file():
        error(f"{rel}: missing template SKILL.md")
        return
    fields = parse_frontmatter(TEMPLATE_SKILL)
    name = fields.get("name", "").strip()
    if not name:
        error(f"{rel}: frontmatter is missing name")
    elif name != "your-name-fiction-voice":
        error(f"{rel}: expected placeholder name 'your-name-fiction-voice', got {name!r}")
    if not fields.get("description", "").strip():
        error(f"{rel}: frontmatter is missing description")
    if not fields.get("version", "").strip():
        error(f"{rel}: frontmatter is missing version")
    if name == "zeya-fiction-voice" or name == "zeya-fiction-voice-en":
        error(f"{rel}: template must not use a shipped skill name")


def main() -> int:
    skill_names = check_skills()
    check_manifests(skill_names)
    check_bilingual_sync()
    check_author_voice_template()
    check_dash_punctuation()
    if ERRORS:
        print("FAIL")
        for item in ERRORS:
            print(f"  - {item}")
        return 1
    print("ok")
    print(f"  skills: {', '.join(skill_names)}")
    print("  plugin.json and marketplace.json parse and reference existing skill folders")
    print("  bilingual sync and author-voice template checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
