T = lambda i: SENT[i][0]
NN = (12, 35, 64); NG = (200, 165, 95); NR = (200, 16, 46); BK = (20, 20, 20); MS = (214, 168, 132)
def bp(num, skin, shirt=WHITE, **kw): return dict(player(num, skin, shirt, numcol=NN if shirt == WHITE else WHITE, stroke=kw.pop('stroke', NG), pants=shirt, trim=NG, **kw), bball=True)
CHARS['mp'] = bp('5', MS, hair=(28, 20, 15), style='short', beard='stubble')
CHARS['jf'] = bp('0', (176, 124, 88), hair=(22, 16, 12), style='short')
CHARS['zi'] = bp('1', (104, 68, 46), hair=(20, 15, 10), style='short', beard='full', big=True)
CHARS['jm'] = civ((118, 78, 54), hair=(60, 55, 52), style='none', beard='stubble', outfit='suit')
CHARS['ref'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='ref'); CHARS['ref2'] = civ((120, 80, 55), hair=(20, 15, 10), style='short', outfit='ref')
CHARS['df'] = bp('44', (140, 95, 68), (110, 30, 120), stroke=BK, hair=(20, 15, 10), style='short', big=True); CHARS['df2'] = bp('8', (225, 185, 155), (110, 30, 120), stroke=BK, hair=(90, 60, 35), style='short', big=True)
CHARS['j1'] = civ((225, 190, 165), hair=(120, 120, 120), style='short', outfit='suit')
SCENES = [dict(k='intro', t=0.0, title='THE CHEEK CATCH'), dict(k='prac', t=T(1), title='NEW ORLEANS'), dict(k='lob', t=T(2), title='JEREMIAH FEARS'),
 dict(k='air', t=T(4), title='IN THE AIR'), dict(k='clap', t=T(5), title='THE SOUND'), dict(k='where', t=T(7), title='WHERE IS IT'), dict(k='zion', t=T(10), title='ZION WILLIAMSON'),
 dict(k='rim', t=T(11), title='THE FINISH'), dict(k='next', t=T(13), title='NEXT GAME'), dict(k='refs', t=T(18), title='THE REPLAY'),
 dict(k='rule', t=T(21), title='THE RULE BOOK'), dict(k='counts', t=T(24), title='IT COUNTS'), dict(k='coach', t=T(25), title='JAMAHL MOSLEY'),
 dict(k='def', t=T(26), title='THE POSTER'), dict(k='contest', t=T(27), title='THE DUNK CONTEST'), dict(k='judge', t=T(29), title='THE JUDGES'), dict(k='outro', t=T(30), title='YOU DECIDE')]
CT = court(NN, NG, name='NEW ORLEANS'); LR = lockerroom(NN); AS = court((60, 20, 110), (250, 200, 60), floor=(190, 150, 110), name='DUNK CONTEST')
BG = {s['k']: (AS if s['k'] in ('contest', 'judge') else LR if s['k'] == 'rule' else CT) for s in SCENES}
def bb(d, x, y, r=48):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=max(2, r // 14)); d.line((x, y - r, x, y + r), fill=BK, width=max(2, r // 14))
    d.arc((x - r * 1.6, y - r * .8, x - r * .3, y + r * .8), -60, 60, fill=BK, width=max(2, r // 14)); d.arc((x + r * .3, y - r * .8, x + r * 1.6, y + r * .8), 120, 240, fill=BK, width=max(2, r // 14))
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.rectangle((x - 65 * s, y - 130 * s, x + 65 * s, y - 25 * s), outline=(210, 40, 40), width=8)
    d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12)
    for i in range(6): d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5)
def BACK(img, x, sc=0.6, fb=None, t=0, held=True, shake=False):
    fb = FB if fb is None else fb; d = backview(img, 'mp', x, fb, sc, t=t, shake=shake)
    for s_ in (-1, 1):                                    # sleeveless: bare arms and lower legs
        x0, y0, S = sp(x, fb, sc, 450 + s_ * 140 - 40, 580); x1, y1, _ = sp(x, fb, sc, 450 + s_ * 140 + 40, 775); d.rounded_rectangle((x0, y0, x1, y1), int(38 * S), fill=MS, outline=BK, width=max(2, int(6 * S)))
        x0, y0, S = sp(x, fb, sc, 450 + s_ * 65 - 42, 985); x1, y1, _ = sp(x, fb, sc, 450 + s_ * 65 + 42, 1050); d.rectangle((x0, y0, x1, y1), fill=MS, outline=BK, width=max(2, int(4 * S)))
    cx_, cy_, S = sp(x, fb, sc, 450, 900); d.arc((cx_ - 100 * S, cy_ - 50 * S, cx_ + 4 * S, cy_ + 60 * S), 20, 160, fill=BK, width=max(2, int(6 * S))); d.arc((cx_ - 4 * S, cy_ - 50 * S, cx_ + 100 * S, cy_ + 60 * S), 20, 160, fill=BK, width=max(2, int(6 * S)))
    if held: bb(d, cx_, cy_ - 8 * S, int(62 * S))
    return d
def JF(img, x, sc=0.58, **kw):
    d = P(img, 'jf', x, sc, **kw); a, b, S = sp(x, FB, sc, 450, 215); d.rounded_rectangle((a - 188 * S, b - 22 * S, a + 188 * S, b + 34 * S), int(12 * S), fill=WHITE, outline=BK, width=3)
    for i in range(6): xx = a + (i - 2.5) * 52 * S; d.line((xx, b - 88 * S + abs(i - 2.5) * 16 * S, xx, b - 24 * S), fill=(70, 50, 38), width=3)
    return d
_P0 = P
def P(img, key, x, sc=0.62, fb=None, angle=0, **kw):
    d = _P0(img, key, x, sc, fb=fb, angle=angle, **kw)
    if key == 'mp' and angle == 0:
        a, b, S = sp(x, FB if fb is None else fb, sc, 450, 512); d.ellipse((a - 34 * S, b - 18 * S, a + 34 * S, b + 24 * S), fill=(40, 28, 20))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BACK(img, 540, 0.64, t=t); label(d, "MICHAEL PORTER JR.", WHITE, 880, 86)
    elif k == 'prac': d = P(img, 'mp', 540, 0.62, mouth='smile'); label(d, "FIRST PELICANS PRACTICE", WHITE, 880, 78)
    elif k == 'lob':
        n = int(t >= T(3)); p = min(1, (t - T(2)) / 3.2); d = JF(img, 260, 0.56, mouth='o' if n else 'smile', arm_up=True); d = P(img, 'mp', 850, 0.54, mouth='flat'); bb(d, 360 + p * 270, 1180 - math.sin(p * 3.14) * 120 + p * 560, 46)
        label(d, ["A TERRIBLE LOB", "TOO LOW. TOO FAR BEHIND."][n], WHITE, 880, 78)
    elif k == 'air':
        hoop(d, 800, 1130, 0.9); d = BACK(img, 440, 0.5, fb=1640 - int(20 * math.sin(t * 5)), t=t, held=False); bb(d, 90 + (t - T(4)) * 110, 1700 - (t - T(4)) * 70, 44); label(d, "BACK TURNED. MIDAIR.", WHITE, 880, 80)
    elif k == 'clap':
        n = int(t >= T(6)); d = BACK(img, 540, 0.6, t=t, held=bool(n), shake=bool(n))
        if n: burst(d, 830, 1450, 1.5, "CLAP")
        label(d, ["EVERYBODY HEARD IT", "CLAP"][n], WHITE, 880, 88)
    elif k == 'where':
        n = sum(t >= T(i) for i in (8, 9)); d = P(img, 'mp', 540, 0.62, mouth='o', eyes='wide'); label(d, ["THE BALL WAS GONE", "NOT IN HIS HANDS", "NOT ON THE FLOOR"][n], WHITE, 880, 82)
    elif k == 'zion':
        n = t > T(10) + 2.0; d = P(img, 'zi', 320, 0.58, fb=FB + (110 if n else 0), mouth='o', eyes='wide'); d = BACK(img, 800, 0.54, t=t); label(d, "ZION SAT DOWN SLOWLY" if n else "ZION POINTS AT THE SHORTS", WHITE, 880, 76)
    elif k == 'rim':
        n = int(t >= T(12)); q = t - T(11); hoop(d, 540, 1190, 1.0)
        if n == 0: d = BACK(img, 540, 0.42, fb=1560, t=t, held=q < 3.9, shake=q > 2.2)
        if n == 0 and q >= 3.9: bb(d, 540, 1470 + (q - 3.9) * 260, 42)
        if n: d = P(img, 'mp', 540, 0.46, mouth='smug', arm_up=True)
        if n: counter(d, "TWO POINTS", (120, 230, 120), 830)
        else: label(d, "SQUEEZE... AND DROP" if q > 2.2 else "HANGS ON THE RIM", WHITE, 830, 78)
    elif k == 'next':
        n = sum(t >= T(i) for i in (14, 15, 16, 17)); d = BACK(img, 540, 0.6, fb=FB - (120 if n >= 1 else 0), t=t, held=n in (2, 3), shake=n == 3)
        if n == 4: hoop(d, 830, 1160, 0.7); bb(d, 830, 1290, 34)
        if n == 2: burst(d, 840, 1400, 1.3, "CLAP")
        label(d, ["THIS TIME ON PURPOSE", "BACKWARDS, EYES CLOSED", "CLAP", "SQUEEZE", "DUNK"][n], WHITE, 880, 84)
    elif k == 'refs':
        n = sum(t >= T(i) for i in (19, 20)); d = P(img, 'ref', 250, 0.54, mouth='o', eyes='wide'); d = P(img, 'ref2', 850, 0.54, mouth='flat' if n < 2 else 'yell')
        d.rounded_rectangle((350, 1130, 730, 1500), 16, fill=(25, 25, 30), outline=BK, width=10); d.rectangle((370, 1150, 710, 1480), fill=(150, 190, 220)); BACK(img, 540, 0.24, fb=1470, t=t * (0.3 if n else 1), shake=True); d = ImageDraw.Draw(img)
        if n == 0: counter(d, "11 MINUTE REVIEW", (255, 220, 60), 880, 740)
        else: label(d, ["", "SLOW MOTION REPLAY", "\"CAN I GO HOME?\""][n], WHITE, 880, 82)
    elif k == 'rule':
        n = sum(t >= T(i) for i in (22, 23)); d = P(img, 'ref', 230, 0.5, mouth='flat'); d.rectangle((420, 1120, 1010, 1700), fill=(250, 246, 232), outline=(150, 30, 40), width=16); text(d, (715, 1200), "RULE BOOK", F(FA, 64), fill=(150, 30, 40), stroke=0)
        for i, (a, b) in enumerate((("FOOT", "NO"), ("FIST", "NO"), ("CHEEKS", "???"))):
            if n >= i: text(d, (590, 1330 + i * 120), a, F(FA, 64), fill=BK, stroke=0); text(d, (870, 1330 + i * 120), b, F(FA, 64), fill=(210, 30, 40) if i < 2 else (30, 150, 60), stroke=0)
        label(d, ["NO FEET", "NO FISTS", "NOTHING ABOUT CHEEKS"][n], WHITE, 880, 82)
    elif k == 'counts': d = P(img, 'ref2', 330, 0.58, mouth='flat', arm_up=True); d = P(img, 'mp', 780, 0.58, mouth='laugh', arm_up=True); counter(d, "BASKET COUNTS", (120, 230, 120), 850)
    elif k == 'coach':
        n = t > T(25) + 2.5; d = P(img, 'jm', 260, 0.56, mouth='smug'); d.rounded_rectangle((450, 1130, 1020, 1640), 16, fill=WHITE, outline=BK, width=10); text(d, (735, 1200), "THE BACK DOOR" if n else "NEW PLAY", F(FA, 62), fill=NR, stroke=0)
        for x, y in ((540, 1500), (930, 1520)): text(d, (x, y), "X", F(FA, 80), fill=BK, stroke=0)
        d.arc((560, 1300, 920, 1600), 190, 350, fill=NN, width=10); d.ellipse((705, 1440, 765, 1500), outline=NR, width=9); label(d, "THE BACK DOOR" if n else "MOSLEY DRAWS IT UP", WHITE, 880, 82)
    elif k == 'def': d = P(img, 'df', 260, 0.54, mouth='o', eyes='wide'); d = P(img, 'df2', 850, 0.54, mouth='o', eyes='wide'); hoop(d, 540, 1130, 0.7); d = BACK(img, 540, 0.36, fb=1600, t=t); label(d, "NOBODY WANTS THAT POSTER", WHITE, 830, 74)
    elif k == 'contest':
        n = int(t >= T(28)); q = t - T(28); hoop(d, 800, 1130, 0.85)
        if n == 0: d = P(img, 'mp', 400, 0.58, mouth='smug'); bb(d, 560, 1500, 50)
        elif q < 2.0 and int(q * 4) % 2 == 0: d = P(img, 'mp', 380 + q * 60, 0.5, fb=1700, mouth='flat', eyes='sleep', arm_up=True)
        else: d = BACK(img, 380 + min(q, 2.4) * 60, 0.5, fb=1700, t=t, held=q > 2.2)
        label(d, ["THE DUNK CONTEST", "SPIN. SPIN. NO LOOK."][n], WHITE, 830, 82)
    elif k == 'judge':
        n = t > T(29) + 2.2
        for i in range(5):
            x = 150 + i * 195; d = P(img, 'j1' if i % 2 == 0 else 'ref2' if False else 'jm', x, 0.36, fb=1780, mouth='o' if not n else 'flat')
        d.rectangle((0, 1640, W, 1800), fill=(60, 20, 110), outline=BK, width=6)
        for i in range(5):
            x = 150 + i * 195
            if not n: d.rectangle((x - 62, 1500, x + 62, 1650), fill=WHITE, outline=BK, width=5); text(d, (x, 1575), "10", F(FA, 84), fill=NR, stroke=0)
            else:
                d.ellipse((x - 70, 1650, x + 70, 1710), fill=(170, 215, 245), outline=BK, width=4)
                for j in range(4): q = (t * 1.3 + j / 4) % 1; d.ellipse((x - 45 + j * 26, 1640 - q * 110, x - 23 + j * 26, 1662 - q * 110), outline=WHITE, width=4)
        label(d, "THEN THEY WASH THEIR HANDS" if n else "PERFECT TENS", WHITE, 880, 78)
    elif k == 'outro': d = BACK(img, 540, 0.56, t=t); vote2(d, "DOES A CHEEK DUNK COUNT?", "YES", "NO")
