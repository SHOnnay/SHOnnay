#!/usr/bin/env python3
"""Add motion to the static cover + gear art from gen/src/ and write them to assets/.

Cover: rays turn slowly, mascot bobs (it already blinks), SHIP IT! wiggles, burst pulses.
All motion stops for viewers with prefers-reduced-motion.
"""
import os, re
from common import HERE, REDUCED, write

src = open(os.path.join(HERE, "src", "cover.svg")).read()

# 1. wrap the 24 ray wedges (centre 725,134) in a rotating group
rays = re.findall(r'<path d="M725,134 L[^"]+" fill="#[0-9A-F]+"/>', src)
assert len(rays) == 24, len(rays)
start, end = src.index(rays[0]), src.index(rays[-1]) + len(rays[-1])
src = src[:start] + '<g class="rays">' + src[start:end] + "</g>" + src[end:]

# 2. mascot bob, 3. SHIP IT! wiggle, 4. burst pulse
for old, cls in [('<g transform="translate(650 97) rotate(-8)">', "bob"),
                 ('<g transform="rotate(9 799 78)">', "wig")]:
    assert src.count(old) == 1, old
    src = src.replace(old, f'<g class="{cls}">' + old, 1)
    # close the wrapper right after the original group closes: find its matching </g>
    i = src.index(old) + len(old)
    depth = 1
    for m in re.finditer(r"<g[\s>]|</g>", src[i:]):
        depth += -1 if m.group() == "</g>" else 1
        if depth == 0:
            j = i + m.end()
            src = src[:j] + "</g>" + src[j:]
            break
src = re.sub(r'(<polygon points="853\.0,178\.0)', r'<polygon class="pulse" style="transform-origin:739px 178px" points="853.0,178.0', src, 1).replace(
    '<polygon class="pulse" style="transform-origin:739px 178px" points="853.0,178.0 853.0,178.0', '<polygon class="pulse" style="transform-origin:739px 178px" points="853.0,178.0')

css = ("<style>.rays{transform-origin:725px 134px;animation:r 80s linear infinite}"
       ".bob{animation:bob 3s ease-in-out infinite}"
       ".wig{transform-origin:804px 75px;animation:wig 1.6s ease-in-out infinite}"
       ".pulse{animation:pl 2.4s ease-in-out infinite}"
       "@keyframes r{to{transform:rotate(360deg)}}@keyframes bob{50%{transform:translateY(-6px)}}"
       "@keyframes wig{0%,100%{transform:rotate(0)}50%{transform:rotate(-6deg) scale(1.05)}}"
       "@keyframes pl{50%{transform:scale(1.05)}}" + REDUCED + "</style>")
src = src.replace("<defs>", css + "<defs>", 1)
write("cover.svg", src)
write("gear.svg", open(os.path.join(HERE, "src", "gear.svg")).read())
