"""The Ball League roster: 8 original characters, drawn in cairo (no image files, no real people, no IP).
Every character has identical physics. They differ only in look and name; the drama comes from the standings.

draw_char(cr, name, x, y, r, mood="neutral", look=(0, 0), crown=False)
  mood: neutral | happy | hurt | ko
  look: direction the eyes point (usually the ball's velocity)
char_surface(name, r, mood, look, crown) -> cached cairo surface (2r+pad square, centered)
"""
import math
import cairo

ROSTER = {
    "BLAZE":  {"color": "#FF4A3D", "dark": "#8E1A12", "acc": "flame"},
    "TIDE":   {"color": "#2F8CFF", "dark": "#0F3F86", "acc": "wave"},
    "ZAP":    {"color": "#FFD23B", "dark": "#8A6A00", "acc": "bolt"},
    "MOSS":   {"color": "#36D27A", "dark": "#0E6A38", "acc": "sprout"},
    "DUKE":   {"color": "#9B5CFF", "dark": "#47208F", "acc": "tophat"},
    "COCO":   {"color": "#E0893E", "dark": "#7A3E10", "acc": "stache"},
    "FROST":  {"color": "#79E6FF", "dark": "#1C7F99", "acc": "shades"},
    "PEBBLE": {"color": "#A7B0BA", "dark": "#4A525C", "acc": "bandage"},
}
NAMES = list(ROSTER)


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def spec(name, **kw):
    """Spec dict compatible with the sports renderers' header/banner helpers."""
    d = {"kind": "char", "name": name, "color": ROSTER[name]["color"], "win_text": f"{name} WINS!"}
    d.update(kw)
    return d


def _eye(cr, x, y, er, look, mood, brow=0.0):
    if mood == "ko":
        cr.set_source_rgb(.08, .08, .1); cr.set_line_width(er * .45); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        cr.move_to(x - er * .7, y - er * .7); cr.line_to(x + er * .7, y + er * .7)
        cr.move_to(x + er * .7, y - er * .7); cr.line_to(x - er * .7, y + er * .7); cr.stroke()
        return
    if mood == "hurt":  # squeezed shut: > <
        cr.set_source_rgb(.08, .08, .1); cr.set_line_width(er * .42); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        s = -1 if brow >= 0 else 1
        cr.move_to(x - s * er * .8, y - er * .6); cr.line_to(x + s * er * .5, y); cr.line_to(x - s * er * .8, y + er * .6); cr.stroke()
        return
    cr.set_source_rgb(1, 1, 1); cr.save(); cr.translate(x, y); cr.scale(1, 1.15); cr.arc(0, 0, er, 0, 2 * math.pi); cr.restore(); cr.fill()
    lx, ly = look
    n = math.hypot(lx, ly)
    if n > 1e-6:
        lx, ly = lx / n, ly / n
    px, py = x + lx * er * .42, y + ly * er * .48
    cr.set_source_rgb(.06, .06, .09); cr.arc(px, py, er * .55, 0, 2 * math.pi); cr.fill()
    cr.set_source_rgb(1, 1, 1); cr.arc(px - er * .18, py - er * .2, er * .17, 0, 2 * math.pi); cr.fill()
    if mood == "happy":  # lower lid curve so the eyes "smile"
        pass


def _mouth(cr, x, y, r, mood):
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "happy":
        cr.move_to(x - r * .32, y - r * .04)
        cr.curve_to(x - r * .22, y + r * .32, x + r * .22, y + r * .32, x + r * .32, y - r * .04)
        cr.close_path(); cr.set_source_rgb(.18, .04, .06); cr.fill_preserve()
        cr.set_source_rgb(.06, .06, .09); cr.set_line_width(r * .05); cr.stroke()
        cr.set_source_rgb(1, .45, .5); cr.arc(x, y + r * .16, r * .09, math.pi, 2 * math.pi); cr.fill()
    elif mood == "hurt":
        cr.set_source_rgb(.06, .06, .09); cr.set_line_width(r * .07)
        cr.move_to(x - r * .26, y + r * .1)
        for k in range(1, 5):
            cr.line_to(x - r * .26 + k * r * .13, y + r * (.02 if k % 2 else .1))
        cr.stroke()
    elif mood == "ko":
        cr.set_source_rgb(.06, .06, .09); cr.arc(x, y + r * .08, r * .1, 0, 2 * math.pi); cr.fill()
    else:
        cr.set_source_rgb(.06, .06, .09); cr.set_line_width(r * .07)
        cr.arc(x, y - r * .12, r * .22, math.radians(35), math.radians(145)); cr.stroke()


def _accessory(cr, kind, x, y, r, base, dark):
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == "flame":
        for dx, h, c in ((-.28, .55, (1, .55, .1)), (.3, .5, (1, .55, .1)), (0, .78, (1, .35, .1)), (0, .48, (1, .85, .25))):
            bx, by = x + dx * r, y - r * .82
            cr.move_to(bx - r * .2, by + r * .12)
            cr.curve_to(bx - r * .22, by - r * h * .4, bx + r * .02, by - r * h * .6, bx, by - r * h)
            cr.curve_to(bx + r * .06, by - r * h * .55, bx + r * .24, by - r * h * .35, bx + r * .2, by + r * .12)
            cr.close_path(); cr.set_source_rgb(*c); cr.fill()
    elif kind == "wave":
        cr.set_source_rgb(.92, .97, 1)
        cr.move_to(x - r * .55, y - r * .78)
        cr.curve_to(x - r * .3, y - r * 1.25, x + r * .35, y - r * 1.3, x + r * .42, y - r * .9)
        cr.curve_to(x + r * .2, y - r * 1.05, x + r * .02, y - r * .92, x + r * .15, y - r * .78)
        cr.close_path(); cr.fill()
    elif kind == "bolt":
        cr.set_source_rgb(.25, .25, .3); cr.set_line_width(r * .07)
        cr.move_to(x, y - r * .92); cr.line_to(x, y - r * 1.12); cr.stroke()
        pts = [(0, -1.55), (-.2, -1.25), (-.02, -1.25), (-.16, -1.0), (.2, -1.33), (.02, -1.33), (.14, -1.55)]
        cr.move_to(x + pts[0][0] * r, y + pts[0][1] * r)
        for px, py in pts[1:]:
            cr.line_to(x + px * r, y + py * r)
        cr.close_path(); cr.set_source_rgb(1, .95, .4); cr.fill_preserve(); cr.set_source_rgb(.35, .25, 0); cr.set_line_width(r * .04); cr.stroke()
    elif kind == "sprout":
        cr.set_source_rgb(.15, .45, .15); cr.set_line_width(r * .07)
        cr.move_to(x, y - r * .9); cr.curve_to(x, y - r * 1.05, x + r * .03, y - r * 1.12, x, y - r * 1.2); cr.stroke()
        for s in (-1, 1):
            cr.save(); cr.translate(x, y - r * 1.15); cr.rotate(s * .6); cr.scale(1, .55)
            cr.arc(s * r * .24, 0, r * .24, 0, 2 * math.pi); cr.restore()
            cr.set_source_rgb(.5, .95, .35); cr.fill()
    elif kind == "tophat":
        cr.set_line_width(max(1.5, r * .04))
        for rect in ((x - r * .27, y - r * 1.48, r * .54, r * .52), (x - r * .42, y - r * .98, r * .84, r * .12)):
            cr.rectangle(*rect); cr.set_source_rgb(.1, .08, .16); cr.fill_preserve(); cr.set_source_rgb(.85, .8, .95); cr.stroke()
        cr.set_source_rgb(*base); cr.rectangle(x - r * .27, y - r * 1.06, r * .54, r * .1); cr.fill()
    elif kind == "stache":
        cr.set_source_rgb(.22, .1, .04)
        for s in (-1, 1):
            cr.move_to(x, y + r * .1)
            cr.curve_to(x + s * r * .15, y - r * .02, x + s * r * .38, y + r * .0, x + s * r * .46, y + r * .16)
            cr.curve_to(x + s * r * .32, y + r * .14, x + s * r * .15, y + r * .2, x, y + r * .16)
            cr.close_path(); cr.fill()
    elif kind == "bandage":
        cr.save(); cr.translate(x + r * .42, y - r * .58); cr.rotate(-.6)
        cr.rectangle(-r * .26, -r * .09, r * .52, r * .18); cr.set_source_rgb(.98, .86, .7); cr.fill()
        cr.rectangle(-r * .07, -r * .09, r * .14, r * .18); cr.set_source_rgb(.9, .72, .55); cr.fill()
        cr.restore()


def register(name, spec=None):
    """Add a flag or name ball (see entities.py). Roster characters need no registration."""
    if name in ROSTER:
        return True
    import entities
    e = entities.resolve(name, spec)
    if e is None:
        raise SystemExit(f"Unknown ball {name!r}: add it under \"entities\" in the config")
    ROSTER[name] = e
    return True


_bufs = []  # numpy buffers behind cairo surfaces must stay alive


def _np_surface(a):
    """RGBA uint8 numpy array -> premultiplied cairo surface (keeps the buffer alive on the surface object)."""
    import numpy as np
    a = a.astype(np.float32); a[..., :3] *= a[..., 3:4] / 255
    bgra = a[..., [2, 1, 0, 3]].astype(np.uint8).copy()
    s = cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, bgra.shape[1], bgra.shape[0], bgra.shape[1] * 4)
    _bufs.append(bgra)
    return s


_text_cache = {}


def _label_surface(text, r):
    key = (text, int(r))
    if key not in _text_cache:
        import numpy as np, os
        from PIL import Image, ImageDraw, ImageFont
        fp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts", "LilitaOne.ttf")
        S = int(r * 2); words = text.split()
        lines = [text] if len(words) == 1 or len(text) <= 8 else [" ".join(words[:len(words) // 2]), " ".join(words[len(words) // 2:])]
        sz = int(r * .9)
        while sz > 8:
            f = ImageFont.truetype(fp, sz)
            if max(f.getlength(t) for t in lines) <= S * .8 and sz * len(lines) * 1.05 <= S * .7:
                break
            sz -= 1
        im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for k, t in enumerate(lines):
            d.text((S / 2, S / 2 + (k - (len(lines) - 1) / 2) * sz * 1.02), t, font=f, fill=(255, 255, 255, 255), anchor="mm",
                   stroke_width=max(2, sz // 9), stroke_fill=(0, 0, 0, 255))
        _text_cache[key] = _np_surface(np.array(im))
    return _text_cache[key]


def draw_char(cr, name, x, y, r, mood="neutral", look=(0, 0), crown=False):
    c = ROSTER[name]; base = rgb(c["color"]); dark = rgb(c["dark"])
    if c.get("kind") in ("flag", "label", "logo", "logo_png", "photo"):
        cr.save(); cr.arc(x, y, r, 0, 2 * math.pi); cr.clip()
        if c["kind"] == "flag":
            import entities
            px = max(16, int(r * 2 * 1.5))
            fs = _np_surface(entities.flag_rgba(c["code"], px))
            cr.translate(x - r, y - r); cr.scale(2 * r / px, 2 * r / px); cr.set_source_surface(fs, 0, 0); cr.paint()
        elif c["kind"] == "logo_png":
            cr.set_source_rgb(.96, .96, .97); cr.paint()
        elif c["kind"] == "photo":  # real person: Carter's PNG, head crop filling the ball (Dec 9)
            cr.set_source_rgb(*base); cr.paint()
            px = max(16, int(r * 2 * 1.5))
            key = ("photo", c["path"], px)
            if key not in _text_cache:
                import render_duel as _rd
                from PIL import Image as _I
                hd = _rd.head_crop(c["path"]).resize((px, px), _I.LANCZOS)
                import numpy as _np; _text_cache[key] = _np_surface(_np.array(hd))
            cr.translate(x - r, y - r); cr.scale(2 * r / px, 2 * r / px); cr.set_source_surface(_text_cache[key], 0, 0); cr.paint()
        else:
            cr.set_source_rgb(*base); cr.paint()
        cr.restore()
        g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .05, x, y, r * 1.05)
        g.add_color_stop_rgba(0, 1, 1, 1, .35); g.add_color_stop_rgba(.55, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0, .35)
        cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source(g); cr.fill_preserve()
        cr.set_source_rgb(.05, .05, .08); cr.set_line_width(max(2, r * .07)); cr.stroke()
        if c["kind"] == "logo":
            import entities
            px = max(16, int(r * 1.15)); a = entities.logo_rgba(c["slug"], px, c["glyph"])
            ls = _np_surface(a); off = (r * .12 if c.get("face") else 0)
            cr.save(); cr.translate(x - r * .575, y - r * .575 + off); cr.scale(r * 1.15 / px, r * 1.15 / px)
            cr.set_source_surface(ls, 0, 0); cr.paint(); cr.restore()
        if c["kind"] == "logo_png":
            import entities
            px = max(16, int(r * 1.3)); ls = _np_surface(entities.png_rgba(c["path"], px))
            cr.save(); cr.translate(x - r * .65, y - r * .65); cr.scale(r * 1.3 / px, r * 1.3 / px)
            cr.set_source_surface(ls, 0, 0); cr.paint(); cr.restore()
        if c["kind"] == "label":
            ls = _label_surface(c["text"], r)
            cr.set_source_surface(ls, x - r, y - r + (r * .22 if c.get("face") else 0)); cr.paint()
        if c.get("face"):
            er = r * .2
            for sgn in (-1, 1):
                _eye(cr, x + sgn * r * .3, y - r * .18, er, look, mood, brow=sgn)
        if crown:
            draw_crown(cr, x, y - r * 1.12, r * .55)
        return
    # body with soft shading
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r)
    g.add_color_stop_rgb(0, min(1, base[0] * 1.25 + .1), min(1, base[1] * 1.25 + .1), min(1, base[2] * 1.25 + .1))
    g.add_color_stop_rgb(1, *[v * .78 for v in base])
    cr.arc(x, y, r, 0, 2 * math.pi); cr.set_source(g); cr.fill_preserve()
    cr.set_source_rgb(.05, .05, .08); cr.set_line_width(max(2, r * .07)); cr.stroke()
    if c["acc"] in ("flame", "wave", "bolt", "sprout", "tophat"):
        _accessory(cr, c["acc"], x, y, r, base, dark)
    er = r * .2
    ex, ey = r * .3, -r * .12
    if c["acc"] == "shades" and mood not in ("ko",):
        cr.set_source_rgb(.04, .04, .06)
        for s in (-1, 1):
            cr.save(); cr.translate(x + s * ex, y + ey); cr.scale(1, .7); cr.arc(0, 0, er * 1.35, 0, 2 * math.pi); cr.restore(); cr.fill()
        cr.set_line_width(r * .06); cr.move_to(x - ex + er, y + ey - er * .3); cr.line_to(x + ex - er, y + ey - er * .3); cr.stroke()
        cr.set_source_rgba(1, 1, 1, .5)
        for s in (-1, 1):
            cr.arc(x + s * ex - er * .5, y + ey - er * .35, er * .25, 0, 2 * math.pi); cr.fill()
    else:
        for s in (-1, 1):
            _eye(cr, x + s * ex, y + ey, er, look, mood, brow=s)
    # brows: everyone frowns when hurt, BLAZE always looks fired up
    if mood in ("hurt",) or c["acc"] == "flame":
        cr.set_source_rgb(.06, .06, .09); cr.set_line_width(r * .07); cr.set_line_cap(cairo.LINE_CAP_ROUND)
        for s in (-1, 1):
            cr.move_to(x + s * (ex + er * .9), y + ey - er * 1.5); cr.line_to(x + s * (ex - er * .9), y + ey - er * 1.05); cr.stroke()
    _mouth(cr, x, y + r * .35, r, mood)
    if c["acc"] == "stache":
        _accessory(cr, "stache", x, y + r * .08, r, base, dark)
    if c["acc"] == "bandage":
        _accessory(cr, "bandage", x, y, r, base, dark)
    if crown:
        draw_crown(cr, x, y - r * ({"tophat": 1.72, "bolt": 1.8, "flame": 1.62, "sprout": 1.48, "wave": 1.38}.get(c["acc"], 1.12)), r * .55)


def draw_crown(cr, x, y, s):
    pts = [(-1, .45), (-1, -.35), (-.5, .05), (0, -.6), (.5, .05), (1, -.35), (1, .45)]
    cr.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]:
        cr.line_to(x + px * s, y + py * s)
    cr.close_path()
    g = cairo.LinearGradient(x, y - s * .6, x, y + s * .45); g.add_color_stop_rgb(0, 1, .93, .45); g.add_color_stop_rgb(1, .9, .6, .05)
    cr.set_source(g); cr.fill_preserve(); cr.set_source_rgb(.35, .22, 0); cr.set_line_width(max(1.5, s * .08)); cr.stroke()
    for px in (-.5, 0, .5):
        cr.set_source_rgb(.9, .15, .25); cr.arc(x + px * s, y + .18 * s, s * .1, 0, 2 * math.pi); cr.fill()


_cache = {}


def char_surface(name, r, mood="neutral", look=(0, 0), crown=False):
    """Cached surface. Look is quantized to 16 directions (plus centered)."""
    lx, ly = look
    if math.hypot(lx, ly) < 1e-6:
        q = -1
    else:
        q = int(round(math.atan2(ly, lx) / (2 * math.pi) * 16)) % 16
    key = (name, int(r), mood, q, crown)
    if key not in _cache:
        pad = int(r * 1.0)
        S = int(2 * r + 2 * pad)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
        cr = cairo.Context(surf); cr.set_antialias(cairo.ANTIALIAS_BEST)
        lk = (0, 0) if q < 0 else (math.cos(q / 16 * 2 * math.pi), math.sin(q / 16 * 2 * math.pi))
        draw_char(cr, name, S / 2, S / 2, r, mood, lk, crown)
        _cache[key] = (surf, S / 2)
    return _cache[key]


def paint(cr, name, x, y, r, mood="neutral", look=(0, 0), crown=False, alpha=1.0):
    s, h = char_surface(name, r, mood, look, crown)
    cr.set_source_surface(s, x - h, y - h)
    cr.paint_with_alpha(alpha)


def pil_face(name, r, crown=False, mood="happy"):
    """PIL RGBA image of a character (for header lines built with PIL)."""
    from PIL import Image
    s, h = char_surface(name, r, mood, (0, 0), crown)
    s.flush()
    import numpy as np
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, buffer=s.get_data()).copy()
    al = a[..., 3:4].astype(np.float32)
    rgbv = a[..., [2, 1, 0]].astype(np.float32)
    rgbv = np.where(al > 0, rgbv * 255 / np.maximum(al, 1), 0)
    out = np.concatenate([rgbv.clip(0, 255).astype(np.uint8), a[..., 3:4]], 2)
    return Image.fromarray(out, "RGBA")


if __name__ == "__main__":  # contact sheet: python3 physics/chars.py sheet.png
    import sys
    W_, H_ = 1080, 1100
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); cr = cairo.Context(surf)
    cr.set_source_rgb(.06, .07, .1); cr.paint()
    for i, n in enumerate(NAMES):
        for j, m in enumerate(("neutral", "happy", "hurt", "ko")):
            paint(cr, n, 140 + j * 250, 80 + i * 130, 48, m, (1, .3), crown=(i == 0 and j == 1))
    surf.write_to_png(sys.argv[1] if len(sys.argv) > 1 else "sheet.png")
