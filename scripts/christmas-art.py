"""Draws the small SVG Christmas pieces in public/season/ (snow drift,
snowflakes, holly). The photo-style art (*.webp) was made in Higgsfield.

Run: python3 scripts/christmas-art.py
Everything is vector, so it stays sharp on every screen and the whole set
weighs less than one product photo. The random seed is fixed, so the art
comes out the same every run.
"""
import math
import os
import random

OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'season')
os.makedirs(OUT, exist_ok=True)

R = random.Random(2026)
GREENS = ['#0e4d27', '#145f31', '#1b723b', '#238546', '#2e9a53']
LIGHTS = ['#ff4d4d', '#ffd23f', '#4dd97a', '#5ab8ff', '#ff8a3d']


def f(n):
    return ('%.1f' % n).rstrip('0').rstrip('.')


def save(name, w, h, body, defs='', style=''):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<defs>{defs}</defs>'
        + (f'<style>{style}</style>' if style else '')
        + body
        + '</svg>'
    )
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
        fh.write(svg)
    print(name, len(svg.encode()), 'bytes')


# Shared gradients ---------------------------------------------------------
BAUBLE_DEFS = (
    '<radialGradient id="bR" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#ff8a8a"/>'
    '<stop offset=".45" stop-color="#e01b2c"/><stop offset="1" stop-color="#7a0612"/></radialGradient>'
    '<radialGradient id="bG" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff3b0"/>'
    '<stop offset=".45" stop-color="#f2b822"/><stop offset="1" stop-color="#8a5a00"/></radialGradient>'
    '<radialGradient id="bB" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#b9d4ff"/>'
    '<stop offset=".45" stop-color="#2e5fd8"/><stop offset="1" stop-color="#14256e"/></radialGradient>'
    '<radialGradient id="glow"><stop offset="0" stop-color="#fff" stop-opacity=".95"/>'
    '<stop offset=".35" stop-color="#fff6c8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0a6"/>'
    '<stop offset=".5" stop-color="#e9b21f"/><stop offset="1" stop-color="#9c6a00"/></linearGradient>'
)


def bauble(x, y, r, fill, cap=True):
    s = ''
    if cap:
        s += f'<rect x="{f(x - r * .28)}" y="{f(y - r - r * .32)}" width="{f(r * .56)}" height="{f(r * .38)}" rx="{f(r * .1)}" fill="url(#gold)"/>'
    s += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="url(#{fill})"/>'
    s += f'<ellipse cx="{f(x - r * .35)}" cy="{f(y - r * .4)}" rx="{f(r * .22)}" ry="{f(r * .14)}" fill="#fff" opacity=".7" transform="rotate(-30 {f(x - r * .35)} {f(y - r * .4)})"/>'
    return s


def light(x, y, color, r=3.2, cls='tw'):
    return (
        f'<g class="{cls}"><circle cx="{f(x)}" cy="{f(y)}" r="{f(r * 3)}" fill="{color}" opacity=".28"/>'
        f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{color}"/>'
        f'<circle cx="{f(x - r * .3)}" cy="{f(y - r * .3)}" r="{f(r * .35)}" fill="#fff" opacity=".8"/></g>'
    )


TWINKLE = (
    '.tw{animation:tw 2.4s ease-in-out infinite}'
    '.tw:nth-of-type(3n){animation-delay:-.8s}.tw:nth-of-type(3n+1){animation-delay:-1.6s}'
    '@keyframes tw{0%,100%{opacity:1}50%{opacity:.35}}'
    '@media (prefers-reduced-motion:reduce){.tw{animation:none}}'
)


def needles_along(points, thick, count_per_seg=26, lmin=7, lmax=13):
    """Pine needles scattered along a poly line."""
    s = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for _ in range(count_per_seg):
            t = R.random()
            x = x0 + (x1 - x0) * t + R.uniform(-2, 2)
            y = y0 + (y1 - y0) * t + R.uniform(-thick, thick)
            a = R.uniform(0, math.tau)
            ln = R.uniform(lmin, lmax)
            c = R.choice(GREENS)
            s.append(
                f'<line x1="{f(x)}" y1="{f(y)}" x2="{f(x + math.cos(a) * ln)}" y2="{f(y + math.sin(a) * ln)}" stroke="{c}"/>'
            )
    return ''.join(s)


# 1. Garland tile: one swag, repeats across the top of the header ----------
def garland():
    W, H = 240, 92
    sag = lambda t: 22 + math.sin(t * math.pi) * 12
    pts = [(i / 24 * W, sag(i / 24)) for i in range(25)]
    body = '<g stroke-linecap="round" stroke-width="3">'
    # dark base band first so there are no gaps
    body += '<path d="M-10 22 Q120 46 250 22" stroke="#0b3f20" stroke-width="24" fill="none"/>'
    R.seed(7)
    body += needles_along(pts, 9, 22, 9, 17)
    body += '</g>'
    # light wire and bulbs
    body += '<path d="M0 30 Q120 62 240 30" stroke="#123" stroke-width="1" fill="none" opacity=".55"/>'
    for i, t in enumerate([.04, .18, .32, .46, .6, .74, .88]):
        x = t * W
        y = (1 - t) ** 2 * 30 + 2 * (1 - t) * t * 62 + t ** 2 * 30
        body += light(x, y + 1, LIGHTS[i % len(LIGHTS)], 3.8)
    # hanging baubles
    body += '<line x1="64" y1="38" x2="64" y2="56" stroke="#c9a43a" stroke-width="1.2"/>'
    body += bauble(64, 68, 11, 'bR')
    body += '<line x1="178" y1="38" x2="178" y2="50" stroke="#c9a43a" stroke-width="1.2"/>'
    body += bauble(178, 60, 9, 'bG')
    body += holly(118, 40, .7)
    save('garland.svg', W, H, body, BAUBLE_DEFS, TWINKLE)


def holly(x, y, s=1.0):
    leaf = 'M0 0 C6 -6 14 -6 20 -2 C17 1 18 4 20 6 C14 7 6 6 0 0Z'
    g = f'<g transform="translate({f(x)} {f(y)}) scale({s})">'
    g += f'<path d="{leaf}" fill="#1f7a3d" transform="rotate(-25)"/>'
    g += f'<path d="{leaf}" fill="#17652f" transform="rotate(200)"/>'
    g += '<circle cx="-2" cy="3" r="4" fill="#d3122a"/><circle cx="4" cy="4" r="4" fill="#e3283b"/><circle cx="1" cy="-2" r="4" fill="#c0101f"/>'
    g += '<circle cx="2.6" cy="2.6" r="1.1" fill="#fff" opacity=".7"/></g>'
    return g


# 2. Bells with a red bow (header corners) --------------------------------
def bells():
    W, H = 150, 150
    d = BAUBLE_DEFS + (
        '<linearGradient id="bell" x1="0" x2="1"><stop offset="0" stop-color="#8a5a00"/>'
        '<stop offset=".35" stop-color="#ffe27a"/><stop offset=".6" stop-color="#e3a91a"/><stop offset="1" stop-color="#7a4d00"/></linearGradient>'
        '<linearGradient id="bow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff3b47"/><stop offset="1" stop-color="#a10b19"/></linearGradient>'
    )

    def bell(cx, cy, rot):
        p = (
            f'M{cx - 8} {cy} C{cx - 10} {cy + 18} {cx - 16} {cy + 30} {cx - 30} {cy + 44} '
            f'L{cx + 30} {cy + 44} C{cx + 16} {cy + 30} {cx + 10} {cy + 18} {cx + 8} {cy} '
            f'C{cx + 8} {cy - 10} {cx - 8} {cy - 10} {cx - 8} {cy}Z'
        )
        g = f'<g transform="rotate({rot} {cx} {cy - 4})">'
        g += f'<path d="{p}" fill="url(#bell)" stroke="#6b4300" stroke-width="1"/>'
        g += f'<ellipse cx="{cx}" cy="{cy + 44}" rx="30" ry="6" fill="#b37d08" stroke="#6b4300" stroke-width="1"/>'
        g += f'<circle cx="{cx}" cy="{cy + 50}" r="6" fill="url(#gold)"/>'
        g += f'<path d="M{cx - 4} {cy + 6} C{cx - 6} {cy + 20} {cx - 12} {cy + 30} {cx - 20} {cy + 38}" stroke="#fff6cc" stroke-width="3" fill="none" opacity=".7" stroke-linecap="round"/>'
        return g + '</g>'

    body = bell(52, 62, 14) + bell(100, 66, -12)
    # ribbon and bow
    body += '<path d="M52 56 L76 30 L100 60" stroke="url(#bow)" stroke-width="6" fill="none" stroke-linecap="round"/>'
    body += '<path d="M76 30 C50 6 40 30 58 34 Z" fill="url(#bow)" stroke="#7a0612" stroke-width="1"/>'
    body += '<path d="M76 30 C102 6 112 30 94 34 Z" fill="url(#bow)" stroke="#7a0612" stroke-width="1"/>'
    body += '<path d="M76 30 L64 58 L70 56 L72 62 Z" fill="#c41424"/><path d="M76 30 L90 56 L84 55 L82 61 Z" fill="#c41424"/>'
    body += '<circle cx="76" cy="30" r="7" fill="#d3172a" stroke="#7a0612" stroke-width="1"/>'
    body += holly(60, 26, .9)
    save('bells.svg', W, H, body, d)


# 3. Santa hat for the corner of the home banner --------------------------
def santa_hat():
    W, H = 220, 170
    d = (
        '<linearGradient id="hr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff4a4a"/>'
        '<stop offset=".6" stop-color="#d0101f"/><stop offset="1" stop-color="#8e0712"/></linearGradient>'
        '<radialGradient id="fur" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#fff"/>'
        '<stop offset=".7" stop-color="#f1f4fb"/><stop offset="1" stop-color="#c9d2e6"/></radialGradient>'
    )
    body = '<path d="M28 128 C40 70 80 28 140 22 C170 20 196 40 200 78 C186 58 168 52 152 60 C140 80 146 110 156 128 Z" fill="url(#hr)"/>'
    body += '<path d="M150 60 C168 52 186 58 200 78 C190 74 176 74 166 82 Z" fill="#8e0712" opacity=".6"/>'
    # fur band: bumpy
    band = 'M18 122 '
    for i in range(9):
        x = 18 + i * 17
        band += f'Q{x + 8} {112 + (i % 2) * 4} {x + 17} {120 + (i % 3)} '
    band += 'L172 150 '
    for i in range(9):
        x = 172 - i * 17
        band += f'Q{x - 8} {160 - (i % 2) * 4} {x - 17} {152 - (i % 3)} '
    band += 'Z'
    body += f'<path d="{band}" fill="url(#fur)"/>'
    body += '<circle cx="200" cy="86" r="17" fill="url(#fur)"/>'
    save('santa-hat.svg', W, H, body, d)


# 4. Decorated tree with gifts (left side art) ---------------------------
def gift(x, y, w, h, box, ribbon, lid=True):
    g = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="2" fill="{box}"/>'
    g += f'<rect x="{f(x + w * .62)}" y="{f(y)}" width="{f(w * .38)}" height="{f(h)}" fill="#000" opacity=".14"/>'
    if lid:
        g += f'<rect x="{f(x - 4)}" y="{f(y - 10)}" width="{f(w + 8)}" height="12" rx="2" fill="{box}"/>'
        g += f'<rect x="{f(x - 4)}" y="{f(y + 1)}" width="{f(w + 8)}" height="3" fill="#000" opacity=".18"/>'
    g += f'<rect x="{f(x + w / 2 - 5)}" y="{f(y - 10)}" width="10" height="{f(h + 10)}" fill="{ribbon}"/>'
    if not lid:
        g += f'<rect x="{f(x)}" y="{f(y + h / 2 - 5)}" width="{f(w)}" height="10" fill="{ribbon}"/>'
    cx, cy = x + w / 2, y - 10
    g += f'<path d="M{f(cx)} {f(cy)} C{f(cx - 26)} {f(cy - 22)} {f(cx - 26)} {f(cy + 2)} {f(cx)} {f(cy)}Z" fill="{ribbon}" stroke="#000" stroke-opacity=".2"/>'
    g += f'<path d="M{f(cx)} {f(cy)} C{f(cx + 26)} {f(cy - 22)} {f(cx + 26)} {f(cy + 2)} {f(cx)} {f(cy)}Z" fill="{ribbon}" stroke="#000" stroke-opacity=".2"/>'
    g += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="4.5" fill="{ribbon}" stroke="#000" stroke-opacity=".25"/>'
    return g


def tree():
    W, H = 320, 520
    d = BAUBLE_DEFS + (
        '<linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#2c9a50"/>'
        '<stop offset=".55" stop-color="#1a733a"/><stop offset="1" stop-color="#0c4422"/></linearGradient>'
        '<radialGradient id="sg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7c2"/>'
        '<stop offset="1" stop-color="#ffd23f" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#dbe6f5"/></linearGradient>'
    )
    cx = 160
    tiers = [(60, 150, 70), (110, 210, 100), (165, 280, 128), (225, 350, 150), (290, 420, 168)]
    body = '<ellipse cx="160" cy="492" rx="150" ry="24" fill="url(#snow)"/>'
    body += '<rect x="146" y="404" width="28" height="56" fill="#6b3d1f"/><rect x="160" y="404" width="14" height="56" fill="#4a2912"/>'
    for top, base, half in reversed(tiers):
        p = f'M{cx} {top - 20} C{cx - half * .3} {top + 20} {cx - half * .7} {base - 30} {cx - half} {base} '
        n = 7
        for i in range(n):
            x0 = cx - half + (2 * half) * i / n
            x1 = cx - half + (2 * half) * (i + 1) / n
            p += f'Q{f((x0 + x1) / 2)} {base + 14} {f(x1)} {base} '
        p += f'C{cx + half * .7} {base - 30} {cx + half * .3} {top + 20} {cx} {top - 20}Z'
        body += f'<path d="{p}" fill="url(#tg)"/>'
        # snow on the tier edge
        sp = f'M{cx - half} {base} '
        for i in range(n):
            x0 = cx - half + (2 * half) * i / n
            x1 = cx - half + (2 * half) * (i + 1) / n
            sp += f'Q{f((x0 + x1) / 2)} {base + 14} {f(x1)} {base} '
        for i in range(n, 0, -1):
            x0 = cx - half + (2 * half) * i / n
            x1 = cx - half + (2 * half) * (i - 1) / n
            sp += f'Q{f((x0 + x1) / 2)} {base + 4} {f(x1)} {base - 4} '
        sp += 'Z'
        body += f'<path d="{sp}" fill="#fff" opacity=".9"/>'
    # lights in swoops
    R.seed(11)
    k = 0
    for top, base, half in tiers:
        y0 = base - 26
        for j in range(6):
            t = (j + .5) / 6
            x = cx - half * .85 + half * 1.7 * t
            y = y0 + math.sin(t * math.pi) * 10 - (half * .4) * (t - .5)
            body += light(x, y, LIGHTS[k % 5], 3.6)
            k += 1
    # baubles
    spots = [(130, 120, 'bR'), (186, 175, 'bG'), (118, 238, 'bB'), (200, 252, 'bR'), (100, 318, 'bG'),
             (166, 300, 'bR'), (226, 322, 'bB'), (88, 392, 'bR'), (150, 380, 'bG'), (238, 396, 'bR'), (150, 205, 'bR')]
    for x, y, c in spots:
        body += bauble(x, y, 10 if y > 250 else 8.5, c)
    # star
    star = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = 30 if i % 2 == 0 else 12
        star.append(f'{f(cx + math.cos(a) * r)},{f(28 + math.sin(a) * r)}')
    body += '<circle cx="160" cy="30" r="48" fill="url(#sg)" class="tw"/>'
    body += f'<polygon points="{" ".join(star)}" fill="url(#gold)" stroke="#9c6a00" stroke-width="1.2"/>'
    # gifts
    body += gift(22, 430, 74, 58, '#d3172a', '#f2c230')
    body += gift(104, 452, 60, 40, '#f2c230', '#c41424')
    body += gift(206, 440, 70, 50, '#1f7a3d', '#e3283b')
    body += gift(262, 466, 46, 30, '#e3283b', '#fff', lid=False)
    save('tree.svg', W, H, body, d, TWINKLE)


# 5. Snowman in a Santa hat with gifts (right side art) -------------------
def snowman():
    W, H = 320, 420
    d = BAUBLE_DEFS + (
        '<radialGradient id="sb" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#fff"/>'
        '<stop offset=".7" stop-color="#eef3fb"/><stop offset="1" stop-color="#b9c7de"/></radialGradient>'
        '<linearGradient id="hr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff4a4a"/>'
        '<stop offset=".6" stop-color="#d0101f"/><stop offset="1" stop-color="#8e0712"/></linearGradient>'
        '<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#dbe6f5"/></linearGradient>'
        '<pattern id="sc" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
        '<rect width="16" height="16" fill="#d3172a"/><rect width="8" height="16" fill="#1f7a3d"/></pattern>'
    )
    body = '<ellipse cx="160" cy="396" rx="156" ry="22" fill="url(#snow)"/>'
    # arms
    body += '<path d="M96 228 L36 182 M56 197 L44 172 M56 197 L30 200" stroke="#5a3418" stroke-width="5" fill="none" stroke-linecap="round"/>'
    body += '<path d="M224 228 L284 180 M264 196 L276 170 M264 196 L292 196" stroke="#5a3418" stroke-width="5" fill="none" stroke-linecap="round"/>'
    body += '<circle cx="160" cy="320" r="78" fill="url(#sb)"/>'
    body += '<circle cx="160" cy="220" r="60" fill="url(#sb)"/>'
    body += '<circle cx="160" cy="128" r="46" fill="url(#sb)"/>'
    for y in (204, 230, 256, 296):
        body += f'<circle cx="160" cy="{y}" r="5.5" fill="#22263a"/>'
    # face
    body += '<circle cx="144" cy="120" r="5" fill="#22263a"/><circle cx="176" cy="120" r="5" fill="#22263a"/>'
    body += '<circle cx="142.5" cy="118.5" r="1.4" fill="#fff"/><circle cx="174.5" cy="118.5" r="1.4" fill="#fff"/>'
    body += '<path d="M160 130 L204 140 L160 140 Z" fill="#f07a1a"/><path d="M160 136 L204 140 L160 140Z" fill="#c45a08"/>'
    for i, t in enumerate([-.9, -.45, 0, .45, .9]):
        body += f'<circle cx="{f(160 + t * 18)}" cy="{f(152 + (1 - t * t) * 6)}" r="2.6" fill="#22263a"/>'
    body += '<circle cx="134" cy="138" r="7" fill="#ff8fa0" opacity=".45"/><circle cx="186" cy="138" r="7" fill="#ff8fa0" opacity=".45"/>'
    # scarf
    body += '<path d="M110 166 Q160 186 210 166 L212 184 Q160 204 108 184 Z" fill="url(#sc)"/>'
    body += '<path d="M180 180 L198 244 L176 246 L166 186 Z" fill="url(#sc)"/>'
    body += '<path d="M176 246 l3 10 m6 -11 l3 10 m4 -11 l3 9" stroke="#d3172a" stroke-width="3"/>'
    # hat
    body += '<path d="M112 98 C118 50 150 26 196 32 C222 36 240 60 238 92 C226 74 210 68 196 76 C188 86 196 96 206 100 Z" fill="url(#hr)"/>'
    body += '<path d="M106 92 Q160 74 214 96 L212 114 Q160 94 106 110 Z" fill="#fff"/>'
    body += '<circle cx="238" cy="96" r="13" fill="#fff"/>'
    # gifts at his feet
    body += gift(14, 344, 66, 52, '#1f7a3d', '#f2c230')
    body += gift(232, 340, 74, 56, '#d3172a', '#f2c230')
    body += gift(82, 370, 44, 30, '#f2c230', '#d3172a', lid=False)
    save('snowman.svg', W, H, body, d)


# 6. Far-off snowy pine forest for the banner background -----------------
def forest():
    W, H = 1200, 260
    R.seed(21)
    body = ''
    for layer, (col, base, hmin, hmax, step) in enumerate([
        ('#c3d4ea', 230, 60, 120, 38),
        ('#a9bfdc', 245, 80, 150, 52),
    ]):
        x = -20
        while x < W + 40:
            h = R.uniform(hmin, hmax)
            w = h * .42
            body += f'<path d="M{f(x)} {f(base - h)} L{f(x + w / 2)} {base} L{f(x - w / 2)} {base}Z" fill="{col}"/>'
            body += f'<path d="M{f(x)} {f(base - h)} L{f(x + w * .14)} {f(base - h * .72)} L{f(x - w * .14)} {f(base - h * .72)}Z" fill="#fff" opacity=".85"/>'
            x += step * R.uniform(.7, 1.2)
    body += f'<rect x="0" y="236" width="{W}" height="24" fill="#eef4fb"/>'
    save('forest.svg', W, H, body, '')


# 7. Snow drift that sits under the banner --------------------------------
def drift():
    W, H = 1200, 90
    p = 'M0 90 L0 40 '
    R.seed(5)
    x = 0
    while x < W:
        nx = x + R.uniform(90, 180)
        p += f'Q{f((x + nx) / 2)} {f(R.uniform(6, 30))} {f(min(nx, W))} {f(R.uniform(34, 48))} '
        x = nx
    p += f'L{W} 90Z'
    d = '<linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>'
    body = f'<path d="{p}" fill="#dfe9f6" transform="translate(0 -6)"/><path d="{p}" fill="url(#dg)"/>'
    save('drift.svg', W, H, body, d)






# 8. Faint snowflakes that sit on the dark banner card -------------------
def flake(x, y, r, op):
    g = f'<g transform="translate({f(x)} {f(y)})" stroke="#fff" stroke-opacity="{op}" stroke-width="2" stroke-linecap="round" fill="none">'
    for i in range(6):
        a = i * math.pi / 3
        ex, ey = math.cos(a) * r, math.sin(a) * r
        g += f'<path d="M0 0L{f(ex)} {f(ey)}"/>'
        for k in (.55,):
            bx, by = ex * k, ey * k
            for s in (-1, 1):
                b = a + s * .6
                g += f'<path d="M{f(bx)} {f(by)}l{f(math.cos(b) * r * .32)} {f(math.sin(b) * r * .32)}"/>'
    return g + '</g>'


def flakes():
    W, H = 420, 320
    body = flake(60, 70, 22, .10) + flake(300, 40, 14, .08) + flake(220, 210, 30, .07) + flake(380, 260, 12, .1) + flake(40, 270, 10, .08)
    save('flakes.svg', W, H, body)


def holly_file():
    save('holly.svg', 60, 44, holly(30, 20, 1.3))


flakes()
holly_file()
