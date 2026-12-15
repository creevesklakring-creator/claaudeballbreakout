T = lambda i: SENT[i][0]
GB_ = (29, 66, 138); GY = (255, 199, 44); BK = (20, 20, 20); YS = (190, 140, 100); BUT = (255, 222, 90)
CHARS['yx'] = dict(player('1', YS, WHITE, numcol=GB_, stroke=GY, pants=WHITE, hair=(25, 18, 12), style='short', beard='stubble', trim=GY), bball=True)
CHARS['yu'] = dict(player('', YS, YS, numcol=YS, stroke=YS, pants=(252, 252, 252), hair=(25, 18, 12), style='short', beard='stubble', trim=YS), bball=True)
CHARS['sc'] = dict(player('30', (200, 150, 110), WHITE, numcol=GB_, stroke=GY, pants=WHITE, hair=(30, 22, 15), style='short', beard='full', trim=GB_), bball=True)
CHARS['dg'] = dict(player('23', (112, 74, 50), WHITE, numcol=GB_, stroke=GY, pants=WHITE, hair=(20, 15, 10), style='short', beard='full', big=True, trim=GB_), bball=True)
CHARS['sk'] = civ((235, 200, 180), hair=(150, 130, 110), style='short', outfit='polo')
CHARS['chef'] = civ((225, 180, 150), hair=(60, 40, 25), style='short', beard='mustache', outfit='ref2')
CHARS['eq'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='polo')
CHARS['d1'] = dict(player('12', (140, 95, 68), (110, 30, 120), numcol=WHITE, stroke=BK, pants=(110, 30, 120), hair=(20, 15, 10), style='short', big=True), bball=True)
CHARS['d2'] = dict(player('41', (228, 190, 165), (110, 30, 120), numcol=WHITE, stroke=BK, pants=(110, 30, 120), hair=(120, 80, 40), style='swoop', big=True), bball=True)
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((120, 80, 56), hair=(20, 15, 10), style='short', outfit='shirt'); CHARS['f3'] = civ((205, 160, 125), hair=(40, 28, 20), style='swoop', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='BUTTERED UP'), dict(k='tip', t=T(1), title='TWO HOURS TO TIP'), dict(k='ask', t=T(2), title='THE ORDER'), dict(k='chef', t=T(3), title='THE CHEF'),
 dict(k='pot', t=T(5), title='THE POT'), dict(k='jog', t=T(6), title='THE UNIFORM'), dict(k='chk', t=T(7), title='GOLDEN BROWN'), dict(k='slide', t=T(8), title='THE DEFENDER'),
 dict(k='still', t=T(9), title='STILL SLIDING'), dict(k='no', t=T(10), title='UNGUARDABLE'), dict(k='prob', t=T(12), title='ONE PROBLEM'), dict(k='half', t=T(15), title='HALF COURT'),
 dict(k='mop', t=T(16), title='STEVE KERR'), dict(k='skate', t=T(17), title='STEPH CURRY'), dict(k='pop', t=T(18), title='HALFTIME'), dict(k='bread', t=T(19), title='THE FRONT ROW'),
 dict(k='hug', t=T(20), title='DRAYMOND GREEN'), dict(k='stat', t=T(21), title='THE STAT LINE'), dict(k='mayo', t=T(22), title='THE NEXT NIGHT'), dict(k='outro', t=T(23), title='YOU DECIDE')]
CT = court(GB_, GY, name='GOLDEN STATE'); LR = lockerroom(GB_)
def kitchen():
    im = grad((215, 222, 226), (180, 190, 196)); d = ImageDraw.Draw(im)
    for i in range(8):
        for j in range(5): d.rectangle((i * 140, 820 + j * 120, i * 140 + 134, 934 + j * 120), fill=(236, 240, 242), outline=(200, 208, 212), width=3)
    d.rectangle((0, 1440, W, 1500), fill=(120, 125, 130)); d.rectangle((0, 1500, W, H), fill=(95, 95, 100)); return im
KT = kitchen()
BG = {s['k']: (KT if s['k'] in ('ask', 'chef') else LR if s['k'] == 'pot' else CT) for s in SCENES}
def bb(d, x, y, r=48):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=3); d.line((x, y - r, x, y + r), fill=BK, width=3)
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.rectangle((x - 65 * s, y - 130 * s, x + 65 * s, y - 25 * s), outline=(210, 40, 40), width=8)
    d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12)
    for i in range(6): d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5)
def YX(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'yx', x, sc, fb=fb, **kw); curly_top(d, x, fb, sc, col=(25, 18, 12)); return d
def YB(img, x, sc=0.62, fb=None, t=0, mayo=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'yu', x, sc, fb=fb, **kw); curly_top(d, x, fb, sc, col=(25, 18, 12)); c = (250, 248, 235) if mayo else BUT
    a, b, S = sp(x, fb, sc, 450, 885); d.rounded_rectangle((a - 128 * S, b - 16 * S, a + 128 * S, b + 16 * S), int(8 * S), fill=(235, 235, 240), outline=BK, width=max(2, int(4 * S)))
    for s_ in (-1, 1):                                    # briefs, bare thighs
        x0, y0, _ = sp(x, fb, sc, 450 + s_ * 66 - 58, 962); x1, y1, _ = sp(x, fb, sc, 450 + s_ * 66 + 58, 1012); d.rectangle((x0, y0, x1, y1), fill=YS)
        x0, y0, _ = sp(x, fb, sc, 450 + s_ * 124, 925); x1, y1, _ = sp(x, fb, sc, 450 + s_ * 8, 964); d.line((x0, y0, x1, y1), fill=BK, width=max(2, int(4 * S))); d.polygon([(x0, y0 + 3), (x1, y1 + 3), (x0, y1 + 6)], fill=YS)
        x0, y0, _ = sp(x, fb, sc, 450 + s_ * 127, 930); x1, y1, _ = sp(x, fb, sc, 450 + s_ * 127, 1010); d.line((x0, y0, x1, y1), fill=BK, width=max(2, int(5 * S)))
    for i, (sx, sy, w_, h_) in enumerate(((350, 600, 46, 90), (420, 640, 60, 120), (505, 610, 50, 100), (555, 690, 34, 80), (318, 660, 30, 110), (584, 640, 30, 100), (318, 400, 34, 60), (582, 390, 34, 70))):
        q = (t * .5 + i * .37) % 1; px, py, _ = sp(x, fb, sc, sx, sy); ln = h_ * (0.5 + q * .6) * S
        d.rounded_rectangle((px - w_ * S / 2, py, px + w_ * S / 2, py + ln), int(w_ * S / 2), fill=c)
        d.ellipse((px - w_ * S * .2, py + 8 * S, px, py + 26 * S), fill=WHITE)
    for i in range(4):
        q = (t * .9 + i * .25) % 1; px, py, _ = sp(x, fb, sc, 330 + i * 80, 900 + q * 190); d.ellipse((px - 10 * S, py - 14 * S, px + 10 * S, py + 14 * S), fill=c, outline=(200, 160, 40), width=2)
    return d
def puddle(d, x, w, c=BUT):
    d.ellipse((x - w, 1830, x + w, 1900), fill=c, outline=(205, 165, 50), width=5); d.ellipse((x - w * .6, 1842, x - w * .2, 1860), fill=WHITE)
def stick(d, x, y, s=1.0): d.rectangle((x - 70 * s, y - 22 * s, x + 70 * s, y + 22 * s), fill=BUT, outline=BK, width=4); d.rectangle((x - 70 * s, y - 22 * s, x - 5 * s, y + 22 * s), fill=(245, 245, 250), outline=BK, width=4)
def jug(d, x, y, s=1.0):
    d.rounded_rectangle((x - 60 * s, y - 100 * s, x + 60 * s, y + 80 * s), int(18 * s), fill=(250, 215, 80), outline=BK, width=5); d.rectangle((x - 22 * s, y - 135 * s, x + 22 * s, y - 98 * s), fill=(40, 120, 60), outline=BK, width=4); text(d, (x, y), "OIL", F(FA, int(46 * s)), fill=BK, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': puddle(d, 540, 330); d = YB(img, 540, 0.64, t=t, mouth='smug'); label(d, "YAXEL LENDEBORG: BUTTERED", WHITE, 880, 74)
    elif k == 'tip': d = YX(img, 540, 0.62, mouth='smile'); counter(d, "2:00:00 TO TIP OFF", (255, 220, 60), 850, 740)
    elif k == 'ask':
        n = t > T(2) + 3.4; d = YX(img, 270, 0.56, mouth='smile')
        for i in range(15): stick(d, 600 + (i % 3) * 160, 1800 - (i // 3) * 52, 1.0)
        if n:
            for i in range(4): jug(d, 560 + i * 130, 1430, 0.9)
        label(d, "AND 4 GALLONS OF OIL" if n else "60 STICKS OF BUTTER", WHITE, 880, 82)
    elif k == 'chef':
        n = int(t >= T(4)); CHARS['chef']['outfit'] = 'ref2'; d = P(img, 'chef', 300, 0.56, mouth='o', eyes='wide'); a, b, S = sp(300, FB, 0.56, 450, 160)
        a0, b0, S = sp(300, FB, 0.56, 320, 560); a1, b1, _ = sp(300, FB, 0.56, 580, 920); d.rounded_rectangle((a0, b0, a1, b1), 40, fill=WHITE, outline=BK, width=5)
        for i in range(3): d.ellipse((a - 8, b0 + 60 + i * 70, a + 8, b0 + 76 + i * 70), fill=BK)
        d.rectangle((a - 110 * S, b - 40 * S, a + 110 * S, b + 40 * S), fill=WHITE, outline=BK, width=5); d.ellipse((a - 150 * S, b - 170 * S, a + 150 * S, b - 10 * S), fill=WHITE, outline=BK, width=5)
        d = YX(img, 800, 0.56, mouth='smug'); 
        if n: bubble(d, 780, 990, 400, 100, "JUST ME", 60)
        else: label(d, "HOW MANY PEOPLE?", WHITE, 880, 82)
    elif k == 'pot':
        n = t > T(5) + 2.0
        if not n:
            d = YX(img, 300, 0.54, mouth='smile'); d.rounded_rectangle((520, 1440, 1000, 1800), 30, fill=(110, 115, 125), outline=BK, width=9); d.ellipse((510, 1390, 1010, 1500), fill=BUT, outline=BK, width=9); heat(d, 760, 1640, 0.5, t); label(d, "ONE GIANT POT", WHITE, 880, 84)
        else:
            d = P(img, 'eq', 270, 0.54, mouth='flat'); puddle(d, 760, 240); d = YB(img, 760, 0.58, t=t, mouth='smile'); y = 1500 + math.sin(t * 6) * 110; d.line((390, 1620, 590, y), fill=(120, 80, 50), width=16); d.rounded_rectangle((560, y - 60, 620, y + 60), 18, fill=BUT, outline=BK, width=6); label(d, "WITH A PAINT ROLLER", WHITE, 880, 84)
    elif k == 'jog': x = 300 + (t - T(6)) * 130; d = YB(img, x, 0.6, fb=FB - int(abs(math.sin(t * 8)) * 35), t=t, mouth='laugh'); label(d, "TIGHTY WHITIES ON", WHITE, 880, 86)
    elif k == 'chk':
        d.ellipse((190, 1780, 890, 1905), fill=(215, 218, 225), outline=BK, width=8); d = YB(img, 540, 0.58, fb=1830, t=t, mouth='smug'); heat(d, 540, 1830, 0.58, t); bb(d, 800, 1560, 56); label(d, "ROTISSERIE WITH A JUMP SHOT", WHITE, 880, 72)
    elif k == 'slide':
        p = min(1, max(0, t - T(8) - 1.2) / 2); puddle(d, 330, 260); d = YB(img, 300, 0.56, t=t, mouth='smile'); d = P(img, 'd1', 600 + p * 260, 0.54 - p * .22, fb=1850 - int(p * 620), angle=int(-85 * p), mouth='yell', eyes='wide'); label(d, "INTO THE THIRD ROW" if p > .7 else "THE FIRST DEFENDER", WHITE, 830, 82)
    elif k == 'still': x = 1000 - ((t - T(9)) * 420) % 1100; d = P(img, 'd2', x, 0.54, angle=70, fb=1800, mouth='yell'); speedlines(d, x + 160, 1600, t); label(d, "STILL SLIDING", WHITE, 880, 90)
    elif k == 'no':
        n = int(t >= T(11)); puddle(d, 540, 300); d = P(img, 'd1', 190, 0.48, mouth='yell'); d = P(img, 'd2', 890, 0.48, mouth='yell'); d = YB(img, 540, 0.58, t=t, mouth='laugh', arm_up=True); label(d, ["NOBODY COULD GRAB HIM", "NOBODY COULD FOUL HIM"][n], WHITE, 880, 78)
    elif k == 'prob':
        n = sum(t >= T(i) for i in (13, 14)); puddle(d, 440, 300); d = YB(img, 440, 0.6, t=t, mouth='flat' if n == 0 else 'o', eyes='wide' if n else 'normal')
        q = (t * .9) % 1
        if n: bb(d, 560 + q * 480, 1500 - math.sin(q * 3.14) * 330, 52)
        label(d, ["ONLY ONE PROBLEM", "HE CAN'T HOLD THE BALL", "LIKE A WET FISH"][n], WHITE, 880, 82)
    elif k == 'half':
        q = min(1, (t - T(15)) / 1.5); hoop(d, 830, 1150, 0.8); d = YB(img, 260, 0.52, t=t, mouth='o', eyes='wide'); bb(d, 350 + q * 480, 1450 - math.sin(q * 2.6) * 420 + q * 50, 42); label(d, "IT WENT IN FROM HALF COURT" if q >= 1 else "FROM HALF COURT", WHITE, 830, 74)
    elif k == 'mop':
        puddle(d, 700, 300); d = P(img, 'sk', 320, 0.58, mouth='yell'); x = 720 + math.sin(t * 4) * 110; d.line((800, 1250, x, 1830), fill=(150, 110, 60), width=18); d.ellipse((x - 90, 1795, x + 90, 1870), fill=(225, 225, 225), outline=BK, width=5); counter(d, "TIMEOUT: MOPPING", (255, 220, 60), 850, 760)
    elif k == 'skate':
        x = 540 + math.sin(t * 2.2) * 250; puddle(d, 540, 460); d = P(img, 'sc', x, 0.58, angle=int(math.cos(t * 2.2) * -12), mouth='laugh', arm_up=True); label(d, "STEPH IS SKATING NOW", WHITE, 880, 84)
    elif k == 'pop':
        d = P(img, 'f1', 260, 0.52, mouth='smile'); d = P(img, 'f2', 820, 0.52, mouth='laugh'); d.polygon([(420, 1400), (660, 1400), (620, 1780), (460, 1780)], fill=WHITE, outline=BK)
        for i in range(4): d.polygon([(435 + i * 60, 1400), (462 + i * 60, 1400), (485 + i * 42, 1780), (466 + i * 42, 1780)], fill=(215, 35, 45))
        for i in range(16): q = (t * .8 + i / 16) % 1; a, b = 430 + (i * 53) % 220, 1390 - math.sin(q * 3.14) * (120 + (i * 37) % 130); d.ellipse((a - 22, b - 20, a + 22, b + 20), fill=(255, 245, 200), outline=(200, 170, 90), width=3)
        label(d, "SMELLS LIKE MOVIE POPCORN", WHITE, 880, 76)
    elif k == 'bread':
        for i, c_ in enumerate(('f1', 'f2', 'f3')):
            x = 210 + i * 330; d = P(img, c_, x, 0.5, mouth='laugh', arm_up=True); a, b, S = sp(x, FB, 0.5, 590, 300); b += math.sin(t * 6 + i) * 12; d.rounded_rectangle((a - 60, b - 55, a + 60, b + 55), 22, fill=(250, 225, 170), outline=(165, 100, 45), width=12)
        label(d, "HOLDING OUT THEIR BREAD", WHITE, 880, 80)
    elif k == 'hug':
        q = t - T(20); n = q > 2.2; puddle(d, 400, 330); d = YB(img, 330, 0.58, t=t, mouth='smile' if not n else 'o')
        if not n: d = P(img, 'dg', 900 - min(q / 2.2, 1) * 250, 0.56, mouth='laugh', arm_up=True); label(d, "DRAYMOND GOES FOR THE HUG", WHITE, 880, 74)
        else:
            w = q - 2.2; 
            if w < 1.0: d = P(img, 'dg', 700 + w * 500, 0.5, angle=-60, fb=1750, mouth='yell', eyes='wide'); label(d, "AND HE'S GONE", WHITE, 880, 86)
            else:
                d.rectangle((620, 1230, 980, 1680), fill=WHITE, outline=BK, width=8); text(d, (800, 1290), "MISSING", F(FA, 74), fill=(210, 30, 40), stroke=0); text(d, (800, 1430), "#23", F(FA, 130), fill=GB_, stroke=0); text(d, (800, 1600), "LAST SEEN: Q2", F(FA, 44), fill=BK, stroke=0); label(d, "FOUND IN THE 4TH QUARTER", WHITE, 880, 78)
    elif k == 'stat':
        n = 1 + sum(t > T(21) + a for a in (1.7, 2.8)); d = YB(img, 540, 0.56, fb=1880, t=t, mouth='smug'); board(d, [a for a in (("50 POINTS", (120, 230, 120)), ("0 FOULS", (255, 220, 60)), ("1 VERY BAD RASH", (255, 100, 100)))[:n]], y0=780, w=720)
    elif k == 'mayo':
        n = t > T(22) + 1.9; 
        if not n: d = P(img, 'sk', 330, 0.56, mouth='flat'); d.ellipse((600, 1280, 980, 1660), outline=(215, 30, 40), width=34); stick(d, 790, 1470, 1.5); d.line((660, 1340, 920, 1600), fill=(215, 30, 40), width=34); label(d, "THE LEAGUE BANS BUTTER", WHITE, 880, 80)
        else: puddle(d, 440, 300, (250, 248, 235)); d = YB(img, 440, 0.6, t=t, mayo=True, mouth='laugh', arm_up=True); d.rounded_rectangle((760, 1480, 960, 1780), 34, fill=(250, 248, 235), outline=BK, width=7); d.rectangle((775, 1430, 945, 1485), fill=(40, 90, 190), outline=BK, width=6); text(d, (860, 1630), "MAYO", F(FA, 66), fill=(40, 90, 190), stroke=0); label(d, "SO HE SWITCHED TO MAYO", WHITE, 880, 80)
    elif k == 'outro': puddle(d, 540, 330); d = YB(img, 540, 0.56, t=t, mouth='smug'); vote2(d, "COULD ANYBODY GUARD HIM?", "YES", "NO")
