---
name: netra-illustration
description: >-
  Draw new Netra empty-state or spot illustrations in the house style of the shipped pack (public/empty-states, the Figma "Netra - Product" illustrations): quiet graphite objects at 240x180, top-lit gradients, a white rim, a soft drop shadow, dashed outlines for what is missing, and a light round badge (+, up, play, clock, x). Use when the user asks for a new illustration, an empty-state picture, art for an overview card or a page that has none, a variant of an existing one, or "an illustration like the ones we have". Not for Hairline figures (that is hairline-create) or for icons (Lucide).
---

# Netra illustrations

The pack in `public/empty-states/*.svg` (52 files, mirrored in Figma file
"Netra - Product", node 15177-4671) is the reference. Every new picture must
sit next to them and look like it was drawn by the same hand. Read
`references/style.md` (the exact numbers) and `references/concepts.md` (how
an idea becomes one object) before drawing.

Where things live in the combat-fe repo (both checkouts):

| What | Path |
|---|---|
| Dark SVGs (source of truth) | `public/empty-states/<id>.svg` |
| Light SVGs (generated) | `public/empty-states/light/<id>.svg` |
| Registry (generated) | `src/components/ds/Illustration/illustrations.ts` |
| Component | `src/components/ds/Illustration/Illustration.tsx` (sm 96x72, md 120x90, lg 160x120) |
| Original generator | `prototypes/research/empty-state-objects-gen.py` |
| Contact sheets | `docs/empty-states/illustrations-overview-v*.png` |
| Original brief | `docs/empty-states/Netra-empty-states-illustration-brief.docx` |

## Workflow

1. **Find the moment.** Say what is missing and which group it is:
   `nothing-yet`, `no-match`, `all-clear` or `problem`. Read the screen's
   heading and body copy; the picture must agree with them.
2. **Pick the object.** One real-world object that stands for the missing
   thing, plus at most two small props. See `references/concepts.md`. Check
   the pack first (`ls public/empty-states`) so no two pictures share an
   object.
3. **Ask the user.** State the concept in one line (object, what is empty
   about it, which badge). The user makes the design calls. Do not draw
   until they agree.
4. **Draw** with `scripts/netra_illus.py` (the generator's primitives as a
   library). Copy `scripts/example.py`, write one function per picture, run
   it with an output folder:
   `python3 <skill>/scripts/my_pictures.py <repo>/public/empty-states`.
   It writes the dark SVG only.
5. **Generate the rest**, from the repo root: `npm run ds:illustrations`.
   This regenerates `illustrations.ts` (name, title, group) and writes every
   light file. A new `problem`, `no-match` or `all-clear` id must be added
   to the `groups` map in `scripts/ds/illustrations.mjs` first; anything
   else defaults to `nothing-yet`.
6. **Look at it.** Run `python3 <skill>/scripts/sheet.py <repo> <id> [<id>…] --out <repo>/prototypes/_sheet.html`
   to write a contact sheet (dark and light, at lg, md and sm, beside three
   existing pictures for comparison). With the `ds-prototypes` preview
   (port 4790, root = `prototypes/`) open http://localhost:4790/_sheet.html,
   and delete the file when done. Check the
   list in "Before you hand it over". Fix and repeat.
7. **Wire it** only where the user asked: `<Illustration name="<id>" />`, or
   `illustration="<id>"` on `EmptyState` / `EmptyPageView` / `EmptyInline`.
8. Never commit, push or deploy unless the user says so.

## The rules that make it Netra

- **Greys only.** The shipped pack has no amber, no blue, no colour of any
  kind. (The November brief proposed an amber accent; it was dropped.) The
  only near-white is the badge.
- **One object, centred, with air.** The drawing sits in a 240x180 frame,
  roughly x 60-180 and y 30-145, its optical centre near (117, 88) before
  the group offset. Leave at least 20 px clear on every side.
- **Front, back, recess.** Three panel tones do all the modelling: `gf`
  front faces, `gb` back or side faces, `gd` recesses and holes. `gp` is for
  small raised parts (handles, caps, pins).
- **Every solid gets the rim and a shadow.** `ge` (white, 24% at the top
  fading to 5%) as the stroke; `sh` drop shadow on large shapes, `shs` on
  small ones and the badge.
- **Missing things are dashed.** The slot, the next card, the empty frame:
  `stroke-dasharray="4 4"` in `#5F5F64` over a 2% white fill.
- **Lines are 1.4-2 px, round caps,** `#5F5F64` on dark ground, `#48484D`
  or `#1F1F21` drawn on a panel, `#8E8E93` / `#8A8A90` for the one quiet
  highlight (a needle, a hook).
- **Text is never text.** Copy on a panel is pill bars (`#1F1F21`, 2.4-3 px
  tall, rounded) or dashed rules.
- **The badge tells the action,** placed on the lower-right edge of the
  object, overlapping it: `plus` add or create, `up` connect or send data,
  `play` run, `clock` waiting or no data in this period, `x` no match.
  Leave it off when nothing can be done (all-clear, most problem states).
- **Small life, sparingly.** `zz` (sleeping) for quiet, a four-point
  sparkle for something new to come, a cobweb only when nothing was ever
  used. One per picture at most.
- **No people, faces, logos, letters or numbers.** A "?" is allowed only on
  search and on unknown-identity pictures that already use it.

## Before you hand it over

- 240x180, `viewBox="0 0 240 180"`, `<title>` and `aria-label` equal the
  heading it sits under, ids prefixed with the picture's own id.
- Reads at sm (96x72): the object is recognisable and the badge is a dot
  with a glyph, not mush. Remove any detail under about 3 px.
- Weight matches its neighbours on the sheet: not bigger, not emptier.
- Light version looks right (no black blobs; badge soft grey, not black).
- Its object is not already used by another picture.
- `node scripts/ds/illustrations.mjs --check` passes.
