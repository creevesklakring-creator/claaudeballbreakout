T = lambda i: SENT[i][0]
RD = (160, 32, 62); BK = (20, 20, 20); MS = (238, 200, 174); BH = (196, 150, 92); BD = (172, 124, 74); CR = (252, 250, 240); CS = (214, 214, 204); GN = (70, 160, 70); OP = (74, 130, 180)
CHARS['tm'] = player('85', MS, RD, numcol=WHITE, stroke=BK, pants=WHITE, hair=BH, style='short', beard='none', big=True, trim=WHITE)
CHARS['ts'] = player('', MS, MS, stroke=MS, pants=WHITE, hair=BH, style='short', beard='none', big=True, trim=MS)
CHARS['tr'] = civ((212, 164, 130), hair=(50, 38, 28), style='short', beard='full', outfit='polo')
CHARS['o1'] = player('72', (120, 80, 58), RD, numcol=WHITE, stroke=BK, pants=WHITE, hair=(24, 17, 12), beard='full', big=True, trim=WHITE); CHARS['o2'] = player('66', (232, 194, 168), RD, numcol=WHITE, stroke=BK, pants=WHITE, hair=(120, 78, 44), beard='full', big=True, trim=WHITE); CHARS['o3'] = player('58', (196, 146, 110), RD, numcol=WHITE, stroke=BK, pants=WHITE, hair=(40, 28, 20), beard='stubble', big=True, trim=WHITE)
CHARS['ml'] = coach((234, 196, 170), BK, hair=(66, 46, 32), style='short', beard='stubble'); CHARS['r1'] = player('49', (126, 84, 60), RD, numcol=WHITE, stroke=BK, pants=WHITE, hair=(24, 17, 12), trim=WHITE); CHARS['r2'] = player('41', (236, 200, 174), RD, numcol=WHITE, stroke=BK, pants=WHITE, hair=(150, 100, 56), style='swoop', trim=WHITE)
CHARS['x1'] = player('33', (222, 180, 150), OP, numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(90, 60, 40), beard='stubble'); CHARS['x2'] = player('90', (112, 74, 52), OP, numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(24, 17, 12), beard='full', big=True)
SCENES = [dict(k='intro', t=0.0, title='THE SOUR CREAM'), dict(k='rec', t=T(1), title='ARIZONA'), dict(k='plop', t=T(2), title='ONE HOT DAY'), dict(k='sniff', t=T(3), title='THE TRAINER'), dict(k='dip', t=T(5), title='THE TASTE TEST'), dict(k='run', t=T(7), title='SIDE EFFECTS'), dict(k='line', t=T(8), title='THE LINE'),
 dict(k='sauna', t=T(10), title='THE SYSTEM'), dict(k='pits', t=T(12), title='THE MENU'), dict(k='chive', t=T(14), title='THE MYSTERY'), dict(k='potato', t=T(15), title='BEFORE KICKOFF'), dict(k='score', t=T(16), title='KICKOFF'), dict(k='hurd', t=T(18), title='THE GUARD'), dict(k='coach', t=T(19), title='MIKE LAFLEUR'),
 dict(k='store', t=T(20), title='THE COPYCATS'), dict(k='deo', t=T(22), title='FOR THE CITY'), dict(k='cold', t=T(23), title='THE FREEZE'), dict(k='hug', t=T(25), title='THE FIX'), dict(k='outro', t=T(26), title='YOU DECIDE')]
ST = stadium(RD, (255, 182, 18)); LR = lockerroom(RD); OF = office_bg()
DS = grad((250, 190, 110), (255, 226, 170)); d_ = ImageDraw.Draw(DS); d_.ellipse((780, 700, 1000, 920), fill=(255, 236, 130)); d_.polygon([(0, 1250), (220, 1040), (420, 1250)], fill=(206, 120, 80)); d_.polygon([(500, 1250), (800, 1080), (1080, 1250)], fill=(190, 104, 72)); d_.rectangle((0, 1250, W, H), fill=(70, 150, 76)); [d_.line((0, 1320 + i * 110, W, 1320 + i * 110), fill=(235, 242, 235), width=7) for i in range(6)]
SA = grad((190, 130, 78), (140, 90, 52)); d_ = ImageDraw.Draw(SA); [d_.line((0, y, W, y), fill=(116, 72, 40), width=7) for y in range(80, H, 110)]; d_.rectangle((0, 1640, W, H), fill=(112, 70, 40))
SN = stadium(RD, (255, 182, 18)); d_ = ImageDraw.Draw(SN); d_.rectangle((0, 1250, W, H), fill=(236, 242, 248)); [d_.line((0, 1330 + i * 110, W, 1330 + i * 110), fill=(205, 216, 228), width=7) for i in range(6)]
BG = {s['k']: (DS if s['k'] in ('plop', 'sniff', 'dip', 'run', 'line') else SA if s['k'] in ('sauna', 'pits') else LR if s['k'] in ('chive', 'potato', 'deo') else OF if s['k'] == 'coach' else SN if s['k'] in ('cold', 'hug') else ST) for s in SCENES}
def dol(d, x, y, s=1.0, chive=False):
    for a, b, r in ((-46, 8, 44), (46, 8, 44), (0, 12, 50), (-20, -22, 38), (22, -26, 34), (0, -58, 22)): d.ellipse((x + (a - r) * s - 5, y + (b - r * .78) * s - 5, x + (a + r) * s + 5, y + (b + r * .78) * s + 5), fill=(120, 120, 112))
    for a, b, r in ((-46, 8, 44), (46, 8, 44), (0, 12, 50), (-20, -22, 38), (22, -26, 34), (0, -58, 22)): d.ellipse((x + (a - r) * s, y + (b - r * .78) * s, x + (a + r) * s, y + (b + r * .78) * s), fill=CR)
    d.arc((x - 50 * s, y - 20 * s, x + 40 * s, y + 36 * s), 20, 150, fill=CS, width=max(3, int(8 * s)))
    if chive: [d.line((x + a * s, y + b * s, x + (a + 13) * s, y + (b - 9) * s), fill=GN, width=max(4, int(9 * s))) for a, b in ((-60, 4), (-26, -24), (4, 10), (34, -18), (58, 14), (-4, -50))]
def chip(d, x, y, s=1.0, cream=False): d.polygon([(x - 60 * s, y - 40 * s), (x + 64 * s, y - 30 * s), (x - 4 * s, y + 70 * s)], fill=(245, 196, 84), outline=(130, 86, 20)); [d.ellipse((x + a * s, y + b * s, x + (a + 9) * s, y + (b + 9) * s), fill=(206, 146, 44)) for a, b in ((-28, -22), (14, -14), (-4, 20))]; dol(d, x, y + 50 * s, .42 * s) if cream else None
def bucket(d, x, y, s=1.0, lab=None, f=1.0, chive=False):
    d.ellipse((x - 92 * s, y - 130 * s, x + 92 * s, y - 80 * s), fill=CR if f > 0 else (90, 94, 104), outline=BK, width=6); d.polygon([(x - 92 * s, y - 105 * s), (x + 92 * s, y - 105 * s), (x + 70 * s, y + 60 * s), (x - 70 * s, y + 60 * s)], fill=(150, 156, 170), outline=BK); d.ellipse((x - 92 * s, y - 130 * s, x + 92 * s, y - 80 * s), fill=CR if f > 0 else (90, 94, 104), outline=BK, width=6)
    if chive: [d.line((x - 60 * s + i * 26 * s, y - 100 * s + (i % 2) * 10, x - 44 * s + i * 26 * s, y - 112 * s + (i % 2) * 10), fill=GN, width=8) for i in range(5)]
    if lab: text(d, (x, y - 20 * s), lab, F(FA, int(44 * s)), fill=BK, stroke=0)
def tater(d, x, y, s=1.0, top=True): d.ellipse((x - 150 * s, y - 70 * s, x + 150 * s, y + 80 * s), fill=(168, 116, 66), outline=BK, width=7); d.ellipse((x - 96 * s, y - 62 * s, x + 96 * s, y + 8 * s), fill=(250, 226, 140)); dol(d, x, y - 48 * s, .9 * s, True) if top else None
def hairm(d, x, fb, sc):
    hx, hy, S = sp(x, fb, sc, 450, 330)
    for s_ in (-1, 1): d.polygon([(hx + s_ * 176 * S, hy - 60 * S), (hx + s_ * 214 * S, hy + 20 * S), (hx + s_ * 208 * S, hy + 170 * S), (hx + s_ * 176 * S, hy + 130 * S)], fill=BD)
    for i in range(15): a = math.radians(206 + i * 9.2); r = 196 * S; X, Y = hx + math.cos(a) * r, hy + math.sin(a) * r; q = a + (.5 if i % 2 else -.3); L = (50 + 18 * (i % 3)) * S; d.polygon([(X - 24 * S, Y + 20 * S), (X + 24 * S, Y + 20 * S), (X + math.cos(q) * L, Y + math.sin(q) * L)], fill=(BH if i % 2 else (216, 172, 112)))
    for i in range(6): X = hx + (-110 + i * 42) * S; d.polygon([(X - 20 * S, hy - 110 * S), (X + 22 * S, hy - 110 * S), (X - 8 * S + (i % 2) * 14 * S, hy - 62 * S)], fill=BH)
def TM(img, x, sc=0.6, fb=None, up=False, shirt=True, t=0, flow=False, chive=True, eyes='normal', mouth='smile', angle=0):
    fb = FB if fb is None else fb; key = ('tm' if shirt else 'ts') + ('_n' if up else ''); d = P(img, key, x, sc, fb=fb, eyes=eyes, mouth=mouth); S = sc * 1.25; q = lambda a, b: sp(x, fb, sc, a, b)[:2]
    if up:
        c_ = RD if shirt else MS
        for s_ in (-1, 1):
            X0, Y0 = q(450 + s_ * 160 - 44, 580); X1, Y1 = q(450 + s_ * 160 + 44, 872); bgc = img.getpixel((int(min(W - 5, max(4, q(450 + s_ * 235, 700)[0]))), int(min(H - 5, Y0 + 40))))
            a0, b0 = q(450 + s_ * 150, 610); a1, b1 = q(450 + s_ * 300, 470); a2, b2 = q(450 + s_ * 300, 270)
            d.line([(a0, b0), (a1, b1), (a2, b2)], fill=BK, width=int(92 * S), joint='curve'); d.line([(a0, b0), (a1, b1), (a2, b2)], fill=c_, width=int(78 * S), joint='curve'); d.ellipse((a2 - 46 * S, b2 - 50 * S, a2 + 46 * S, b2 + 40 * S), fill=MS, outline=BK, width=5)
            pa, pb = q(450 + s_ * 190, 640)
            if flow: dol(d, pa, pb + 10 * S, .62 * S, chive and s_ == 1); [d.ellipse((pa - 20 * S, pb + 40 * S + ((t * .8 + i / 3) % 1) * 250 * S, pa + 20 * S, pb + 82 * S + ((t * .8 + i / 3) % 1) * 250 * S), fill=CR, outline=(150, 150, 140), width=3) for i in range(3)]
    hairm(d, x, fb, sc); a, b = q(450, 330); R = 205 * S
    d.chord((a - R * .93, b - 20 * S, a + R * .93, b + R + 12 * S), 22, 158, fill=BD); d.chord((a - R * .62, b + 20 * S, a + R * .62, b + R - 44 * S), 12, 168, fill=MS); d.line([(a - 62 * S, b + 106 * S), (a, b + 88 * S), (a + 62 * S, b + 106 * S)], fill=BD, width=int(16 * S)); eyes_mouth(d, a, b + 10 * S, 2.0 * S, eyes, mouth)
    return d
_src = open('/home/claude/hf112/base4.py').read(); _b = _src[_src.index('def draw_char('):_src.index('_SP = {}')]
_b = _b.replace("    # arms\n    for sx in (-1, 1):", "    # arms\n    for sx in (() if who.endswith('_n') else (-1, 1)):").replace("        for sx in (-1, 1):\n            ax = cx + sx * (bw / 2 + 10); d.rectangle(", "        for sx in (() if who.endswith('_n') else (-1, 1)):\n            ax = cx + sx * (bw / 2 + 10); d.rectangle(")
assert _b.count("who.endswith('_n')") == 2
exec(_b)
for k_ in ('tm', 'ts'): CHARS[k_ + '_n'] = CHARS[k_]
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        n = t > 4.9
        if n: tater(d, 840, 1620, 1.1)
        d = TM(img, 350 if n else 540, 0.6, up=t > 1.6, flow=t > 1.6, t=t, mouth='laugh' if t > 3 else 'smile'); label(d, "CARDINALS FUEL" if n else "WARM SOUR CREAM" if t > 1.6 else "TREY MCBRIDE", WHITE, 860, 90)
    elif k == 'rec': P(img, 'o2', 200, 0.48, mouth='flat', eyes='up'); P(img, 'o1', 880, 0.48, mouth='flat', eyes='side_l'); d = ImageDraw.Draw(img); d = TM(img, 540, 0.54, mouth='flat'); counter(d, "4 WINS, NO HOPE", (255, 110, 110), 870, 760)
    elif k == 'plop':
        n = u > 2.9; m = u > 1.7; d = TM(img, 540, 0.62, up=m, flow=n, t=t, mouth='o' if n else 'smile', eyes='wide' if n else 'normal')
        if u > 4.4: dol(d, 430, 1840, 1.0); burst(d, 830, 1640, 1.2, "PLOP")
        sweat(d, 540, FB, .62, t) if not n else None; label(d, "ONTO HIS CLEATS" if u > 4.4 else "WHAT IS THAT" if n else "JUST STRETCHING", WHITE, 850, 88)
    elif k == 'sniff': n = int(t >= T(4)); d = P(img, 'tr', 320, 0.6, mouth='smug' if n else 'o', eyes='side_r'); dol(d, 800, 1780, 1.5); stink(d, 800, 1640, t, (240, 240, 235)); (d.rounded_rectangle((560, 1180, 800, 1500), 16, fill=(230, 60, 50), outline=BK, width=7), text(d, (680, 1250), "CHIPS", F(FA, 80), fill=WHITE, stroke=0), chip(d, 680, 1390, .9)) if n else None; label(d, ["HE SNIFFED IT", "POCKET CHIPS"][n], WHITE, 850, 92)
    elif k == 'dip':
        n = int(t >= T(6)); d = P(img, 'tr', 400, 0.62, mouth='yell' if n else 'smile', eyes='wide' if n else 'side_r'); chip(d, 800 if not n else 430, 1380 if not n else 1500, 1.3 if not n else .7, True); label(d, ["HE DIPPED ONE", "HE ATE IT"][n], WHITE, 850, 92)
    elif k == 'run':
        for i, c_ in enumerate(('o1', 'o2', 'o3')): P(img, c_, 130 + i * 190 - u * 60, 0.4, fb=1640, angle=-8, mouth='yell', eyes='wide')
        d = P(img, 'tr', 560 + u * 130, 0.56, fb=FB - abs(math.sin(t * 13)) * 30, angle=-14, mouth='laugh'); speedlines(d, 380 + u * 100, 1560, t); label(d, "OUTRAN THE WHOLE TEAM", WHITE, 850, 84)
    elif k == 'line':
        n = int(t >= T(9)); s0 = 0 if n else 1
        for i, c_ in enumerate(('o3', 'o1', 'o2')): x = 150 + i * 190 + (min(1, (t - T(9)) / 1.5) * 60 if n else 0); P(img, c_, x, 0.46, fb=1800, mouth='o' if s0 else 'smile', eyes='wide' if s0 else 'side_r'); d = ImageDraw.Draw(img); chip(d, x + 60, 1610, .55) if n else None
        d = TM(img, 880, 0.52, up=False, mouth='flat', eyes='side_l'); label(d, ["EVERYBODY FROZE", "SINGLE FILE"][n], WHITE, 850, 92)
    elif k == 'sauna':
        n = int(t >= T(11)); d = TM(img, 540, 0.58, up=bool(n), flow=bool(n), shirt=False, t=t, fb=1800, mouth='smug' if n else 'smile', eyes='sleep' if n else 'normal'); d.rounded_rectangle((430, 1590, 650, 1800), 16, fill=WHITE, outline=BK, width=6)
        if n: P(img, 'r1', 120, 0.42, fb=1880, mouth='flat', eyes='side_r'); d = P(img, 'r2', 960, 0.42, fb=1880, mouth='flat', eyes='side_l'); bucket(d, 345, 1760, .9); bucket(d, 735, 1760, .9, chive=True)
        [d.line([(x + math.sin(j * .8 + t * 3) * 16, 1120 - j * 26) for j in range(8)], fill=(255, 240, 225), width=9) for x in (120, 940)]; label(d, ["THERE WAS A SYSTEM", "ONE HOUR A DAY"][n] if not n else "ARMS UP, BUCKETS OUT", WHITE, 830, 84)
    elif k == 'pits': n = int(t >= T(13)); bucket(d, 290, 1560, 2.2, "REGULAR"); text(d, (290, 1760), "LEFT PIT", F(FL, 60)); (bucket(d, 790, 1560, 2.2, "CHIVE", chive=True), text(d, (790, 1760), "RIGHT PIT", F(FL, 60))) if n else text(d, (790, 1500), "?", F(FL, 260), fill=(255, 220, 90)); label(d, ["LEFT: REGULAR", "RIGHT: CHIVE"][n], WHITE, 850, 92)
    elif k == 'chive': P(img, 'tr', 240, 0.52, mouth='flat', eyes='side_r'); d = TM(img, 800, 0.54, mouth='flat', eyes='up'); bucket(d, 525, 1740, 1.0, "CHIVE", chive=True); text(d, (525, 1430), "?", F(FL, 220), fill=(255, 220, 90)); label(d, "NOBODY KNOWS", WHITE, 850, 92)
    elif k == 'potato':
        n = u > 2.2; d = P(img, 'o1', 260, 0.54, mouth='laugh'); d = P(img, 'o2', 820, 0.54, mouth='laugh'); tater(d, 540, 1640, 1.05, n); dol(d, 540, 1300 + min(1, max(0, (u - 1.5) / .7)) * 290, .95, True) if 1.5 < u <= 2.2 else None; stink(d, 540, 1490, t, (255, 245, 235)) if n else None; label(d, "ONE WARM SCOOP" if n else "BAKED POTATO NIGHT", WHITE, 850, 88)
    elif k == 'score': n = int(t >= T(17)); d = TM(img, 330, 0.56, mouth='laugh'); P(img, 'o3', 790, 0.54, mouth='laugh', arm_up=True); ball(img, 930, 1080, 1.0, 20); d = ImageDraw.Draw(img); counter(d, ["PLAY 1: TOUCHDOWN", "PLAY 2: TOUCHDOWN"][n], (120, 230, 120), 850, 820)
    elif k == 'hurd': q = min(1, u / 1.7); d = P(img, 'x1', 560, 0.46, fb=1870, mouth='yell', eyes='up'); d = P(img, 'o2', 160 + 720 * q, 0.56, fb=1760 - math.sin(q * 3.14) * 420, angle=-12, mouth='laugh', arm_up=True); label(d, "300 POUNDS, AIRBORNE", WHITE, 800, 84)
    elif k == 'coach':
        n = u > 2.1; d = P(img, 'ml', 240, 0.54, mouth='laugh' if n else 'flat', eyes='side_r'); d.rectangle((430, 1080, 1030, 1640), fill=WHITE, outline=BK, width=12); text(d, (730, 1150), "GAME PLAN", F(FA, 70), fill=BK, stroke=0); [d.line((490, 1240 + i * 56, 960 - (i % 2) * 90, 1240 + i * 56), fill=(150, 156, 170), width=9) for i in range(3)]; d.line((460, 1200, 1000, 1400), fill=(215, 40, 45), width=18); d.line((1000, 1200, 460, 1400), fill=(215, 40, 45), width=18)
        if n: text(d, (730, 1520), "MORE POTATOES", F(FL, 64), fill=(215, 40, 45), stroke=0)
        label(d, "NEW GAME PLAN" if n else "CROSSED IT ALL OUT", WHITE, 850, 88)
    elif k == 'store':
        n = int(t >= T(21))
        if n: P(img, 'x1', 270, 0.5, fb=1880, angle=80, mouth='yell', eyes='wide'); P(img, 'x2', 760, 0.5, fb=1800, angle=-76, mouth='yell', eyes='wide'); d = ImageDraw.Draw(img)
        else: d = P(img, 'x1', 230, 0.52, mouth='smile', eyes='side_r'); d = P(img, 'x2', 850, 0.52, mouth='smile', eyes='side_l'); d.rounded_rectangle((430, 1380, 650, 1640), 20, fill=WHITE, outline=BK, width=7); d.rectangle((418, 1350, 662, 1400), fill=(60, 110, 190), outline=BK, width=6); text(d, (540, 1480), "STORE", F(FA, 62), fill=(60, 110, 190), stroke=0); text(d, (540, 1560), "BOUGHT", F(FA, 62), fill=(60, 110, 190), stroke=0)
        label(d, ["STORE BOUGHT", "CRAMPS"][n], WHITE if not n else (255, 110, 110), 850, 96)
    elif k == 'deo': d = TM(img, 310, 0.58, mouth='smug'); d.rounded_rectangle((700, 1240, 900, 1640), 40, fill=(90, 150, 210), outline=BK, width=8); d.rounded_rectangle((716, 1150, 884, 1260), 40, fill=WHITE, outline=BK, width=7); d.ellipse((610, 1170, 990, 1640), outline=(220, 30, 40), width=34); d.line((680, 1570, 920, 1240), fill=(220, 30, 40), width=34); label(d, "NO MORE DEODORANT", WHITE, 850, 88)
    elif k == 'cold':
        n = int(t >= T(24)); d = TM(img, 540 + 5 * math.sin(t * 30), 0.6, up=not n, t=t, mouth='flat' if n else 'o', eyes='wide' if not n else 'normal')
        if not n:
            for s_ in (-1, 1): X, Y, S = sp(540, FB, .6, 450 + s_ * 190, 640); dol(d, X, Y + 8, .5); [d.polygon([(X - 34 + i * 26, Y + 20), (X - 12 + i * 26, Y + 20), (X - 23 + i * 26, Y + 110 + (i % 2) * 50)], fill=(200, 232, 250), outline=(120, 160, 190)) for i in range(3)]
        snow(d, t, 80); counter(d, "0 - 3 SINCE THE FREEZE", (255, 110, 110), 850, 860) if n else label(d, "FROZEN SOLID", (190, 230, 255), 850, 96)
    elif k == 'hug':
        n = u > 1.9
        for c_, x, a_ in (('o3', 120, -10), ('r1', 960, 10)): P(img, c_, x, 0.46, fb=1780, angle=a_, mouth='smile')
        d = ImageDraw.Draw(img); d = TM(img, 540, 0.58, t=t, mouth='laugh' if n else 'smile', eyes='sleep'); P(img, 'o1', 250, 0.5, angle=-14, mouth='smile', eyes='sleep'); P(img, 'o2', 830, 0.5, angle=14, mouth='smile', eyes='sleep'); d = ImageDraw.Draw(img)
        if n: dol(d, 540, 1830, 1.1, True)
        snow(d, t, 50); label(d, "HE'S WARM AGAIN" if n else "TEAM HUG", (255, 225, 90) if n else WHITE, 850, 92)
    elif k == 'outro': tater(d, 820, 1650, 1.2); d = TM(img, 330, 0.52, mouth='smug'); vote2(d, "WOULD YOU TAKE THE SCOOP?", "YES", "NO")
