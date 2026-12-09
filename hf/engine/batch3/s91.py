T = lambda i: SENT[i][0]
WB = (90, 20, 30); WG = (255, 182, 18); LJ = (28, 28, 32)
CHARS['jh'] = coach((232, 200, 168), LJ, hair=(60, 60, 65), style='swoop', pants=(30, 30, 35))
CHARS['sh'] = player('15', (238, 205, 180), WB, numcol=WHITE, stroke=WG, pants=WG, hair=(70, 45, 28), style='flow', beard='stubble', trim=WG)
CHARS['shs'] = civ((238, 205, 180), hair=(70, 45, 28), style='flow', beard='stubble', outfit='suit')
for i, (sk, hr) in enumerate([((225, 190, 160), (120, 120, 120)), ((120, 82, 58), (30, 25, 20)), ((240, 215, 195), (200, 200, 200)), ((200, 160, 125), (50, 40, 30))]):
    CHARS['bn%d' % i] = civ(sk, hair=hr, outfit='suit')
_P0 = P
def _hpoly(x, fb, sc, pts): return [sp(x, fb, sc, px, py)[:2] for px, py in pts]
def P(img, key, x, sc=0.62, fb=None, **kw):
    fb2 = FB if fb is None else fb; d = _P0(img, key, x, sc, fb=fb2, **kw)
    if key in ('sh', 'shs') and not kw.get('angle', 0):
        HC = (70, 45, 28); HD = (45, 28, 16); S = sp(x, fb2, sc, 0, 0)[2]
        for s2 in (-1, 1):
            q = lambda px, py: (450 + s2 * px, py)
            d.polygon(_hpoly(x, fb2, sc, [q(132, 372), q(160, 352), q(108, 462), q(96, 440)]), fill=(200, 152, 120))
            d.line(_hpoly(x, fb2, sc, [q(150, 345), q(118, 362)]), fill=(252, 228, 210), width=max(2, int(9 * S)))
        out = []
        for i in range(0, 37):
            a = math.radians(170 + i * 200 / 36); out.append((450 + math.cos(a) * 215, 335 + math.sin(a) * 228))
        pts = [(250, 560), (222, 470)] + out + [(678, 470), (650, 560), (628, 540), (612, 470), (618, 330), (588, 245), (520, 200), (450, 222), (380, 200), (312, 245), (282, 330), (288, 470), (272, 540)]
        d.polygon(_hpoly(x, fb2, sc, pts), fill=HC, outline=HD)
        for s2 in (-1, 1):
            line = [sp(x, fb2, sc, 450 + s2 * px, py)[:2] for px, py in ((10, 200), (80, 190), (140, 230), (175, 330), (185, 470))]
            d.line(line, fill=HD, width=max(2, int(6 * S)), joint='curve')
        d.line([sp(x, fb2, sc, 450, py)[:2] for py in (125, 215)], fill=HD, width=max(2, int(6 * S)))
    return d
SCENES = [dict(k='intro', t=0.0, title='THE MATCHMAKER'), dict(k='why', t=T(1), title='THE OBSESSION'), dict(k='side', t=T(2), title='PRESEASON'),
 dict(k='whisper', t=T(3), title='THE VISION'), dict(k='bunker', t=T(4), title='THE BUNKER'), dict(k='folder', t=T(6), title='THE PROPOSAL'),
 dict(k='argue', t=T(8), title='HOUR 9'), dict(k='sweat', t=T(9), title='THE JACKET'), dict(k='gpu', t=T(12), title='THE DEAL'),
 dict(k='ai', t=T(13), title='THE AI'), dict(k='worked', t=T(14), title='IT WORKED'), dict(k='bean', t=T(17), title='EVERY EPISODE'), dict(k='outro', t=T(18), title='YOU DECIDE')]
FIELD = stadium(WB, WG)
def bunker():
    im = grad((20, 22, 28), (8, 8, 12)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(35, 35, 40))
    d.ellipse((140, 1450, 940, 1700), fill=(40, 200, 120)); d.ellipse((160, 1460, 920, 1680), fill=(25, 140, 90)); return im
def stage():
    im = grad((60, 20, 40), (25, 10, 20)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(80, 30, 50))
    for i in range(12): x = 60 + i * 90; d.ellipse((x - 12, 700 + (i % 3) * 40, x + 12, 724 + (i % 3) * 40), fill=(255, 230, 150))
    return im
def den():
    im = grad((70, 60, 80), (40, 35, 45)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(110, 90, 70))
    d.rectangle((160, 700, 920, 1120), fill=(15, 15, 20), outline=(60, 60, 70), width=12); d.rectangle((190, 730, 890, 1090), fill=(120, 40, 70)); return im
BUN = bunker(); STG = stage(); DEN = den()
BG = dict(intro=STG, why=BUN, side=FIELD, whisper=DEN, bunker=BUN, folder=BUN, argue=BUN, sweat=BUN, gpu=BUN, ai=BUN, worked=STG, bean=DEN, outro=STG)
def rose(d, x, y, s=1.0):
    d.line((x, y, x + 10 * s, y + 160 * s), fill=(40, 120, 50), width=int(8 * s)); d.ellipse((x + 10 * s, y + 60 * s, x + 50 * s, y + 85 * s), fill=(60, 150, 60))
    for i in range(3): r = (40 - i * 12) * s; d.ellipse((x - r, y - r, x + r, y + r), fill=[(200, 20, 40), (170, 10, 30), (220, 40, 60)][i], outline=(120, 0, 20), width=2)
def shine(d, cx, fb, sc, t):
    for i in range(4):
        x, y, S = sp(cx, fb, sc, 330 + i * 80, 600 + (i % 2) * 120); d.line((x, y, x + 30 * S, y + 60 * S), fill=(110, 110, 120), width=max(2, int(8 * S)))
def JH(img, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jh', x, sc, fb=fb, **kw); shine(d, x, fb, sc, t); return d
def clip(d, x, y, s=1.0):
    d.rectangle((x - 50 * s, y - 70 * s, x + 50 * s, y + 70 * s), fill=(150, 110, 60), outline=(20, 20, 20), width=4); d.rectangle((x - 40 * s, y - 55 * s, x + 40 * s, y + 60 * s), fill=WHITE)
def folder(d, x, y, s=1.0):
    d.rectangle((x - 180 * s, y - 120 * s, x + 180 * s, y + 120 * s), fill=(220, 190, 120), outline=(120, 90, 40), width=5); text(d, (x, y), "HARTMAN", F(FL, int(60 * s)), fill=(150, 20, 30), stroke=0)
def gpu(d, x, y, s=1.0):
    d.rounded_rectangle((x - 110 * s, y - 40 * s, x + 110 * s, y + 40 * s), int(10 * s), fill=(40, 40, 45), outline=(118, 185, 0), width=5)
    for k in (-1, 1): d.ellipse((x + k * 50 * s - 30 * s, y - 30 * s, x + k * 50 * s + 30 * s, y + 30 * s), outline=(150, 150, 160), width=4)
def beanbag(d, x, y, s=1.0):
    d.ellipse((x - 260 * s, y - 160 * s, x + 260 * s, y + 120 * s), fill=(220, 120, 60), outline=(140, 70, 30), width=6)
def popcorn(d, x, y, s=1.0):
    d.polygon([(x - 60 * s, y - 70 * s), (x + 60 * s, y - 70 * s), (x + 45 * s, y + 70 * s), (x - 45 * s, y + 70 * s)], fill=WHITE, outline=(200, 30, 30))
    for i in range(3): d.rectangle((x - 50 * s + i * 35 * s, y - 70 * s, x - 35 * s + i * 35 * s, y + 70 * s), fill=(220, 40, 40))
    for i in range(7): d.ellipse((x - 60 * s + i * 18 * s, y - 100 * s + (i % 2) * 15 * s, x - 30 * s + i * 18 * s, y - 70 * s + (i % 2) * 15 * s), fill=(255, 245, 200))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'sh', 760, 0.6, mouth='o', eyes='wide'); d = JH(img, 320, 0.6, t=t, mouth='smug', eyes='side_l', arm_up=True); x, y, S = sp(320, FB, 0.6, 680, 200); rose(d, x, y - 40, 1.2)
        label(d, "JENSEN HUANG'S SECRET MISSION", (118, 185, 0), 880, 70)
    elif k == 'why':
        d = JH(img, 540, 0.68, t=t, mouth='flat', eyes='side_l'); text(d, (540, 1050), "???", F(FL, 140), fill=(118, 185, 0), stroke=10)
    elif k == 'side':
        d = P(img, 'sh', 540, 0.68, mouth='smile', eyes='wide', headset=True); clip(d, 690, 1500, 1.3)
        label(d, "3RD STRING QB" if t < T(2) + 4 else "GOLDEN RETRIEVER IN A HEADSET", WG, 880, 70)
    elif k == 'whisper':
        d = JH(img, 540, 0.9, fb=FB + 260, t=t, mouth='o', eyes='wide'); bubble(d, 540, 940, 760, 150, "\"THAT IS THE FACE\nOF AMERICA.\"", 54)
    elif k == 'bunker':
        for i in range(4): d = P(img, 'bn%d' % i, 160 + i * 250, 0.38, fb=1470, mouth='flat', eyes='side_l')
        d = JH(img, 540, 0.5, fb=1900, t=t, mouth='smug'); label(d, "THE UNDERGROUND BUNKER" if t < T(5) else "12 SHADOWY BILLIONAIRES", (118, 185, 0), 880, 70)
    elif k == 'folder':
        for i in range(4): d = P(img, 'bn%d' % i, 160 + i * 250, 0.38, fb=1470, mouth='o', eyes='wide')
        folder(d, 300, 1640, 1.0); d = JH(img, 760, 0.42, fb=1920, t=t, mouth='yell', eyes='angry', arm_up=True)
        if t >= T(7): bubble(d, 540, 900, 620, 140, "\"HE GETS THE ROSES.\"", 56)
        else: text(d, (540, 900), "*SLAM*", F(FL, 100), fill=WHITE, stroke=8)
    elif k == 'argue':
        for i in range(4): d = P(img, 'bn%d' % i, 160 + i * 250, 0.42, fb=1700, mouth='yell', eyes='angry')
        counter(d, "HOURS ARGUING: " + str(min(9, 1 + int((t - T(8)) * 4))), (255, 90, 90), 880, 700)
    elif k == 'sweat':
        d = JH(img, 540, 1.2, fb=FB + 480, t=t, mouth='flat', eyes='sleep'); tears(d, 540, FB + 480, 1.2, t)
        if t < T(10): label(d, "NEVER TOOK OFF THE JACKET", WHITE, 900, 76)
        elif t < T(11):
            label(d, "*SQUEAK* *SQUEAK*", (118, 185, 0), 900, 84)
            for i in range(8): x = 200 + (i * 97) % 700; y = 1300 + (i * 131 + t * 300) % 500; d.ellipse((x - 10, y - 14, x + 10, y + 14), fill=(140, 200, 255))
        else:
            for i in range(4): stink(d, 300 + i * 160, 1350, t + i * 0.3, (180, 200, 140))
            label(d, "SMELLED LIKE A WET CAR SEAT", (180, 200, 140), 900, 70)
    elif k == 'gpu':
        d = JH(img, 300, 0.6, t=t, mouth='laugh', arm_up=True)
        for r in range(4):
            for c in range(2): gpu(d, 660 + c * 250, 1180 + r * 130, 0.9)
        label(d, "1,000,000 FREE GRAPHICS CARDS", (118, 185, 0), 880, 66)
    elif k == 'ai':
        d.rounded_rectangle((180, 820, 900, 1300), 20, fill=(15, 15, 20), outline=(118, 185, 0), width=8)
        rows = ["PICK CONTESTANTS... DONE", "PLAN DATES... DONE", "WRITE SAM'S SPEECHES... DONE"]
        for i, r in enumerate(rows):
            if t >= T(13) + i * 1.4: text(d, (540, 920 + i * 110), r, F(FL, 40), fill=(118, 185, 0), stroke=0)
        d = JH(img, 540, 0.42, fb=1900, t=t, mouth='smug')
    elif k == 'worked':
        d = P(img, 'shs', 540, 0.66, mouth='smile', eyes='wide' if t >= T(16) else 'normal', arm_up=True); x, y, S = sp(540, FB, 0.66, 680, 200); rose(d, x, y - 40, 1.4)
        label(d, "SAM HARTMAN: THE BACHELOR" if t < T(16) else "HE HAS NO IDEA WHY", (255, 120, 150), 880, 70)
    elif k == 'bean':
        beanbag(d, 540, 1700, 1.2); d = JH(img, 540, 0.55, fb=1700, t=t, mouth='o', eyes='sleep'); tears(d, 540, 1700, 0.55, t); popcorn(d, 760, 1480, 1.0)
        rose(d, 300, 820, 1.0); label(d, "SOBBING AT EVERY ROSE CEREMONY", (255, 120, 150), 990, 64)
    elif k == 'outro':
        d = JH(img, 420, 0.55, t=t, mouth='smile'); vote(d, "SHOULD JENSEN HOST THE BACHELOR?")
