# Style: the exact numbers

Taken from the shipped files in `public/empty-states/` and the generator
`prototypes/research/empty-state-objects-gen.py`.

## Frame

- `<svg width="240" height="180" viewBox="0 0 240 180" fill="none" role="img" aria-label="…"><title>…</title>`
- Everything sits in one `<g transform="translate(2 7)">` (most files), so
  draw around a centre of about (117, 85) and the group offset centres it.
  Shift the offset for an off-centre object; never scale.
- Object footprint: about 90-130 wide, 70-110 tall. Badge r = 17.

## Gradients (all vertical, `x1=0 y1=0 x2=0 y2=1`), ids prefixed `<id>-`

| id | role | top | bottom |
|---|---|---|---|
| `gf` | front face | `#3C3C40` | `#2B2B2E` |
| `gb` | back or side face | `#323236` | `#242427` |
| `gd` | recess, hole, screen | `#1F1F22` | `#18181A` |
| `gp` | small raised part | `#4A4A4F` | `#3A3A3E` |
| `gbadge` | badge disc | `#C2C2C5` | `#9A9A9D` |
| `ge` | rim stroke | `#FFFFFF` 0.24 | `#FFFFFF` 0.07 at 0.45, 0.05 at 1 |

## Shadows

- `sh`: `feDropShadow dx=0 dy=6 stdDeviation=7 flood #000 0.6`, region
  `x=-40% y=-40% width=180% height=190%`. Large solids.
- `shs`: `dy=3 stdDeviation=3 flood 0.55`. Small parts and the badge.

## Strokes and fills

| Use | Colour | Width |
|---|---|---|
| outline, dashed slot, motion marks | `#5F5F64` | 2 (1.4-1.8 for fine) |
| line drawn on a panel | `#48484D` | 2 |
| ink on a panel (bars, eyes) | `#1F1F21` | fill, 2.4-3 px bars |
| quiet highlight (needle, hook, sparkle) | `#8E8E93` / `#8A8A90` | 2-2.4 |
| structural rod (easel leg, ceiling) | `#3A3A3E` / `#4A4A4F` | 3-4 |
| inner sheen on a solid | `#FFFFFF` opacity 0.18 | 1.4 |
| dashed slot fill | `rgba(255,255,255,0.02)` | dash `4 4` (`3 3` when small) |

All lines: `stroke-linecap="round" stroke-linejoin="round"`.
Corner radii: panels 4-8, small parts 1.5-3, pills = half their height.

## Badge

```
<g filter="url(#<id>-shs)">
  <circle cx=CX cy=CY r="17" fill="url(#<id>-gbadge)"/>
  <circle cx=CX cy=CY r="16.4" fill="none" stroke="#FFFFFF" stroke-opacity="0.3" stroke-width="0.8"/>
  GLYPH  (stroke #1F1F21, width 2.89, round)
</g>
```

Glyphs (relative to the centre): plus ±6.8; up arrow, shaft ±6.8 and head
±5.44 at -1.02; play triangle (-3.06,-4.76) (5.1,0) (-3.06,4.76), filled;
clock r 6.12 with hands to (0,-3.4) and (2.58,1.7); x from (-5.1,-5.1) to
(5.1,5.1) both ways.

Place it on the object's lower-right edge, half over the object, usually
cx 145-185, cy 105-130.

## Light theme

Never draw it by hand. `scripts/ds/illustrations-light.mjs` remaps each hex
by role (front panel to white, back panel to `#F9F9FB`/`#E9E9EE`, lines
lighter, badge to soft grey `#B9B9C0`/`#A1A1A8`, badge ink to white), turns
the white rim into a faint black one and softens the shadows (0.6 to 0.14,
0.55 to 0.11). So use only the colours in the tables above: any other hex
is left as is and will look wrong in light.
