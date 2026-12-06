# ARDAN

**A**dvanced **R**easoning and **D**ecision-making **A**rtificial **N**etwork

A developmental editor's toolkit for writing fiction with AI, without losing your own voice.

> **18+ notice:** the style anchors include passages from an adult (18+) story.

## Skills

| Skill | Language | What it does |
|---|---|---|
| [`zeya-fiction-voice`](skills/zeya-fiction-voice/SKILL.md) | Bahasa Indonesia | Scene-by-scene method, author-owned constraints, style anchors, adversarial editing |
| [`zeya-fiction-voice-en`](skills/zeya-fiction-voice-en/SKILL.md) | English | The same method for English prose |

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

You can still copy a skill folder by hand, as in [How to use](#how-to-use), if you are not on Claude Code.

## Repository layout

```
ARDAN/
├── .claude-plugin/          # Claude Code plugin and marketplace manifests
├── skills/
│   ├── zeya-fiction-voice/
│   └── zeya-fiction-voice-en/
├── examples/                # Short before/after demos of the method
├── test/                    # Manifest and frontmatter checks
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

The test checks that each `skills/*/SKILL.md` has YAML frontmatter with `name` and `description`, that `name` matches the folder name, and that `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` parse and point at those skill folders.

## License

[MIT](LICENSE). Use it, change it, and share it, including commercially, as long as you keep the copyright notice and the permission notice. Credit Lauhatulism and link back to this repository.

## Citation

If you use or adapt ARDAN, please cite it. See [CITATION.cff](CITATION.cff) for the machine-readable record, or:

Lauhatulism. (2026). *ARDAN* [Computer software]. https://github.com/lauhatulism/ARDAN

---

*by Lauhatulism*
