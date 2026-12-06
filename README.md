# ARDAN

**A**uthor **R**hythm, **D**raft, **A**dversarial **N**otes is a fiction-writing and developmental-editing skill toolkit, not a machine-learning framework.

[![Tests](https://github.com/lauhatulism/ARDAN/actions/workflows/test.yml/badge.svg)](https://github.com/lauhatulism/ARDAN/actions/workflows/test.yml)

Use it to write fiction with AI without losing your own voice.

> **18+ notice:** the style anchors include passages from an adult (18+) story.
>
> **Author's note:** This isn't a perfect skill, nor some complete, detailed "Pro Max" whatever, but it will help you and ease your pain. I mean it. I really do. Just, you know... don't blame me. I'm just selling the knife. That's it.

## Skills

| Skill | Language | What it does |
|---|---|---|
| [`zeya-fiction-voice`](skills/zeya-fiction-voice/SKILL.md) | Bahasa Indonesia | Scene-by-scene method, author-owned constraints, style anchors, adversarial editing |
| [`zeya-fiction-voice-en`](skills/zeya-fiction-voice-en/SKILL.md) | English | The same method for English prose |

The folder names keep `zeya-` so existing install commands and `/ardan:zeya-fiction-voice` shortcuts stay stable. Zeya is the author's name. The method itself is meant to be reused: other writers should fork the repo or copy the [neutral template](templates/author-voice-template/SKILL.md), rename the skill to something like `your-name-fiction-voice`, and replace the anchors with paragraphs from their own writing. See [Skill names and forking](#skill-names-and-forking).

## The method, in short

- Work scene by scene. The author writes the key dialogue, the climax, and the opening and closing lines.
- The AI enriches setting, checks pace, and offers three point-of-view options for transitions.
- At the end, the AI turns adversarial editor and argues against the draft.
- Cuts are never made to the original. They live in parallel versions (A, B, C…).
- The author's voice is held by anchor paragraphs taken from the author's own writing.

## How to use

Copy a skill folder into your agent's skills directory (any tool that reads `SKILL.md` files), or paste the `SKILL.md` into your assistant as instructions. Replace the anchors with paragraphs from your own writing to make the voice yours.

## Install

For Claude Code, install ARDAN as a plugin. Run this in a terminal to get it in every project:

```bash
claude plugin install ardan --marketplace lauhatulism/ARDAN
```

On an older Claude Code without `--marketplace`, the same in two steps:

```bash
claude plugin marketplace add lauhatulism/ARDAN
claude plugin install ardan@lauhatulism
```

To get it in a single project only, run the install from that project's root folder, the one you start Claude Code in, and add `--scope local`. To turn it on for everyone who works in the project, add `--scope project` instead and commit `.claude/settings.json`. Each teammate then runs this once in their own copy of the project:

```bash
claude plugin marketplace add lauhatulism/ARDAN
claude plugin install ardan@lauhatulism --scope project
```

Then start a new Claude Code session, or run `/reload-plugins` in one that is already open.

To update, run `claude plugin update ardan@lauhatulism`, or turn on auto-update for the lauhatulism marketplace under Marketplaces in `/plugin`.

The skills show up as `/ardan:zeya-fiction-voice` and `/ardan:zeya-fiction-voice-en`. You can also just ask in your own words and the agent picks the matching skill up by itself.

You can still copy a skill folder by hand, as in [How to use](#how-to-use) and [Use with other agents](#use-with-other-agents), if you are not installing the plugin.

## Use with other agents

Each skill is a folder with a `SKILL.md` (frontmatter includes `name`, `description`, and `version: 1.0.0`). Any agent that reads a `skills/` folder can use it if you copy that folder in.

From a clone of this repository:

Linux or macOS (Claude Code user skills, without the plugin):

```bash
mkdir -p ~/.claude/skills
cp -R skills/zeya-fiction-voice ~/.claude/skills/
cp -R skills/zeya-fiction-voice-en ~/.claude/skills/
```

For one project only, copy into that project's `.claude/skills/` instead of `~/.claude/skills/`. For a different agent, change the destination to that agent's skills directory.

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse .\skills\zeya-fiction-voice "$HOME\.claude\skills\"
Copy-Item -Recurse .\skills\zeya-fiction-voice-en "$HOME\.claude\skills\"
```

Open WebUI: official docs (Workspace > Skills, December 2026) support installing a skill as a `SKILL.md`, not as a Prompt or a Knowledge base. Knowledge is for RAG documents; Prompts are reusable `/` slash templates. To add ARDAN:

1. Open **Workspace > Skills** and choose **Create**, then paste the contents of `skills/<name>/SKILL.md`. If the file's YAML frontmatter includes `name` and `description`, Open WebUI can fill those fields when they are empty.
2. Or use **Import** from the menu next to Create, which accepts a skill folder, a single `.md` file, a ZIP, a `.skill` file, or JSON.

After it is in the workspace, type `$` in chat to mention the skill, turn it on for one chat from the **+** menu, or bind it to a model in **Workspace > Models** so new chats start with it selected. Pasting the same Markdown into a model's system prompt can also work as a fallback, but that is not the documented Skills path.

## Skill names and forking

`zeya-fiction-voice` and `zeya-fiction-voice-en` are named for this author's voice. Zeya is the author. The names are kept so Claude Code commands such as `/ardan:zeya-fiction-voice` do not break.

If you are another writer, do not treat those folders as a generic preset. Copy [`templates/author-voice-template/SKILL.md`](templates/author-voice-template/SKILL.md), set `name` to something like `your-name-fiction-voice` (and a matching folder name), fill in your own constraints, and replace every anchor with paragraphs you wrote. Keep a language suffix (`-en`, `-id`) if you maintain more than one language.

The template is a short skeleton only. It is not installed as part of the plugin, and the test suite treats it as a template, not as a shipped skill.

## Repository layout

```
ARDAN/
├── .claude-plugin/          # Claude Code plugin and marketplace manifests
├── .github/workflows/       # CI that runs the tests
├── skills/
│   ├── zeya-fiction-voice/
│   └── zeya-fiction-voice-en/
├── templates/
│   └── author-voice-template/
├── examples/                # Short before/after demos of the method
├── test/                    # Manifest, frontmatter, and bilingual-sync checks
├── CITATION.cff
├── LICENSE
└── README.md
```

The files in `examples/` are method demonstrations, not excerpts from the author's manuscript, and the English example is not an official English style anchor.

## Tests

From the repository root, with Python 3 and no extra packages:

```bash
python3 test/test_plugin.py
```

The same command runs on GitHub Actions for every push and pull request to `main`. The test checks that each `skills/*/SKILL.md` has YAML frontmatter with `name`, `description`, and `version`, that `name` matches the folder name, that `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` parse and point at those skill folders, that the two language skills stay in sync (shared version, mapped section headings, same number of anchors), and that prose files do not use em-dash or en-dash punctuation. The author-voice template is checked separately and is not treated as a shipped skill.

## License

[MIT](LICENSE). Use it, change it, and share it, including commercially, as long as you keep the copyright notice and the permission notice. Credit Lauhatulism and link back to this repository.

## Citation

If you use or adapt ARDAN, please cite it. See [CITATION.cff](CITATION.cff) for the machine-readable record, or:

Lauhatulism. (2026). *ARDAN* [Computer software]. https://github.com/lauhatulism/ARDAN

---

*by Lauhatulism*
