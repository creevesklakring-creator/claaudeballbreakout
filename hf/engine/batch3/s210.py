T = lambda i: SENT[i][0]
PU = (63, 16, 104); OR = (229, 95, 32); BK = (20, 20, 20); KS = (236, 200, 176); KH = (176, 128, 74); CU = (90, 170, 220)
def bp(num, skin, **kw): return dict(player(num, skin, PU, numcol=WHITE, stroke=OR, pants=PU, trim=OR, **kw), bball=True)
CHARS['kp'] = bp('', KS, hair=KH, style='swoop')
CHARS['cl'] = civ((150, 104, 76), hair=(30, 22, 16), style='short', beard='stubble', outfit='polo'); CHARS['hc'] = civ((228, 188, 160), hair=(110, 80, 50), style='short', outfit='polo')
CHARS['op'] = dict(player('', (130, 90, 64), (40, 120, 70), numcol=WHITE, stroke=BK, pants=(40, 120, 70), hair=(24, 17, 12), style='short'), bball=True)
CHARS['rf'] = civ((224, 180, 150), hair=(90, 70, 50), style='short', outfit='ref'); CHARS['lg'] = dict(civ((232, 194, 170), hair=(90, 90, 94), style='short', outfit='suit'), glasses=True)
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=PU, pants=(50, 56, 80), trim=OR)
CHARS['fan2'] = dict(civ((140, 96, 70), hair=(30, 22, 16), style='short', outfit='jersey'), shirt=OR, pants=(50, 56, 80), trim=PU)
SCENES = [dict(k='intro', t=0.0, title='THE PREGAME RITUAL'), dict(k='walk', t=T(1), title='TEN MINUTES TO TIPOFF'), dict(k='set', t=T(3), title='THE CURTAIN'), dict(k='out', t=T(5), title='TWO MINUTES LATER'),
 dict(k='quiet', t=T(6), title='THE ARENA'), dict(k='again', t=T(8), title='THE NEXT GAME'), dict(k='ft', t=T(12), title='THE FREE THROWS'), dict(k='why', t=T(13), title='THE COACHES'),
 dict(k='hate', t=T(15), title='THE OTHER TEAMS'), dict(k='refs', t=T(18), title='THE REFS'), dict(k='ban', t=T(19), title='THE LEAGUE'), dict(k='raise', t=T(22), title='THE CLEANING CREW'),
 dict(k='tix', t=T(23), title='THE CEREMONY'), dict(k='chant', t=T(24), title='THE FANS'), dict(k='since', t=T(28), title='PERFECT'), dict(k='outro', t=T(29), title='YOU DECIDE')]
CT = court(PU, OR, name='PHOENIX'); OF = office_bg()
BG = {s['k']: (OF if s['k'] in ('why', 'ban') else CT) for s in SCENES}
def ftline(d): d.line((80, 1560, 1000, 1560), fill=WHITE, width=10)
def curtain(d, x, y, s=1.0, open_=False, feet=False):
    w, h = 220 * s, 420 * s; d.line((x - w, y - h, x + w, y - h), fill=(120, 120, 130), width=max(3, int(12 * s)))
    for sx in (-1, 1): d.line((x + sx * w, y - h, x + sx * w, y), fill=(120, 120, 130), width=max(3, int(10 * s)))
    if open_: d.rectangle((x - w, y - h, x - w + 40 * s, y - 40 * s), fill=CU, outline=BK, width=4); return
    for i in range(7): X = x - w + i * (2 * w / 7); d.rectangle((X, y - h + 6, X + 2 * w / 7, y - 40 * s), fill=CU if i % 2 else (70, 150, 205), outline=BK, width=3)
    if feet: [d.rounded_rectangle((x + a * s, y - 40 * s, x + (a + 60) * s, y), int(10 * s), fill=(240, 240, 245), outline=BK, width=4) for a in (-80, 20)]
def potty(d, x, y, s=1.0, t=0):
    d.rounded_rectangle((x - 140 * s, y - 520 * s, x + 140 * s, y - 60 * s), int(20 * s), fill=(60, 150, 220), outline=BK, width=max(3, int(8 * s))); d.rectangle((x - 140 * s, y - 560 * s, x + 140 * s, y - 500 * s), fill=(40, 110, 180), outline=BK, width=max(3, int(6 * s)))
    d.rectangle((x - 100 * s, y - 470 * s, x + 100 * s, y - 420 * s), fill=WHITE, outline=BK, width=3); text(d, (x, y - 445 * s), "KP", F(FA, int(40 * s)), fill=PU, stroke=0)
    for wx in (-90, 90): d.ellipse((x + wx * s - 45 * s, y - 90 * s, x + wx * s + 45 * s, y), fill=BK); d.ellipse((x + wx * s - 15 * s, y - 60 * s, x + wx * s + 15 * s, y - 30 * s), fill=(160, 160, 160))
def nose_plug(d, cx, sc):
    a, b, S = sp(cx, FB, sc, 450, 380); d.rectangle((a - 40 * S, b - 18 * S, a + 40 * S, b + 18 * S), fill=(240, 220, 60), outline=BK, width=max(2, int(4 * S)))
def KP(img, x, sc=0.6, **kw):
    hx, hy, S = sp(x, FB, sc, 450, 330); d = ImageDraw.Draw(img); d.ellipse((hx + 150 * S, hy - 120 * S, hx + 290 * S, hy + 160 * S), fill=KH, outline=BK, width=max(2, int(5 * S)))
    d = P(img, 'kp', x, sc, **kw); d.rectangle((hx + 150 * S, hy - 110 * S, hx + 190 * S, hy - 70 * S), fill=OR); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': ftline(d); curtain(d, 780, 1600, .9); d = KP(img, 300, 0.58, mouth='smug'); label(d, "KELSEY PLUM" if t < 2.4 else "THE FREE THROW LINE", WHITE, 880, 88)
    elif k == 'walk':
        n = int(t >= T(2)); ftline(d); d = KP(img, 260 + u * 40 if n else 300, 0.56, mouth='smile' if n else 'flat', eyes='side_r')
        if n: curtain(d, 760, 1620, .55, open_=True)
        label(d, ["NOBODY KNOWS WHY", "SHE BROUGHT A CURTAIN"][n], WHITE, 880, 86)
    elif k == 'set': n = int(t >= T(4)); ftline(d); curtain(d, 680 if not n else 540, 1640, 1.0 if not n else 1.15, feet=n); (None if n else KP(img, 220, 0.5, mouth='smug', eyes='side_r')); d = ImageDraw.Draw(img); label(d, ["SHE SET IT UP", "SHE WENT BEHIND IT"][n], WHITE, 880, 90)
    elif k == 'out': ftline(d); curtain(d, 720, 1620, .8, open_=True); stink(d, 760, 1320, t); d = KP(img, 330, 0.58, mouth='smile', eyes='sleep'); label(d, "BACK TO WARMUPS", WHITE, 880, 90)
    elif k == 'quiet':
        n = int(t >= T(7)); ftline(d)
        if n: d = P(img, 'cl', 360, 0.58, mouth='o', eyes='wide'); d.line((560, 1150, 700, 1800), fill=(140, 100, 60), width=14); d.rounded_rectangle((640, 1760, 800, 1820), 12, fill=(200, 200, 210), outline=BK, width=4); stink(d, 820, 1400, t)
        else: P(img, 'fan', 280, 0.5, mouth='o', eyes='wide'); d = P(img, 'fan2', 800, 0.5, mouth='o', eyes='wide'); text(d, (540, 1150), "...", F(FA, 160), fill=WHITE)
        label(d, ["THE ARENA WENT SILENT", "THE CLEANING CREW"][n], WHITE, 880, 84)
    elif k == 'again':
        n = sum(t >= T(i) for i in (9, 10, 11)); ftline(d); curtain(d, 760, 1620, .8, feet=n < 3); d = KP(img, 300, 0.56, mouth='smile' if n == 3 else 'flat') if n == 3 else ImageDraw.Draw(img)
        label(d, ["SHE DID IT AGAIN", "SAME CURTAIN", "SAME LINE", "SAME SMILE"][n], WHITE, 880, 92)
    elif k == 'ft': scoreboard(d, "9 FOR 9", "FREE THROWS"); d = KP(img, 360, 0.56, mouth='smug', arm_up=True); d.ellipse((700, 1360, 820, 1480), fill=(225, 120, 45), outline=BK, width=6); d.line((700, 1420, 820, 1420), fill=BK, width=4); d.line((760, 1360, 760, 1480), fill=BK, width=4); label(d, "PERFECT FROM THE LINE", WHITE, 880, 86)
    elif k == 'why': n = int(t >= T(14)); d = P(img, 'hc', 280, 0.55, mouth='o'); d = KP(img, 800, 0.55, mouth='smug', eyes='side_l'); bubble(d, 540, 1000, 420 if n else 220, 100, "THAT'S MY SPOT NOW" if n else "WHY?", 50); label(d, "", WHITE, 880, 80)
    elif k == 'hate':
        n = sum(t >= T(i) for i in (16, 17)); ftline(d); d = P(img, 'op', 420, 0.56, mouth='o' if n < 2 else 'yell', eyes='wide'); stink(d, 760, 1350, t)
        if n == 2: X, Y = 880 + u * 60, 1100 - u * 30; d.ellipse((X - 50, Y - 50, X + 50, Y + 50), fill=(225, 120, 45), outline=BK, width=5)
        label(d, ["OTHER TEAMS HATED IT", "NOBODY SHOOTS ON THAT END", "MISSING ON PURPOSE"][n], WHITE, 880, 82)
    elif k == 'refs': ftline(d); d = P(img, 'rf', 360, 0.6, mouth='flat'); nose_plug(d, 360, .6); stink(d, 800, 1350, t); label(d, "NOSE PLUGS", WHITE, 880, 96)
    elif k == 'ban':
        n = sum(t >= T(i) for i in (20, 21))
        if n == 0: d = P(img, 'lg', 330, 0.58, mouth='flat'); d.rounded_rectangle((620, 1200, 1000, 1360), 16, fill=WHITE, outline=BK, width=8); text(d, (810, 1280), "NO CURTAINS", F(FA, 52), fill=(200, 30, 40), stroke=0)
        else: potty(d, 700, 1820, .9, t); d = KP(img, 280, 0.54, mouth='smug')
        label(d, ["THE LEAGUE BANNED IT", "A PORTA POTTY ON WHEELS", "TECHNICALLY LEGAL"][n], WHITE, 880, 82)
    elif k == 'raise': d = P(img, 'cl', 380, 0.6, mouth='smile', arm_up=True); d.rounded_rectangle((640, 1180, 1000, 1360), 20, fill=(30, 140, 60), outline=BK, width=8); text(d, (820, 1270), "RAISE", F(FA, 80), fill=WHITE, stroke=0); label(d, "THE CREW GOT A RAISE", WHITE, 880, 84)
    elif k == 'tix': d.rounded_rectangle((160, 1100, 920, 1420), 30, fill=(255, 236, 190), outline=BK, width=10); text(d, (540, 1200), "CURTAIN CEREMONY", F(FA, 70), fill=PU, stroke=0); text(d, (540, 1320), "ADMIT ONE", F(FA, 60), fill=OR, stroke=0); curtain(d, 540, 1840, .6); label(d, "TICKETS ON SALE", WHITE, 880, 90)
    elif k == 'chant':
        n = sum(t >= T(i) for i in (25, 26, 27)); P(img, 'fan', 220, 0.48, mouth='yell', arm_up=n > 0); P(img, 'fan2', 540, 0.48, mouth='yell', arm_up=n > 1); d = P(img, 'fan', 860, 0.48, mouth='yell', arm_up=n > 2)
        if n: text(d, (540, 1150), " ".join(["CURTAIN!"] * n), F(FA, [0, 110, 90, 70][n]), fill=OR)
        label(d, "THE FANS CHANT", WHITE, 880, 90)
    elif k == 'since': ftline(d); curtain(d, 800, 1620, .6); d = KP(img, 330, 0.56, mouth='smug'); counter(d, "THAT END: NO MISSES", (120, 230, 120))
    elif k == 'outro': ftline(d); curtain(d, 780, 1620, .8); d = KP(img, 300, 0.54, mouth='smug'); vote2(d, "LET HER KEEP THE RITUAL?", "YES", "NO")
