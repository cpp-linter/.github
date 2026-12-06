"""Build the cpp-linter status marks from the logo (../../icon.png).

passed = the logo: amber ring + green brush check.
warned / failed = the same ring with an amber "!" or a red brush X that
breaks out of the ring's gap where the logo's check does.
row-* = the glyph alone on the same ink tile, for table rows and inline use.

Refinements over the first set:
- one shared box for all heading marks, every glyph inside a safe margin;
- row glyphs scaled to the same optical size and centred on their visual mass;
- heavier strokes so the marks hold at 20-24 px, at 1x as well as 2x;
- tile in a cool ink close to the site's (#181C23) with a faint light rim, so it reads on
  GitHub's dark theme too.

Run: python3 make_marks.py  (needs numpy and Pillow)
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
SS = 4
INK = (0x18, 0x1C, 0x23)
RIM = (255, 255, 255, 36)  # about 14% white
GOLD = (0xF8, 0xC4, 0x18)
GREEN = (0x48, 0xB8, 0x88)
RED = (0xEC, 0x5B, 0x52)


def logo_layers():
    logo = np.array(Image.open(HERE / "../../icon.png").convert("RGBA")).astype(float)
    r, g, a = logo[..., 0], logo[..., 1], logo[..., 3]
    goldness = np.clip((r - g) / 60.0, 0, 1)
    check = a * (1 - goldness)
    check[(goldness > 0.15) | (a < 80)] = 0  # no amber fringe left on the check
    return a * goldness, check


def layer(alpha, color, grow=0):
    im = np.zeros(alpha.shape + (4,), np.uint8)
    im[..., :3] = color
    im[..., 3] = np.clip(alpha, 0, 255).astype(np.uint8)
    img = Image.fromarray(im, "RGBA")
    if grow:
        a = img.getchannel("A").filter(ImageFilter.MaxFilter(grow * 2 + 1)).filter(ImageFilter.GaussianBlur(0.8))
        img.putalpha(a)
    return img


def spline(pts, n=32):
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = (np.array(P[j], float) for j in (i - 1, i, i + 1, i + 2))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-1], float))
    return np.array(out)


def brush(w0, wm, w1, peak):
    def width(t):
        if t < peak:
            return w0 + (wm - w0) * math.sin(t / peak * math.pi / 2)
        return wm + (w1 - wm) * ((t - peak) / (1 - peak)) ** 1.4
    return width


def stroke(draw, pts, width, color):
    c = spline(pts)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]
    t = s / s[-1]
    left, right = [], []
    for i in range(len(c)):
        d = c[min(i + 1, len(c) - 1)] - c[max(i - 1, 0)]
        d /= np.linalg.norm(d) + 1e-9
        n = np.array([-d[1], d[0]]) * width(t[i]) / 2
        left.append(c[i] + n)
        right.append(c[i] - n)
    draw.polygon([tuple(p * SS) for p in left + right[::-1]], fill=color)
    for i in (0, len(c) - 1):
        w = width(t[i]) / 2 * SS
        x, y = c[i] * SS
        draw.ellipse([x - w, y - w, x + w, y + w], fill=color)


def drawn(fn):
    im = Image.new("RGBA", (400 * SS, 400 * SS), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im))
    return im.resize((400, 400), Image.LANCZOS)


def bang(d):
    # heavier than before: reads as "!" at 20 px
    col = GOLD + (255,)
    stroke(d, [(282, 72), (256, 140), (228, 206)], brush(52, 54, 30, 0.2), col)
    x, y, r = 210, 262, 29
    d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=col)


def cross(d):
    col = RED + (255,)
    stroke(d, [(150, 140), (204, 202), (254, 262)], brush(34, 48, 32, 0.45), col)
    stroke(d, [(152, 274), (234, 177), (322, 72)], brush(44, 48, 18, 0.3), col)


def bbox(img, thr=40):
    a = np.array(img.getchannel("A"))
    ys, xs = np.where(a > thr)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def compose(parts):
    canvas = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    for p in parts:
        canvas = Image.alpha_composite(canvas, p)
    return canvas


def mass_centre(img):
    a = np.array(img.getchannel("A")).astype(float)
    ys, xs = np.indices(a.shape)
    return (xs * a).sum() / a.sum(), (ys * a).sum() / a.sum()


def tile(art, out, scale, centre):
    """Place `art` (400px canvas) on a tile `out` px wide: `scale` maps art px to
    tile px (of an 8x supersampled tile), `centre` is the art point put at the tile centre."""
    big = out * 8
    base = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, big - 1, big - 1], radius=big * 0.24, fill=255)
    base.paste(Image.new("RGBA", (big, big), INK + (255,)), (0, 0), mask)
    # faint rim, inside the tile, about 1 css px wide at display size
    rim = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    w = max(1, big // 48)  # about half a css px at display size
    ImageDraw.Draw(rim).rounded_rectangle([w / 2, w / 2, big - 1 - w / 2, big - 1 - w / 2],
                                          radius=big * 0.24 - w / 2, outline=RIM, width=w)
    base.alpha_composite(rim)
    s = scale * 8
    art = art.resize((int(400 * s), int(400 * s)), Image.LANCZOS)
    cx, cy = centre
    base.alpha_composite(art, (int(big / 2 - cx * s), int(big / 2 - cy * s)))
    return base.resize((out, out), Image.LANCZOS)


def fit(boxes, out, content):
    x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes)
    x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
    side = max(x1 - x0, y1 - y0)
    return out * content / side, ((x0 + x1) / 2, (y0 + y1) / 2)


def main(outdir=HERE):
    ring_a, check_a = logo_layers()
    ring = layer(ring_a, GOLD, grow=2)
    check = layer(check_a, GREEN, grow=3)
    glyphs = {"passed": check, "warned": drawn(bang), "failed": drawn(cross)}

    # heading marks: one shared box, so the ring sits in the same place in all three
    heads = {n: compose([ring, g]) for n, g in glyphs.items()}
    scale, centre = fit([bbox(h) for h in heads.values()], 96, 0.80)
    for n, h in heads.items():
        tile(h, 96, scale, centre).save(outdir / f"{n}.png")

    # row marks: same optical size. Size by the square root of the bbox area
    # (a tall thin "!" gets the same visual weight as the wide check), capped so
    # nothing comes closer than ~14% to the edge; centre on the visual mass.
    for n, g in glyphs.items():
        x0, y0, x1, y1 = bbox(g)
        w, h = x1 - x0, y1 - y0
        target = 80 * 0.68  # px of sqrt(area)
        s = min(target / math.sqrt(w * h), 80 * 0.76 / max(w, h))
        mx, my = mass_centre(g)
        bx, by = (x0 + x1) / 2, (y0 + y1) / 2
        c = (0.5 * mx + 0.5 * bx, 0.5 * my + 0.5 * by)
        tile(g, 80, s, c).save(outdir / f"row-{n}.png")


if __name__ == "__main__":
    main()
