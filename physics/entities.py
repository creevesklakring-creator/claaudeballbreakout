"""Non-roster balls for The Ball League page: country flags (countryball style, with eyes) and name balls
(companies, music artists, anything else: the name written on a ball in a color, never a logo or a photo).

A config adds them with an "entities" map, e.g.
  "balls": ["BRAZIL", "ARGENTINA"],
  "entities": {"BRAZIL": {"kind": "flag", "code": "br"}, "ARGENTINA": {"kind": "flag", "code": "ar"}}
  "entities": {"NIKE": {"kind": "label", "color": "#F05A28"}, "ADIDAS": {"kind": "label", "color": "#2F6BFF"}}
Countries can also be named directly ("BRAZIL") without an entities entry if they are in COUNTRIES below.
Label balls get no face by default ("face": true adds eyes). Real people (artists): label balls only, and only in
turf or race (no swords), never photos.
"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FLAGS = os.path.join(os.path.dirname(HERE), "library", "flags")

COUNTRIES = {
    "USA": "us", "CANADA": "ca", "MEXICO": "mx", "BRAZIL": "br", "ARGENTINA": "ar", "COLOMBIA": "co", "CHILE": "cl", "PERU": "pe",
    "URUGUAY": "uy", "JAMAICA": "jm", "CUBA": "cu", "ENGLAND": "gb-eng", "SCOTLAND": "gb-sct", "WALES": "gb-wls", "UK": "gb",
    "IRELAND": "ie", "FRANCE": "fr", "SPAIN": "es", "PORTUGAL": "pt", "ITALY": "it", "GERMANY": "de", "NETHERLANDS": "nl",
    "BELGIUM": "be", "SWITZERLAND": "ch", "AUSTRIA": "at", "POLAND": "pl", "SWEDEN": "se", "NORWAY": "no", "DENMARK": "dk",
    "FINLAND": "fi", "ICELAND": "is", "GREECE": "gr", "TURKEY": "tr", "CROATIA": "hr", "SERBIA": "rs", "UKRAINE": "ua",
    "RUSSIA": "ru", "CZECHIA": "cz", "HUNGARY": "hu", "ROMANIA": "ro", "MOROCCO": "ma", "EGYPT": "eg", "NIGERIA": "ng",
    "GHANA": "gh", "SENEGAL": "sn", "KENYA": "ke", "SOUTH AFRICA": "za", "ETHIOPIA": "et", "SAUDI ARABIA": "sa", "UAE": "ae",
    "QATAR": "qa", "ISRAEL": "il", "IRAN": "ir", "IRAQ": "iq", "INDIA": "in", "PAKISTAN": "pk", "BANGLADESH": "bd", "CHINA": "cn",
    "JAPAN": "jp", "SOUTH KOREA": "kr", "NORTH KOREA": "kp", "VIETNAM": "vn", "THAILAND": "th", "PHILIPPINES": "ph",
    "INDONESIA": "id", "MALAYSIA": "my", "SINGAPORE": "sg", "AUSTRALIA": "au", "NEW ZEALAND": "nz",
}

LOGOS = os.path.join(os.path.dirname(HERE), "library", "logos", "simple")
_logo_index = None


def logo_lookup(name):
    """Find a Simple Icons entry by brand name (case-insensitive, also matches aliases and slugs)."""
    global _logo_index
    if _logo_index is None:
        import json
        idx = json.load(open(os.path.join(LOGOS, "index.json")))
        _logo_index = {}
        for title, e in idx.items():
            for k in [title, e["slug"]] + e.get("aka", []):
                _logo_index.setdefault(k.upper().replace(" ", "").replace("'", "").replace("-", ""), e)
    return _logo_index.get(name.upper().replace(" ", "").replace("'", "").replace("-", ""))


def _lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return .2126 * r + .7152 * g + .0722 * b


def logo_rgba(slug, px, glyph="#FFFFFF"):
    """Simple Icons glyph recolored, px x px RGBA numpy array."""
    key = ("logo", slug, px, glyph)
    if key not in _flag_cache:
        import cairosvg, io
        from PIL import Image
        svg = open(os.path.join(LOGOS, f"{slug}.svg")).read().replace("<svg ", f'<svg fill="{glyph}" ', 1)
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px)
        _flag_cache[key] = np.array(Image.open(io.BytesIO(png)).convert("RGBA"))
    return _flag_cache[key]


_flag_cache = {}


def flag_rgba(code, px):
    """Square crop of the flag, px x px, as an RGBA numpy array (cover-fit, centered)."""
    key = (code, px)
    if key not in _flag_cache:
        import cairosvg, io
        from PIL import Image
        h = px; w = int(px * 4 / 3) + 2
        png = cairosvg.svg2png(url=os.path.join(FLAGS, f"{code}.svg"), output_width=w, output_height=h)
        im = Image.open(io.BytesIO(png)).convert("RGBA")
        x0 = (im.width - px) // 2
        _flag_cache[key] = np.array(im.crop((x0, 0, x0 + px, px)))
    return _flag_cache[key]


def flag_color(code):
    """Most common strong color in the flag (for paint, bars and names)."""
    a = flag_rgba(code, 96)[..., :3].reshape(-1, 3).astype(int)
    q = (a // 32) * 32 + 16
    sat = q.max(1) - q.min(1)
    keep = q[(sat > 60) | (q.max(1) < 200)] if ((sat > 60).sum() > 200) else q
    vals, counts = np.unique(keep, axis=0, return_counts=True)
    r, g, b = vals[counts.argmax()]
    if max(r, g, b) < 90:  # too dark to read on the navy background: lift it
        r, g, b = [min(255, v + 110) for v in (r, g, b)]
    return "#%02X%02X%02X" % (r, g, b)


CUSTOM = os.path.join(os.path.dirname(HERE), "library", "logos", "custom")


def custom_logo(name):
    """Carter's own logo PNGs: library/logos/custom/<name>.png (lowercase, letters and digits only, e.g. walmart.png)."""
    key = "".join(ch for ch in name.lower() if ch.isalnum())
    pth = os.path.join(CUSTOM, f"{key}.png")
    return pth if os.path.exists(pth) else None


VLZ = os.path.join(os.path.dirname(HERE), "library", "logos", "vlz")
_vlz_index = None


def vlz_lookup(name):
    """VectorLogoZone full-color logos (only brands Simple Icons doesn't have)."""
    global _vlz_index
    if _vlz_index is None:
        import json
        idx = json.load(open(os.path.join(VLZ, "index.json")))
        _vlz_index = {}
        for title, e in idx.items():
            for k in (title, e["slug"]):
                _vlz_index.setdefault("".join(ch for ch in k.upper() if ch.isalnum()), e["slug"])
    k = "".join(ch for ch in name.upper() if ch.isalnum())
    return _vlz_index.get(k) or _vlz_index.get(k + "COM")


def svg_png_path(slug, px=512):
    """Render a VectorLogoZone SVG to a cached PNG once, then treat it like a custom PNG logo."""
    out = os.path.join("/tmp", f"vlz_{slug}_{px}.png")
    if not os.path.exists(out):
        import cairosvg
        cairosvg.svg2png(url=os.path.join(VLZ, f"{slug}.svg"), write_to=out, output_width=px, output_height=px)
    return out


def png_rgba(path, px):
    key = ("png", path, px)
    if key not in _flag_cache:
        from PIL import Image
        im = Image.open(path).convert("RGBA"); im.thumbnail((px, px), Image.LANCZOS)
        out = Image.new("RGBA", (px, px), (0, 0, 0, 0)); out.paste(im, ((px - im.width) // 2, (px - im.height) // 2), im)
        _flag_cache[key] = np.array(out)
    return _flag_cache[key]


def resolve(name, spec=None):
    """Return a roster-style entry for a non-roster ball, or None."""
    if spec is None and custom_logo(name):
        spec = {"kind": "logo_png", "path": custom_logo(name)}
    if spec is None and name not in COUNTRIES and not logo_lookup(name) and vlz_lookup(name):
        spec = {"kind": "logo_png", "path": svg_png_path(vlz_lookup(name))}
    if spec is not None and spec.get("kind") == "photo":
        return {"color": spec.get("color", "#2A2F3A"), "dark": spec.get("color", "#2A2F3A"), "acc": None, "kind": "photo",
                "path": spec["path"], "face": False, "person": spec.get("person", True)}
    if spec is not None and spec.get("kind") == "logo_png":
        # full-color logo on a white ball (a colored ball would hide same-colored logos); color = logo's main color for bars/paint
        a = png_rgba(spec["path"], 96)[..., :4].reshape(-1, 4)
        a = a[a[:, 3] > 200][:, :3].astype(int)
        q = (a // 32) * 32 + 16 if len(a) else np.array([[90, 90, 90]])
        sat = q.max(1) - q.min(1); q2 = q[sat > 50] if (sat > 50).sum() > 20 else q
        vals, cnt = np.unique(q2, axis=0, return_counts=True); r, g, b = vals[cnt.argmax()]
        col = spec.get("color") or "#%02X%02X%02X" % (r, g, b)
        return {"color": col, "dark": col, "acc": None, "kind": "logo_png", "path": spec["path"], "face": spec.get("face", False)}
    if spec is None and name in COUNTRIES:
        spec = {"kind": "flag", "code": COUNTRIES[name]}
    if spec is None:
        e = logo_lookup(name)
        if e:
            spec = {"kind": "logo", "slug": e["slug"]}
    if spec is None:
        return None
    if spec["kind"] == "logo":
        e = logo_lookup(spec["slug"]) or {}
        hx = spec.get("color", "#" + e.get("hex", "444444")).lstrip("#")
        ball = hx if 0.1 < _lum(hx) else "2E333B"   # near-black brands (Nike, Adidas) on charcoal
        glyph = "#141414" if _lum(ball) > .62 else "#FFFFFF"  # dark glyph on light balls (McDonald's yellow)
        return {"color": "#" + ball, "dark": "#" + ball, "acc": None, "kind": "logo", "slug": spec["slug"],
                "glyph": glyph, "face": spec.get("face", False)}
    if spec["kind"] == "flag":
        col = spec.get("color") or flag_color(spec["code"])
        return {"color": col, "dark": col, "acc": None, "kind": "flag", "code": spec["code"], "face": spec.get("face", True)}
    return {"color": spec["color"], "dark": spec["color"], "acc": None, "kind": "label",
            "text": spec.get("text", name), "face": spec.get("face", False)}
