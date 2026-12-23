from __future__ import annotations

import colorsys
from dataclasses import replace

from generator.motion import Motion
from generator.plates.panel import bloom, loop, pool, ramp, shell
from generator.svg import comet, num, path_def, star, star_defs
from generator.typeset import Typesetter, wrap

WIDTH, HEIGHT, PAD, RADIUS = 410, 186, 10, 18


def glow(hue: float, light: float = .68) -> str:
    return "#%02x%02x%02x" % tuple(round(v * 255) for v in colorsys.hls_to_rgb(hue, light, .92))


def render(item: dict, theme, index: int = 0, motion: bool = True) -> str:
    mo, ts = Motion(motion), Typesetter()
    a, b = (glow(h) for h in item["hues"])
    pale = glow(item["hues"][1], .86)
    tint = replace(theme, now=a)
    w, h = WIDTH - 2 * PAD, HEIGHT - 2 * PAD
    d = loop(PAD, PAD, w, h, RADIUS)
    left, right = PAD + 24, WIDTH - PAD - 24
    defs = [star_defs(tint), path_def("p0", d), pool("pa", a, .5), pool("pb", b, .42),
            ramp("rim", ((0, a, 1), (.5, a, ".28"), (1, b, 1))),
            f'<clipPath id="in"><path d="{d}"/></clipPath>']
    body = [f'<path d="{d}" fill="{theme.bg}"/><g clip-path="url(#in)">'
            f'<circle cx="{left}" cy="{PAD}" r="170" fill="url(#pa)"{mo.cls("breathe", delay=-index * 1.6)}/>'
            f'<circle cx="{right}" cy="{HEIGHT - PAD}" r="190" fill="url(#pb)"{mo.cls("breathe", delay=-3 - index * 1.6)}/></g>',
            bloom(d, mo, -index * 1.4),
            comet("p0", tint, mo, cycle=12, start=1.6 + index * 3, tail=.1),
            f'<g transform="translate({left + 8} {PAD + 34})">{star(60, "now", tint, mo, phase=index * .9, scale=.72)}</g>',
            ts.line(left + 32, PAD + 42, item["name"], 27, theme.ink, "medium"),
            ts.line(right, PAD + 41, item["kind"], 14, a, "italic", anchor="end")]
    lines = wrap(item["text"], 15.5, "regular", right - left, max_lines=2)
    body += [ts.line(left, PAD + 77 + k * 21, line, 15.5, theme.ink) for k, line in enumerate(lines)]
    foot = HEIGHT - PAD - 22
    body.append(ts.line(left, foot, item["stack"], 13.5, theme.mute))
    body.append(ts.line(right - 14, foot, item["site"], 13.5, pale, "medium", anchor="end"))
    body.append(f'<path d="M{right - 8} {foot - 1}l7 -7m-5.6 0h5.6v5.6" fill="none" stroke="{pale}" stroke-width="1.5" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    defs.append(ts.defs())
    return shell(WIDTH, HEIGHT, "".join(body), f"{item['name']}: {item['text']}", "".join(defs), mo)
