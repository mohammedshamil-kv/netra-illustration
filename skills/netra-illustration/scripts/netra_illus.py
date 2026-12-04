"""
Netra illustration primitives, lifted from the generator that made the pack
(prototypes/research/empty-state-objects-gen.py in combat-fe) so new
pictures use exactly the same gradients, rims, shadows and badges.

    from netra_illus import Pic
    p = Pic('stress-test-history-empty', 'No stress test runs yet')
    p.shape('<circle cx="117" cy="88" r="34"/>')     # front face, rim, shadow
    p.dark('<circle cx="117" cy="88" r="27"/>')      # recess
    p.line('M117 88V70', 2.4, '#8A8A90')             # needle
    p.badge(150, 118, 'play')
    p.write(out_dir)

Draw around a centre of about (117, 85); write() wraps everything in the
pack's usual translate(2 7). Use only the colours in references/style.md so
the light-theme script can remap them.
"""
import math
import os

QUIET = '#5F5F64'      # outlines, dashed slots, motion marks
ON_PANEL = '#48484D'   # a line drawn on a panel
INK = '#1F1F21'        # bars and marks on a panel, badge glyph
HIGHLIGHT = '#8E8E93'  # the one quiet highlight
ROD = '#4A4A4F'        # structural rods, pins
ROD_DARK = '#3A3A3E'


def defs(n):
    return f'''<defs>
  <linearGradient id="{n}-gf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3C3C40"/><stop offset="1" stop-color="#2B2B2E"/></linearGradient>
  <linearGradient id="{n}-gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#323236"/><stop offset="1" stop-color="#242427"/></linearGradient>
  <linearGradient id="{n}-gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F1F22"/><stop offset="1" stop-color="#18181A"/></linearGradient>
  <linearGradient id="{n}-gp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A4A4F"/><stop offset="1" stop-color="#3A3A3E"/></linearGradient>
  <linearGradient id="{n}-gbadge" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2C2C5"/><stop offset="1" stop-color="#9A9A9D"/></linearGradient>
  <linearGradient id="{n}-ge" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.24"/><stop offset="0.45" stop-color="#FFFFFF" stop-opacity="0.07"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.05"/></linearGradient>
  <filter id="{n}-sh" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#000" flood-opacity="0.6"/></filter>
  <filter id="{n}-shs" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity="0.55"/></filter>
</defs>'''


def _glyph(kind, cx, cy):
    s = f'fill="none" stroke="{INK}" stroke-width="2.89" stroke-linecap="round" stroke-linejoin="round"'
    return {
        'plus': f'<path d="M{cx-6.8} {cy}H{cx+6.8}M{cx} {cy-6.8}V{cy+6.8}" {s}/>',
        'up': f'<path d="M{cx} {cy+6.8}V{cy-6.8}M{cx-5.44} {cy-1.02}L{cx} {cy-6.8}L{cx+5.44} {cy-1.02}" {s}/>',
        'play': f'<path d="M{cx-3.06} {cy-4.76}L{cx+5.1} {cy}L{cx-3.06} {cy+4.76}Z" fill="{INK}" stroke="{INK}" stroke-width="1.73" stroke-linejoin="round"/>',
        'clock': f'<circle cx="{cx}" cy="{cy}" r="6.12" {s}/><path d="M{cx} {cy-3.4}V{cy}L{cx+2.58} {cy+1.7}" {s}/>',
        'x': f'<path d="M{cx-5.1} {cy-5.1}L{cx+5.1} {cy+5.1}M{cx+5.1} {cy-5.1}L{cx-5.1} {cy+5.1}" {s}/>',
    }[kind]


class Pic:
    def __init__(self, name, title, offset=(2, 7)):
        self.n, self.title, self.offset, self.parts = name, title, offset, []

    def f(self, k):
        return f'url(#{self.n}-{k})'

    def add(self, raw):
        """Raw SVG, for anything the helpers do not cover."""
        self.parts.append(raw)

    def _fill(self, el, attrs):
        return el.replace('/>', f' {attrs}/>', 1)

    def shape(self, el, fill='gf', shadow=True, edge=True):
        """A solid: gradient fill, white rim, drop shadow. fill: gf, gb, gp, gd."""
        a = f'fill="{self.f(fill)}"' + (f' stroke="{self.f("ge")}"' if edge else '')
        el = self._fill(el, a)
        self.add(f'<g filter="{self.f("sh")}">{el}</g>' if shadow else el)

    def small(self, el, fill='gp'):
        """A small raised part with the small shadow."""
        attrs = 'fill="%s" stroke="%s"' % (self.f(fill), self.f('ge'))
        self.add(f'<g filter="{self.f("shs")}">{self._fill(el, attrs)}</g>')

    def dark(self, el):
        """A recess, hole or screen cut into a solid."""
        self.add(self._fill(el, f'fill="{self.f("gd")}"'))

    def part(self, el):
        """A raised cap, handle or strip with a rim and no shadow."""
        self.add(self._fill(el, f'fill="{self.f("gp")}" stroke="{self.f("ge")}"'))

    def line(self, d, w=2, color=QUIET):
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

    def dashed(self, el, dash='4 4'):
        """Where the missing thing will go."""
        self.add(self._fill(el, f'fill="rgba(255,255,255,0.02)" stroke="{QUIET}" stroke-width="2" stroke-dasharray="{dash}"'))

    def bar(self, x, y, w, h=3):
        """A line of 'text' on a panel."""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{INK}"/>')

    def sheen(self, d):
        """The thin highlight along a solid's top edge."""
        self.add(f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-opacity=".18" stroke-width="1.4" stroke-linecap="round"/>')

    def zz(self, x, y, k=1):
        """One 'z' of a sleeping trio; call three times, smaller going up."""
        self.line(f'M{x} {y}h{6*k}l{-6*k} {7*k}h{6*k}', 1.8)

    def sparkle(self, cx, cy, r=6):
        self.add(f'<path d="M{cx} {cy-r}Q{cx} {cy} {cx+r} {cy}Q{cx} {cy} {cx} {cy+r}Q{cx} {cy} {cx-r} {cy}Q{cx} {cy} {cx} {cy-r}Z" fill="{HIGHLIGHT}"/>')

    def ticks(self, cx, cy, r_out, r_in, step=30, color=ROD, w=1.6):
        for a in range(0, 360, step):
            t = math.radians(a)
            self.add(f'<path d="M{cx+r_in*math.sin(t):.1f} {cy-r_in*math.cos(t):.1f}L{cx+r_out*math.sin(t):.1f} {cy-r_out*math.cos(t):.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')

    def badge(self, cx, cy, kind):
        """plus, up, play, clock or x. Lower-right edge of the object."""
        self.add(f'<g filter="{self.f("shs")}"><circle cx="{cx}" cy="{cy}" r="17" fill="{self.f("gbadge")}"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="16.4" fill="none" stroke="#FFFFFF" stroke-opacity="0.3" stroke-width="0.8"/>'
                 f'{_glyph(kind, cx, cy)}</g>')

    def svg(self):
        ox, oy = self.offset
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="180" viewBox="0 0 240 180" fill="none" '
                f'role="img" aria-label="{self.title}"><title>{self.title}</title>{defs(self.n)}'
                f'<g transform="translate({ox} {oy})">{"".join(self.parts)}</g></svg>')

    def write(self, out_dir):
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, self.n + '.svg')
        with open(path, 'w') as fh:
            fh.write(self.svg())
        return path
