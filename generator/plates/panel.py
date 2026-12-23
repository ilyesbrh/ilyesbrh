from __future__ import annotations

from generator.svg import esc, num


def loop(x: float, y: float, w: float, h: float, r: float) -> str:
    a = f"A{num(r)} {num(r)} 0 0 1 "
    return (f"M{num(x + r)} {num(y)}H{num(x + w - r)}{a}{num(x + w)} {num(y + r)}V{num(y + h - r)}"
            f"{a}{num(x + w - r)} {num(y + h)}H{num(x + r)}{a}{num(x)} {num(y + h - r)}V{num(y + r)}"
            f"{a}{num(x + r)} {num(y)}Z")


def ramp(gid: str, stops: tuple, x2: str = "1", y2: str = "1") -> str:
    marks = "".join(f'<stop offset="{at}" stop-color="{colour}" stop-opacity="{alpha}"/>' for at, colour, alpha in stops)
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{marks}</linearGradient>'


def pool(gid: str, colour: str, strength: float) -> str:
    return (f'<radialGradient id="{gid}"><stop offset="0" stop-color="{colour}" stop-opacity="{num(strength, 2)}"/>'
            f'<stop offset=".45" stop-color="{colour}" stop-opacity="{num(strength * .36, 2)}"/>'
            f'<stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient>')


def bloom(d: str, motion, delay: float) -> str:
    soft = "".join(f'<path d="{d}" stroke="url(#rim)" stroke-width="{width}" stroke-opacity="{alpha}"/>'
                   for width, alpha in ((17, ".05"), (11, ".08"), (6, ".16")))
    return (f'<g fill="none"{motion.cls("breathe", delay=delay)}>{soft}</g>'
            f'<path d="{d}" fill="none" stroke="url(#rim)" stroke-width="1.3"/>')


def shell(width: int, height: int, body: str, title: str, defs: str, motion) -> str:
    css = motion.css()
    style = f"<style>{css}</style>" if css else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
            f'role="img" aria-labelledby="t"><title id="t">{esc(title)}</title><defs>{defs}{style}</defs>{body}</svg>')
