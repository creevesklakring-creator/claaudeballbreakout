"""Shared pieces for The Ball League renderers: background, header, labels, video writer, league lookups."""
import json, math, os, subprocess, sys
import numpy as np
import cairo
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, HERE)
import formats as F          # noqa: E402  (write_audio, win_banner)
import render_duel as rd     # noqa: E402  (text, fit_text, hexc, lighten)
import chars as C            # noqa: E402

W, H, FPS = 1080, 1920, 60
YELLOW = (255, 212, 59, 255)
LEAGUE = os.path.join(HERE, "league.json")


def to_surface(im):
    a = np.array(im.convert("RGBA")).astype(np.float32)
    a[..., :3] *= a[..., 3:4] / 255
    bgra = a[..., [2, 1, 0, 3]].astype(np.uint8).copy()
    return cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4), bgra


def col01(name, lift=.05):
    return tuple(v / 255 for v in rd.lighten(rd.hexc(C.ROSTER[name]["color"]), lift)[:3])


# ---------------- league lookups ----------------
def league():
    try:
        return json.load(open(LEAGUE))
    except Exception:
        return {"records": {}, "champion": None}


def record_str(name, lg=None):
    lg = lg or league()
    r = lg.get("records", {}).get(name, {"w": 0, "l": 0})
    return f"{r.get('w', 0)}-{r.get('l', 0)}"


def champion(lg=None):
    return (lg or league()).get("champion")


# ---------------- static background + header ----------------
def background(arena, title, rules, names=None, show_records=True, shape="rect", rule_y=300):
    """Dark navy page, faint grid, glowing arena outline. Header: title, faces + names (+records), rule line."""
    lg = league(); champ = champion(lg)
    bg = Image.new("RGBA", (W, H), (9, 11, 20, 255))
    d = ImageDraw.Draw(bg)
    for y in range(0, H, 60):
        d.line((0, y, W, y), fill=(20, 26, 44, 255), width=1)
    for x in range(0, W, 60):
        d.line((x, 0, x, H), fill=(20, 26, 44, 255), width=1)
    # glow around arena
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    x0, y0, x1, y1 = arena
    if shape == "open":
        pass
    elif shape == "circle":
        cx, cy, rr = (x0 + x1) / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) / 2
        gd.ellipse((cx - rr - 6, cy - rr - 6, cx + rr + 6, cy + rr + 6), outline=(90, 140, 255, 255), width=18)
    else:
        gd.rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), outline=(90, 140, 255, 255), width=18)
    glow = glow.filter(ImageFilter.GaussianBlur(14))
    bg.alpha_composite(glow)
    d = ImageDraw.Draw(bg)
    if shape == "open":
        pass
    elif shape == "circle":
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(13, 16, 28, 255))
        d.ellipse((cx - rr - 4, cy - rr - 4, cx + rr + 4, cy + rr + 4), outline=(225, 232, 255, 255), width=6)
    else:
        d.rectangle(arena, fill=(13, 16, 28, 255))
        d.rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), outline=(225, 232, 255, 255), width=6)
    rd.text(d, (W // 2, 225), title, rd.fit_text(title, 840, 62), YELLOW, stroke=8, sfill=(0, 0, 0, 255))
    rule_y = max(rule_y, 290)
    y_rule = rule_y
    if names and len(names) == 2:
        faces = [C.pil_face(n, 60, crown=(n == champ)) for n in names]
        # crop the transparent padding so faces sit tight next to the names
        faces = [f.crop((f.width // 2 - 64, f.height // 2 - 64 - (34 if n == champ else 0), f.width // 2 + 64, f.height // 2 + 64)) for f, n in zip(faces, names)]
        faces = [f.resize((128, 128)) for f in faces]
        lc = rd.lighten(rd.hexc(C.ROSTER[names[0]]["color"]), .15); rc = rd.lighten(rd.hexc(C.ROSTER[names[1]]["color"]), .15)
        rd.versus_line(d, 308, names[0], names[1], lc, rc, maxw=840, faces=faces, canvas=bg)
        if show_records and all(n in lg.get("records", {}) for n in names):  # roster only; flags/brands have no record
            r0, r1 = record_str(names[0], lg), record_str(names[1], lg)
            rd.text(d, (W // 2, 368), f"{r0}   RECORD   {r1}", 32, (200, 210, 235, 255), stroke=5, sfill=(0, 0, 0, 255))
        y_rule = 428
    rd.text(d, (W // 2, y_rule), rules, rd.fit_text(rules, 840, 34), (255, 255, 255, 255), stroke=6, sfill=(0, 0, 0, 255))
    return bg


class Labels:
    def __init__(self):
        self.c = {}

    def __call__(self, s, size, col=(255, 255, 255, 255), w=400, anchor="mm"):
        key = (s, size, col, w, anchor)
        if key not in self.c:
            im = Image.new("RGBA", (w, int(size * 1.8)), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
            x = {"mm": w // 2, "lm": 10, "rm": w - 10}[anchor]
            rd.text(dd, (x, int(size * .9)), s, size, col, anchor=anchor, stroke=6, sfill=(0, 0, 0, 255))
            self.c[key] = to_surface(im)
        return self.c[key][0]

    def put(self, cr, s, size, cx, cy, col=(255, 255, 255, 255), w=400, alpha=1.0):
        sf = self(s, size, col, w)
        cr.set_source_surface(sf, cx - w / 2, cy - size * .9); cr.paint_with_alpha(alpha)


def win_surfaces(name, end_line):
    sp = C.spec(name)
    out = []
    for k in range(9):
        im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        F.win_banner(dd, k, 0, sp, end_line, y=130)
        out.append(to_surface(im))
    return out


class Video:
    """Pipe BGRA frames from a cairo surface into ffmpeg with the pre-mixed wav."""

    def __init__(self, out, sounds, total_frames):
        self.wav = out.replace(".mp4", ".wav")
        F.write_audio(self.wav, [(int(a), b, c) for a, b, c in sounds], dur=total_frames / FPS)
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                                   "-i", "-", "-i", self.wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                                   "-c:a", "aac", "-b:a", "192k", "-t", str(total_frames / FPS), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        self.cr = cairo.Context(self.surf); self.cr.set_antialias(cairo.ANTIALIAS_BEST)

    def push(self):
        self.surf.flush(); self.p.stdin.write(bytes(self.surf.get_data()))

    def close(self):
        self.p.stdin.close(); self.p.wait(); os.remove(self.wav)


class Particles:
    def __init__(self, seed=5):
        import random
        self.r = random.Random(seed); self.p = []

    def burst(self, x, y, col, n=20, s=(2, 8), life=(12, 26), grav=0.0):
        for _ in range(n):
            a = self.r.uniform(0, 6.283); v = self.r.uniform(*s)
            self.p.append([x, y, math.cos(a) * v, math.sin(a) * v, self.r.randint(*life), col, grav])

    def confetti(self, x, y, cols, n=160):
        for _ in range(n):
            a = self.r.uniform(0, 6.283); v = self.r.uniform(4, 20)
            self.p.append([x, y, math.cos(a) * v, math.sin(a) * v - 5, self.r.randint(25, 55), self.r.choice(cols), .45])

    def draw(self, cr):
        keep = []
        for q in self.p:
            q[0] += q[2]; q[1] += q[3]; q[3] += q[6]
            if not q[6]:
                q[2] *= .95; q[3] *= .95
            q[4] -= 1
            if q[4] > 0:
                cr.set_source_rgba(*q[5], min(1, q[4] / 12)); cr.arc(q[0], q[1], 3.5, 0, 6.283); cr.fill(); keep.append(q)
        self.p = keep


def winner_finale(cr, f_since, name, arena, wins, crown=True):
    """Big winner ball pops in the middle of the arena, banner above."""
    k = f_since; sc = min(1.0, k / 16); sc = sc * (1.15 - .15 * sc)
    cx, cy = (arena[0] + arena[2]) / 2, (arena[1] + arena[3]) / 2
    if sc > 0:
        cr.save(); cr.translate(cx, cy); cr.scale(sc, sc)
        C.paint(cr, name, 0, 0, 190, "happy", (0, 0), crown=crown)
        cr.restore()
    cr.set_source_rgb(9 / 255, 11 / 255, 20 / 255); cr.rectangle(0, 240, W, 218); cr.fill()
    cr.set_source_surface(wins[min(8, k // 2)][0], 0, 220); cr.paint()


def end_line(cfg, winner, loser=None):
    """League games: 'BLAZE MOVES TO 5-2'. Otherwise the config's end_line."""
    if cfg.get("end_line"):
        return cfg["end_line"]
    if cfg.get("league") and loser:
        r = league().get("records", {}).get(winner, {"w": 0, "l": 0})
        return f"{winner} MOVES TO {r.get('w', 0) + 1}-{r.get('l', 0)}  |  WHO'S NEXT?"
    return "WHO DID YOU PICK? COMMENT IT"


def setup(cfg, names):
    """Register flag / name balls from the config so every renderer can draw them like roster characters.
    Real-person name balls (kind label with "person": true) are refused in sword formats."""
    ents = cfg.get("entities", {})
    for n in names:
        C.register(n, ents.get(n))
        if ents.get(n, {}).get("person") and cfg.get("sword"):
            raise SystemExit(f"{n} is a real person: use turf, race or escape, never swords")
