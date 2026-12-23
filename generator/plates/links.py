from __future__ import annotations

from generator.motion import Motion
from generator.plates.panel import bloom, loop, ramp, shell
from generator.svg import comet, num, path_def, star, star_defs
from generator.typeset import Typesetter

WIDTH, HEIGHT, PAD = 264, 68, 10


def render(item: dict, theme, index: int = 0, motion: bool = True) -> str:
    mo, ts = Motion(motion), Typesetter()
    w, h = WIDTH - 2 * PAD, HEIGHT - 2 * PAD
    d = loop(PAD, PAD, w, h, h / 2)
    a, b, c = "#7c5cff", "#2fb8ff", "#35e0b8"
    defs = [star_defs(theme), path_def("p0", d),
            ramp("rim", ((0, a, 1), (.5, b, 1), (1, c, 1)), y2="0"),
            ramp("fill", ((0, a, ".34"), (.6, b, ".12"), (1, c, ".2")), y2="0")]
    middle = HEIGHT / 2
    body = [f'<path d="{d}" fill="{theme.bg}"/><path d="{d}" fill="url(#fill)"/>',
            bloom(d, mo, -index * 2),
            comet("p0", theme, mo, cycle=9, start=1.2 + index * 1.5, tail=.12, scale=.85),
            f'<g transform="translate({PAD + 27} {num(middle)})">{star(12, "now", theme, mo, phase=index * .8, scale=.62)}</g>',
            ts.line(PAD + 48, middle + 6.5, item["label"], 20, theme.ink, "medium"),
            ts.line(WIDTH - PAD - 22, middle + 5.5, item["note"], 13.5, theme.mute, "italic", anchor="end")]
    defs.append(ts.defs())
    return shell(WIDTH, HEIGHT, "".join(body), f"{item['label']}: {item['note']}", "".join(defs), mo)
