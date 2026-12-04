"""
Copy this file, one function per picture, then run:
    python3 my_pictures.py <repo>/public/empty-states
and from the repo root: npm run ds:illustrations

The two pictures below rebuild shipped ones (test-runs-empty is close to the
original; tools-empty is the original), so you can diff against the pack.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from netra_illus import Pic, HIGHLIGHT  # noqa: E402


def stopwatch(out):
    # No test runs yet: a stopwatch at zero, ready to start.
    p = Pic('example-stopwatch', 'No test runs yet')
    p.part('<rect x="110" y="44" width="14" height="9" rx="2"/>')          # crown
    p.part('<rect x="143" y="58" width="9" height="7" rx="2" transform="rotate(40 147 61)"/>')
    p.shape('<circle cx="117" cy="92" r="34"/>')                            # case
    p.dark('<circle cx="117" cy="92" r="27"/>')                             # dial
    p.ticks(117, 92, 26, 23)
    p.line('M117 92V74', 2.4, '#8A8A90')                                    # hand at 12
    p.add('<circle cx="117" cy="92" r="3" fill="#8A8A90"/>')
    p.badge(150, 122, 'play')
    return p.write(out)


def toolbox(out):
    # No tools for this agent: an open toolbox with nothing in it yet.
    p = Pic('example-toolbox', 'No tools for this agent')
    p.line('M98 78Q98 62 117 62Q136 62 136 78', 4, '#4A4A4F')               # handle
    p.shape('<path d="M78 94L84 80H150L156 94Z"/>', 'gb')                   # lid, back
    p.shape('<path d="M72 94H162L157 132H77Z"/>')                           # body, front
    p.dark('<rect x="110" y="102" width="14" height="6" rx="2"/>')          # latch slot
    p.dashed('<rect x="128" y="34" width="12" height="40" rx="6" transform="rotate(28 134 54)"/>')  # the missing tool
    return p.write(out)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    for fn in (stopwatch, toolbox):
        print(fn(out))
