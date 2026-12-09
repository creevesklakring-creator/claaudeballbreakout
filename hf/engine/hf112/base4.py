import math, random, subprocess, sys, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 97.88
FA = '/home/claude/hf52/Anton-Regular.ttf'
FL = '/home/claude/hf52/LuckiestGuy-Regular.ttf'
_FC = {}
def F(p, s):
    k = (p, int(s))
    if k not in _FC: _FC[k] = ImageFont.truetype(p, int(s))
    return _FC[k]
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def ease_io(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def pop(t, t0, d=0.25):
    if t < t0: return 0
    x = (t - t0) / d
    return 1 if x >= 1 else ease(x) + 0.25 * math.sin(x * math.pi) * (1 - x)

BLACK = (22, 22, 26); GOLD = (255, 182, 18); WHITE = (250, 250, 250)
SK_AR = (236, 196, 168); SK_MM = (242, 198, 180); SK_DK = (92, 56, 36); SK_J = (225, 185, 160)

def grad(c1, c2):
    im = Image.new('RGB', (1, 256))
    for y in range(256):
        f = y / 255; im.putpixel((0, y), tuple(int(c1[i] + (c2[i] - c1[i]) * f) for i in range(3)))
    return im.resize((W, H)).convert('RGBA')
def outline(im, w=9):
    a = im.getchannel('A'); edge = a.filter(ImageFilter.MaxFilter(w))
    o = Image.new('RGBA', im.size, (10, 10, 15, 255)); o.putalpha(edge); return Image.alpha_composite(o, im)

# ---------------- characters ----------------
CHARS = {
 'hr': dict(skin=(230, 190, 165), hair=(120, 85, 50), hairstyle='short', beard='none', outfit='shirt', num=''),
 'ref': dict(skin=(200, 150, 115), hair=(30, 25, 20), hairstyle='short', beard='none', outfit='ref', num=''),
 'aaron': dict(skin=SK_AR, hair=(95, 65, 40), hairstyle='swoop', beard='stubble', outfit='jersey', num='8'),
 'dk': dict(skin=SK_DK, hair=(20, 15, 12), hairstyle='short', beard='full', outfit='jersey', num='4', big=True),
 'mm': dict(skin=SK_MM, hair=(235, 235, 235), hairstyle='balding', beard='mustache', outfit='polo', num=''),
 'judge': dict(skin=SK_J, hair=(150, 150, 150), hairstyle='balding', beard='none', outfit='robe', num=''),
}
def eyes_mouth(d, cx, cy, s, eyes, mouth):
    for sx in (-1, 1):
        ex = cx + sx * 40 * s
        if eyes == 'sleep':
            d.arc((ex - 22 * s, cy - 10 * s, ex + 22 * s, cy + 22 * s), 20, 160, fill=(20, 20, 20), width=int(7 * s))
            continue
        d.ellipse((ex - 24 * s, cy - 22 * s, ex + 24 * s, cy + 24 * s), fill=(255, 255, 255))
        px, py = {'normal': (3, 3), 'side_r': (11, 2), 'side_l': (-11, 2), 'up': (0, -10), 'angry': (0, 4), 'wide': (0, 0)}.get(eyes, (0, 0))
        r = 8 if eyes == 'wide' else 11
        d.ellipse((ex - r * s + px * s, cy - r * s + py * s, ex + r * s + px * s, cy + r * s + py * s), fill=(15, 15, 15))
        if eyes == 'angry':
            d.line((ex - 26 * s, cy - 40 * s + (sx * 10) * s, ex + 22 * s, cy - 28 * s - (sx * 6) * s), fill=(30, 20, 15), width=int(9 * s))
        else:
            d.line((ex - 24 * s, cy - 38 * s, ex + 22 * s, cy - 36 * s), fill=(30, 20, 15), width=int(7 * s))
    my = cy + 62 * s
    if mouth == 'smile': d.arc((cx - 40 * s, my - 30 * s, cx + 40 * s, my + 18 * s), 15, 165, fill=(60, 20, 15), width=int(8 * s))
    elif mouth == 'laugh':
        d.chord((cx - 46 * s, my - 30 * s, cx + 46 * s, my + 40 * s), 0, 180, fill=(70, 15, 15)); d.rectangle((cx - 36 * s, my + 2 * s, cx + 36 * s, my + 10 * s), fill=(255, 255, 255))
    elif mouth == 'o': d.ellipse((cx - 16 * s, my - 6 * s, cx + 16 * s, my + 30 * s), fill=(70, 15, 15))
    elif mouth == 'yell': d.ellipse((cx - 32 * s, my - 14 * s, cx + 32 * s, my + 40 * s), fill=(70, 15, 15))
    elif mouth == 'flat': d.line((cx - 30 * s, my + 6 * s, cx + 30 * s, my + 6 * s), fill=(60, 20, 15), width=int(8 * s))
    elif mouth == 'smug': d.arc((cx - 40 * s, my - 26 * s, cx + 30 * s, my + 14 * s), 20, 120, fill=(60, 20, 15), width=int(8 * s))

def draw_char(who, eyes='normal', mouth='smile', fur=False, headset=False, sandwich=False, arm_up=False, blush=False):
    c = CHARS[who]; big = c.get('big', False)
    Wc, Hc = 900, 1100
    im = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = Wc // 2
    bw = 300 if big else 260
    top = 560
    sk = c['skin']
    o = c['outfit']
    if o == 'jersey': shirt, pants, shoe = c.get('shirt', BLACK), c.get('pants', GOLD), (20, 20, 20)
    elif o == 'polo': shirt, pants, shoe = BLACK, (60, 60, 65), (30, 30, 30)
    elif o == 'suit': shirt, pants, shoe = (28, 28, 36), (28, 28, 36), (20, 20, 20)
    elif o == 'ref': shirt, pants, shoe = WHITE, (30, 30, 30), (20, 20, 20)
    elif o == 'shirt': shirt, pants, shoe = (170, 200, 235), (60, 60, 70), (40, 30, 25)
    else: shirt, pants, shoe = (20, 20, 25), (20, 20, 25), (20, 20, 20)
    # legs
    for sx in (-1, 1):
        x = cx + sx * bw * 0.25
        if c.get('bball'):
            d.rounded_rectangle((x - 40, top + 400, x + 40, top + 500), 26, fill=sk)
            d.rounded_rectangle((x - 62, top + 320, x + 62, top + 430), 20, fill=pants)
        else: d.rounded_rectangle((x - 48, top + 330, x + 48, top + 500), 30, fill=pants)
        d.rounded_rectangle((x - 60, top + 480, x + 66, top + 530), 22, fill=shoe)
    # torso
    d.rounded_rectangle((cx - bw / 2, top, cx + bw / 2, top + 360), 70, fill=shirt)
    # arms
    for sx in (-1, 1):
        ax = cx + sx * (bw / 2 + 10)
        if arm_up and sx == 1:
            d.rounded_rectangle((ax - 40, top - 220, ax + 40, top + 60), 38, fill=sk if c.get('bball') else shirt)
            d.ellipse((ax - 42, top - 270, ax + 42, top - 190), fill=sk)
        else:
            d.rounded_rectangle((ax - 40, top + 20, ax + 40, top + 260), 38, fill=sk if c.get('bball') else shirt)
            d.ellipse((ax - 40, top + 230, ax + 40, top + 310), fill=sk)
    if o == 'jersey' and c.get('bball'):
        d.polygon([(cx - bw / 2 + 50, top), (cx, top + 70), (cx + bw / 2 - 50, top)], fill=sk)
        d.text((cx, top + 190), c['num'], font=F(FA, 190), fill=c.get('numcol', GOLD), anchor='mm', stroke_width=6, stroke_fill=c.get('numstroke', WHITE))
    elif o == 'jersey':
        for sx in (-1, 1):
            ax = cx + sx * (bw / 2 + 10); d.rectangle((ax - 40, top + 150, ax + 40, top + 170), fill=c.get('trim', GOLD))
        d.text((cx, top + 190), c['num'], font=F(FA, 190), fill=c.get('numcol', GOLD), anchor='mm', stroke_width=6, stroke_fill=c.get('numstroke', WHITE))
    elif o == 'polo':
        d.polygon([(cx - 70, top), (cx, top + 70), (cx + 70, top)], fill=GOLD)
        d.polygon([(cx - 40, top), (cx, top + 45), (cx + 40, top)], fill=sk)
        d.ellipse((cx + 60, top + 80, cx + 110, top + 110), fill=GOLD)
    elif o == 'ref':
        for i in range(-3, 4): d.rectangle((cx + i * 44 - 12, top, cx + i * 44 + 12, top + 360), fill=(20, 20, 20))
    elif o == 'shirt':
        d.polygon([(cx - 18, top + 10), (cx + 18, top + 10), (cx + 26, top + 230), (cx, top + 260), (cx - 26, top + 230)], fill=(170, 30, 40))
    elif o == 'suit':
        d.polygon([(cx - 60, top), (cx, top + 120), (cx + 60, top)], fill=WHITE)
        d.polygon([(cx - 16, top + 20), (cx + 16, top + 20), (cx + 24, top + 220), (cx, top + 250), (cx - 24, top + 220)], fill=c.get('tie', (150, 20, 40)))
    elif o == 'robe':
        d.polygon([(cx - 60, top), (cx, top + 80), (cx + 60, top)], fill=WHITE)
    if fur:
        fc = (120, 80, 45)
        d.rounded_rectangle((cx - bw / 2 - 50, top - 20, cx - 30, top + 440), 60, fill=fc)
        d.rounded_rectangle((cx + 30, top - 20, cx + bw / 2 + 50, top + 440), 60, fill=fc)
        rnd = random.Random(1)
        for _ in range(220):
            x = rnd.choice([rnd.uniform(cx - bw / 2 - 50, cx - 30), rnd.uniform(cx + 30, cx + bw / 2 + 50)]); y = rnd.uniform(top - 20, top + 440)
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(150, 105, 60) if rnd.random() < .5 else (95, 60, 32))
        d.ellipse((cx - bw / 2 - 40, top - 60, cx + bw / 2 + 40, top + 70), fill=(150, 105, 60))
    if sandwich:
        sx_ = cx + bw / 2 + 10; sy = top + 250
        d.rounded_rectangle((sx_ - 70, sy - 30, sx_ + 70, sy + 30), 12, fill=(60, 35, 20))
        d.rectangle((sx_ - 70, sy - 10, sx_ + 70, sy + 10), fill=(250, 245, 235))
        for i in range(6): d.ellipse((sx_ - 60 + i * 22, sy - 24, sx_ - 52 + i * 22, sy - 16), fill=(40, 20, 10))
    # neck + head
    d.rounded_rectangle((cx - 55, top - 80, cx + 55, top + 20), 25, fill=sk)
    hr = 210; hy = top - 230
    for sx in (-1, 1): d.ellipse((cx + sx * 205 - 40, hy - 30, cx + sx * 205 + 40, hy + 60), fill=sk)
    d.ellipse((cx - hr * 0.95, hy - hr, cx + hr * 0.95, hy + hr), fill=sk)
    hc = c['hair']; hs = c['hairstyle']
    if hs == 'swoop':
        d.chord((cx - hr, hy - hr - 20, cx + hr, hy + 60), 180, 360, fill=hc)
        d.polygon([(cx - hr * 0.9, hy - 60), (cx + 40, hy - 150), (cx + hr * 0.9, hy - 70), (cx + hr * 0.9, hy - 120), (cx - hr * 0.9, hy - 110)], fill=hc)
    elif hs == 'short':
        d.chord((cx - hr * 0.98, hy - hr - 12, cx + hr * 0.98, hy + 40), 185, 355, fill=hc)
    elif hs == 'balding':
        for sx in (-1, 1):
            d.chord((cx + sx * hr * 0.55 - 90, hy - 140, cx + sx * hr * 0.55 + 90, hy + 40), 180 if sx < 0 else 270, 270 if sx < 0 else 360, fill=hc)
            d.ellipse((cx + sx * 175 - 45, hy - 110, cx + sx * 175 + 45, hy + 10), fill=hc)
    if c['beard'] == 'stubble':
        d.chord((cx - hr * 0.85, hy - 40, cx + hr * 0.85, hy + hr + 5), 15, 165, fill=tuple(int(v * 0.8) for v in sk))
        d.chord((cx - hr * 0.8, hy - 10, cx + hr * 0.8, hy + hr - 15), 15, 165, fill=sk)
        d.arc((cx - 70, hy + 70, cx + 70, hy + 140), 200, 340, fill=c['hair'], width=14)
    elif c['beard'] == 'full':
        d.chord((cx - hr * 0.92, hy - 20, cx + hr * 0.92, hy + hr + 20), 10, 170, fill=c['hair'])
        d.chord((cx - hr * 0.6, hy + 30, cx + hr * 0.6, hy + hr - 50), 10, 170, fill=sk)
    elif c['beard'] == 'mustache':
        d.ellipse((cx - 85, hy + 75, cx + 85, hy + 125), fill=c['hair'])
    if who == 'mm':
        for sx in (-1, 1): d.ellipse((cx + sx * 110 - 35, hy + 50, cx + sx * 110 + 35, hy + 90), fill=(245, 160, 160))
    if blush:
        for sx in (-1, 1): d.ellipse((cx + sx * 115 - 55, hy + 35, cx + sx * 115 + 55, hy + 105), fill=(235, 70, 80))
    eyes_mouth(d, cx, hy + 10, 2.0, eyes, mouth)
    if c.get('glasses'):
        for sx in (-1, 1): d.rounded_rectangle((cx + sx * 80 - 60, hy - 42, cx + sx * 80 + 60, hy + 62), 22, outline=(25, 25, 30), width=10)
        d.line((cx - 20, hy, cx + 20, hy), fill=(25, 25, 30), width=10)
    if c['beard'] == 'mustache' and mouth not in ('yell', 'laugh', 'o'):
        d.ellipse((cx - 85, hy + 75, cx + 85, hy + 125), fill=c['hair'])
    if headset:
        d.arc((cx - hr - 10, hy - hr - 20, cx + hr + 10, hy + 60), 190, 350, fill=(30, 30, 30), width=22)
        d.rounded_rectangle((cx - hr - 30, hy - 40, cx - hr + 30, hy + 60), 20, fill=(30, 30, 30))
        d.line((cx - hr, hy + 40, cx - 90, hy + 120), fill=(30, 30, 30), width=10)
        d.ellipse((cx - 105, hy + 105, cx - 75, hy + 135), fill=(30, 30, 30))
    if who == 'judge':
        d.rounded_rectangle((cx - 120, hy - 10, cx - 20, hy + 40), 20, outline=(40, 40, 40), width=8)
        d.rounded_rectangle((cx + 20, hy - 10, cx + 120, hy + 40), 20, outline=(40, 40, 40), width=8)
    return outline(im)

_SP = {}
def ch(who, **kw):
    key = (who, tuple(sorted(kw.items())))
    if key not in _SP: _SP[key] = draw_char(who, **kw)
    return _SP[key]
def put(img, im, cx, by, scale=1.0, angle=0, raw=False):
    scale = scale if raw else scale * 1.25
    s = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR) if scale != 1 else im
    if angle: s = s.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(s, (int(cx - s.width / 2), int(by - s.height)))
def head_pos(cx, by, scale): return cx, by - (1100 - (560 - 230)) * scale  # head center y

def text(d, xy, s, f, fill=(255, 255, 255), stroke=8, sfill=(0, 0, 0), anchor='mm'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)
def stamp(img, s, cx, cy, t0, t, color=(220, 30, 40), size=100, angle=-10, t1=None):
    if t < t0 or (t1 is not None and t >= t1): return
    p = ease((t - t0) / 0.22); sc = 2.0 - p
    f = F(FL, size)
    tmp = Image.new('RGBA', (1200, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(tmp)
    bb = d.textbbox((600, 160), s, font=f, anchor='mm')
    d.rounded_rectangle((bb[0] - 28, bb[1] - 24, bb[2] + 28, bb[3] + 24), 20, outline=color + (255,), width=12, fill=(255, 255, 255, 240))
    d.text((600, 160), s, font=f, fill=color + (255,), anchor='mm')
    tmp = tmp.crop(tmp.getbbox())
    tmp = tmp.resize((max(1, int(tmp.width * sc)), max(1, int(tmp.height * sc))), Image.BILINEAR).rotate(angle, expand=True, resample=Image.BICUBIC)
    tmp.putalpha(tmp.getchannel('A').point(lambda v: int(v * min(1, p * 1.6))))
    img.alpha_composite(tmp, (int(cx - tmp.width / 2), int(cy - tmp.height / 2)))
def zzz(d, x, y, t):
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1
        text(d, (x + ph * 90, y - ph * 160), "Z", F(FL, 50 + 40 * ph), fill=(200, 220, 255), stroke=6)
def sandwich_icon(d, x, y, s=1.0):
    d.rounded_rectangle((x - 60 * s, y - 26 * s, x + 60 * s, y + 26 * s), int(10 * s), fill=(60, 35, 20), outline=(255, 220, 160), width=4)
    d.rectangle((x - 60 * s, y - 9 * s, x + 60 * s, y + 9 * s), fill=(250, 245, 235))
    for i in range(5): d.ellipse((x - 48 * s + i * 24 * s, y - 20 * s, x - 42 * s + i * 24 * s, y - 14 * s), fill=(35, 18, 8))


def syl(w):
    w = re.sub(r"[^a-z']", "", w.lower()); return max(1, len(re.findall(r'[aeiouy]+', w)))
