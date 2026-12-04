# netra-illustration

A Claude Code skill for drawing Netra empty-state illustrations in the style
of the shipped pack: 240x180 graphite objects with top-lit gradients, a
white rim, soft drop shadows, dashed outlines for what is missing, and a
light round badge (+, up, play, clock, x).

## Install

```
npx skills add mohammedshamil-kv/netra-illustration
```

Copies the skill to `~/.claude/skills/netra-illustration`. Use
`--dir <folder>` to install somewhere else, for example a project's
`.claude/skills`.

## Contents

- `SKILL.md`: when to use it and the workflow.
- `references/style.md`: exact colours, gradients, shadows, badge.
- `references/concepts.md`: how a product moment becomes one object.
- `scripts/netra_illus.py`: drawing primitives (Python 3.9+).
- `scripts/example.py`: two worked pictures.
- `scripts/sheet.py`: a dark and light review sheet.
