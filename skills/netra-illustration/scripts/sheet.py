"""
Contact sheet for review:
    python3 sheet.py <repo> <id> [<id> ...] [--out sheet.html]

Shows each id in dark and light, at lg (160x120), md (120x90) and sm (96x72),
next to three shipped pictures for weight. Reads
<repo>/public/empty-states/<id>.svg and light/<id>.svg (run
`npm run ds:illustrations` first so the light file exists). Writes one
self-contained HTML file (SVGs inlined) and prints its path.
"""
import os
import sys

COMPARE = ['test-runs-empty', 'tools-empty', 'personas-empty']


def read(repo, theme, name):
    sub = 'light/' if theme == 'light' else ''
    path = os.path.join(repo, 'public/empty-states', sub + name + '.svg')
    if not os.path.exists(path):
        return f'<div class="miss">missing {sub}{name}.svg</div>'
    return open(path).read()


def cell(svg, w, h, name, key):
    # Unique gradient/filter ids per copy: dark and light share id names.
    svg = svg.replace(f'{name}-', f'{name}-{key}-')
    svg = svg.replace('width="240" height="180"', f'width="{w}" height="{h}"', 1)
    return f'<div class="img" style="width:{w}px;height:{h}px">{svg}</div>'


def main():
    args = [a for a in sys.argv[1:]]
    out = 'netra-illustration-sheet.html'
    if '--out' in args:
        i = args.index('--out'); out = args[i + 1]; del args[i:i + 2]
    repo, ids = args[0], args[1:]
    rows = []
    for theme, bg, fg in (('dark', '#0A0A0A', '#9A9AA0'), ('light', '#FFFFFF', '#6B6B72')):
        cards = []
        for name in ids + [c for c in COMPARE if c not in ids]:
            svg = read(repo, theme, name)
            tag = '' if name in ids else ' <i>(shipped)</i>'
            sizes = ''.join(cell(svg, w, h, name, f'{theme}{w}') for w, h in ((160, 120), (120, 90), (96, 72)))
            cards.append(f'<figure><div class="sizes">{sizes}</div><figcaption>{name}{tag}</figcaption></figure>')
        rows.append(f'<section style="background:{bg};color:{fg}"><h2>{theme}</h2>{"".join(cards)}</section>')
    html = ('<!doctype html><meta charset="utf-8"><title>Illustration sheet</title><style>'
            'body{margin:0;font:12px Inter,system-ui,sans-serif}section{padding:24px}h2{font-size:12px;margin:0 0 12px}'
            'figure{display:inline-block;margin:0 32px 24px 0;vertical-align:top}.sizes{display:flex;gap:16px;align-items:flex-end}'
            '.img svg{display:block}figcaption{margin-top:8px}.miss{color:#f87171}</style>' + ''.join(rows))
    with open(out, 'w') as fh:
        fh.write(html)
    print(os.path.abspath(out))


if __name__ == '__main__':
    main()
