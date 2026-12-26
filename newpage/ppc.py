"""Physics Pop Clash runner. Uses the Sports Ball Breakout renderers with extra ball kinds:
  {"kind":"brand","brand":"Netflix"}          Simple Icons logo, white glyph on the brand color (VectorLogoZone fallback: full color on white)
  {"kind":"flag","code":"br"}                 country flag fills the ball (library/flags/<code>.svg)
  {"kind":"label","text":"HARRY","color":"#7F0909"}   name ball, for FICTIONAL characters only (no drawn likeness)
  {"kind":"face","img":"library/people/x.png","color":"#..."}  real person, ONLY from a PNG Carter sent
  {"kind":"logo","img":...} / {"kind":"player",...}  same as Sports Ball Breakout (team logos, athletes)
Every spec still needs "name", "color" (ring), "win_text".
Usage (repo root): python3 newpage/ppc.py FORMAT config.json out.mp4
FORMAT: turf (2), turf4 (3-4), pop_turf (3-4, plain arena), sword (weapon60, 2-6, no real people), royale (royale60, many),
        ring (ring60), strings (newpage/strings.py style, see README), or any formats.py name (paint_war, ring_break, exit_royale, ...).
"""
import sys, os, io, json, importlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
from PIL import Image, ImageDraw, ImageFont
import render_duel as rd
_orig = rd.make_ball
IDX = None

def brand_png(name, px=900):
    """returns (RGBA image, hex) for a brand name"""
    global IDX
    import cairosvg
    if IDX is None:
        IDX = {}
        for t, e in json.load(open("library/logos/simple/index.json")).items():
            for k in [t, e["slug"]] + e.get("aka", []): IDX.setdefault(k.upper().replace(" ", "").replace("'", "").replace("-", "").replace(".", ""), e)
    k = name.upper().replace(" ", "").replace("'", "").replace("-", "").replace(".", "")
    e = IDX.get(k)
    if e:
        svg = open(f"library/logos/simple/{e['slug']}.svg").read().replace("<svg ", '<svg fill="#FFFFFF" ', 1)
        return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA"), "#" + e["hex"], "simple"
    for f in os.listdir("library/logos/vlz"):
        if f.split(".")[0].replace("-", "").upper() == k:
            return Image.open(io.BytesIO(cairosvg.svg2png(url=f"library/logos/vlz/{f}", output_width=px))).convert("RGBA"), None, "vlz"
    raise SystemExit(f"NO LOGO for {name}: ask Carter for a PNG (library/logos/custom/<name>.png) or pick another")

def make_ball(spec, r):
    k = spec.get("kind")
    if k in ("logo", "player"): return _orig(spec, r)
    S = 3; B = 2 * r * S; col = rd.hexc(spec["color"])
    fill = Image.new("RGBA", (B, B), col)
    if k == "brand":
        cust = f"library/logos/custom/{spec['brand'].lower().replace(' ', '')}.png"
        if os.path.exists(cust): return _orig(dict(spec, kind="logo", img=cust), r)
        im, hx, src = brand_png(spec["brand"])
        if src == "vlz": fill = Image.new("RGBA", (B, B), (250, 250, 250, 255))
        else: fill = Image.new("RGBA", (B, B), rd.hexc(spec.get("ball", hx)))
        im = im.crop(im.getbbox()); sc = B * .56 / max(im.size); im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
        fill.alpha_composite(im, ((B - im.width) // 2, (B - im.height) // 2))
    elif k == "flag":
        import cairosvg
        im = Image.open(io.BytesIO(cairosvg.svg2png(url=f"library/flags/{spec['code']}.svg", output_height=B))).convert("RGBA")
        fill.alpha_composite(im.resize((int(im.width * B / im.height), B), Image.LANCZOS), (-(int(im.width * B / im.height) - B) // 2, 0))
    elif k == "label":
        d = ImageDraw.Draw(fill); t = spec.get("text", spec["name"]); size = int(B * .34)
        f = ImageFont.truetype("fonts/LilitaOne.ttf", size)
        while d.textlength(t, font=f) > B * .8 and size > 20: size -= 4; f = ImageFont.truetype("fonts/LilitaOne.ttf", size)
        d.text((B / 2, B / 2), t, font=f, anchor="mm", fill=rd.hexc(spec.get("text_color", "#FFFFFF")), stroke_width=max(2, size // 12), stroke_fill=(0, 0, 0, 255))
    elif k == "face":
        im = Image.open(spec["img"]).convert("RGBA")
        import facecrop; fsq = None if spec.get("no_facecrop") else facecrop.face_square(spec["img"])   # Dec 26: always center on the detected face
        if fsq is not None: im = fsq
        elif "/pop/" in spec["img"]: pass                 # already prepped by newpage/prep_png.py (transparent, zoomed on the face)
        elif im.getchannel("A").getextrema()[0] > 200:   # solid photo: center square crop, already framed on the face
            s_ = min(im.size); im = im.crop(((im.width - s_) // 2, (im.height - s_) // 2, (im.width + s_) // 2, (im.height + s_) // 2))
        else: im = rd.head_crop(spec["img"])          # cutout PNG
        fill.alpha_composite(im.resize((B, B), Image.LANCZOS))
    else:
        return _orig(spec, r)
    m = Image.new("L", (B, B), 0); ImageDraw.Draw(m).ellipse((0, 0, B - 1, B - 1), fill=255)
    out = Image.new("RGBA", (B, B), (0, 0, 0, 0)); out.paste(fill, (0, 0), m); d = ImageDraw.Draw(out)
    ring = int(B * .055); d.ellipse((ring // 2, ring // 2, B - ring // 2, B - ring // 2), outline=col, width=ring)
    d.ellipse((0, 0, B - 1, B - 1), outline=(12, 22, 40, 255), width=int(B * .025))
    return out.resize((2 * r, 2 * r), Image.LANCZOS)

rd.make_ball = make_ball

# ---- PPC look (Carter, Dec 21: dark, but a different color scheme and font from Sports Ball Breakout)
import numpy as _np
ACCENT = (255, 79, 216, 255)      # hot pink titles (SBB uses yellow)
ACCENT2 = (61, 232, 255, 255)     # cyan
rd.FONT = os.path.join(ROOT, "fonts", "Anton.ttf")
_text = rd.text
def text(d, xy, s, sz, fill, anchor="mm", stroke=6, sfill=(10, 20, 10, 255)):
    if tuple(fill)[:3] == (255, 212, 59): fill = ACCENT
    return _text(d, xy, s, sz, fill, anchor=anchor, stroke=stroke, sfill=(14, 6, 30, 255))
rd.text = text
def ppc_bg(header_h=600):
    """deep violet night with a faint neon grid (replaces courts and fields on this page)"""
    W, H = 1080, 1920
    y = _np.linspace(0, 1, H)[:, None, None]
    top, bot = _np.array([46, 24, 80]), _np.array([30, 16, 54])  # Dec 25: lifted from near-black, it blocked up after TikTok re-encode
    a = (top * (1 - y) + bot * y) * _np.ones((1, W, 1))
    g = _np.zeros((H, W), bool); g[::60, :] = True; g[:, ::60] = True
    a[g] = a[g] * .6 + _np.array([80, 40, 140]) * .4
    im = Image.fromarray(a.astype(_np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    d.rectangle((0, header_h - 8, W, header_h), fill=ACCENT)
    return im, d
MOD = {"turf": "turf60", "turf4": "turf4", "sword": "weapon60", "royale": "royale60", "ring": "ring60", "pop_turf": "pop_turf", "push": "push60"}
if __name__ == "__main__":
    fmt, cfgp, out = sys.argv[1:4]; cfg = json.load(open(cfgp))
    if fmt in ("sword", "royale") and any(s.get("real") or s.get("kind") == "player" for s in cfg.get("players", cfg.get("teams", []))):
        raise SystemExit("No swords on real people")
    import formats as F
    if cfg.get("duration"):   # same as formats.py __main__ (exit royale etc. default to 60 s otherwise)
        F.DUR = int(cfg["duration"]); F.NF = F.FPS * F.DUR; F.TS = F.DUR / 60
    F.court_bg = ppc_bg; F.field_bg = ppc_bg
    m = importlib.import_module(MOD[fmt]) if fmt in MOD else None
    for mod in list(sys.modules.values()):
        if getattr(mod, "make_ball", None) is _orig: mod.make_ball = make_ball
        if getattr(mod, "text", None) is _text: mod.text = text
        for k in ("court_bg", "field_bg"):
            if hasattr(mod, k) and mod is not F and getattr(mod, k).__module__ == "formats": setattr(mod, k, ppc_bg)
    m.main(cfg, out) if m else (F.FORMATS_EXTRA.get(fmt) or getattr(F, fmt))(cfg, out)
