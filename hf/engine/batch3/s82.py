T = lambda i: SENT[i][0]
CB = (0, 128, 198); CG = (255, 194, 14); NV = (20, 40, 80); NEON = (110, 255, 60); NEOND = (50, 170, 20); PINKB = (255, 110, 180)
SKH = (238, 200, 175)
CHARS['jh'] = coach(SKH, NV, hair=(200, 200, 200), style='short', pants=(200, 175, 125))
CHARS['jhn'] = coach(SKH, SKH, hair=(200, 200, 200), style='short', pants=SKH)
CHARS['jhr'] = coach(SKH, NV, hair=(200, 200, 200), style='short', pants=SKH)
CHARS['herb'] = player('10', (238, 205, 180), CB, numcol=WHITE, stroke=CG, pants=WHITE, hair=(110, 75, 45), style='swoop', trim=CG)
CHARS['mcd'] = coach((205, 160, 125), NV, hair=(60, 45, 30), style='short', beard='mustache')
CHARS['ref'] = coach((215, 175, 145), (240, 240, 240), hair=(60, 45, 30), style='short', pants=WHITE)
CHARS['op1'] = player('52', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['op2'] = player('24', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
SCENES = [dict(k='intro', t=0.0, title='WHO GOT IT BETTER'), dict(k='score', t=T(1), title='3RD QUARTER'), dict(k='spark', t=T(2), title='NEEDS A SPARK'),
 dict(k='rip', t=T(3), title='THE KHAKIS'), dict(k='reveal', t=T(5), title='THE REVEAL'), dict(k='silent', t=T(6), title='THE STADIUM'),
 dict(k='jumbo', t=T(7), title='THE JUMBOTRON'), dict(k='herb', t=T(8), title='JUSTIN HERBERT'), dict(k='mcd', t=T(9), title='MIKE MCDANIEL'),
 dict(k='ref', t=T(10), title='THE REF'), dict(k='pace', t=T(11), title='THE SIDELINE'), dict(k='pick', t=T(12), title='THE PROBLEM'),
 dict(k='goose', t=T(13), title='THE COLD'), dict(k='stare', t=T(14), title='4TH QUARTER'), dict(k='pod', t=T(15), title='POSTGAME'),
 dict(k='trash', t=T(16), title='THE KHAKIS'), dict(k='bulk', t=T(17), title='EQUIPMENT ROOM'), dict(k='outro', t=T(18), title='YOU DECIDE')]
FIELD = stadium(CB, CG)
def nightfield():
    im = stadium(CB, CG); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 640), fill=(25, 30, 55)); return im
NF = nightfield(); POD = podium_bg(); LOCK = lockerroom((0, 90, 150))
BG = dict(intro=NF, score=NF, spark=NF, rip=NF, reveal=NF, silent=NF, jumbo=NF, herb=NF, mcd=NF, ref=NF, pace=NF, pick=NF, goose=NF, stare=NF, pod=POD, trash=LOCK, bulk=LOCK, outro=NF)
def suit(d, cx, fb, sc, t=0, glow=True, top=True):
    S = sc
    # bikini top: two lace triangles with strings
    nx, ny, _ = sp(cx, fb, sc, 450, 560)
    pts = []
    for s2 in ((-1, 1) if top else ()):
        x, y, _ = chestpt(cx, fb, sc, s2)
        tri = [(x - 70 * S, y + 55 * S), (x + 70 * S, y + 55 * S), (x + s2 * 10 * S, y - 75 * S)]
        d.polygon(tri, fill=NEON, outline=NEOND)
        for i in range(5):
            lx = x - 56 * S + i * 28 * S; d.arc((lx - 14 * S, y + 45 * S, lx + 14 * S, y + 70 * S), 0, 180, fill=WHITE, width=max(2, int(4 * S)))
        d.line((x + s2 * 10 * S, y - 75 * S, nx + s2 * 25 * S, ny), fill=NEOND, width=max(2, int(6 * S)))
        bx, by, _ = sp(cx, fb, sc, 450 + s2 * 150, 750); d.line((x + s2 * 70 * S, y + 55 * S, bx, by), fill=NEOND, width=max(2, int(6 * S)))
        pts.append((x, y))
    if top: d.line((pts[0][0] + 70 * S, pts[0][1] + 55 * S, pts[1][0] - 70 * S, pts[1][1] + 55 * S), fill=NEOND, width=max(2, int(6 * S)))
    # bikini bottom
    x0, y0, _ = sp(cx, fb, sc, 330, 930); x1, y1, _ = sp(cx, fb, sc, 570, 930); mx, my, _ = sp(cx, fb, sc, 450, 1050)
    d.polygon([(x0, y0), (x1, y0), (mx + 40 * S, my), (mx - 40 * S, my)], fill=NEON, outline=NEOND)
    for i in range(7):
        lx = x0 + 20 * S + i * (x1 - x0 - 40 * S) / 6; d.arc((lx - 14 * S, y0 - 12 * S, lx + 14 * S, y0 + 12 * S), 180, 360, fill=WHITE, width=max(2, int(4 * S)))
    bx, by, _ = sp(cx, fb, sc, 545, 945)
    d.polygon([(bx, by), (bx + 40 * S, by - 25 * S), (bx + 40 * S, by + 25 * S)], fill=PINKB, outline=(150, 40, 90)); d.polygon([(bx, by), (bx - 40 * S, by - 25 * S), (bx - 40 * S, by + 25 * S)], fill=PINKB, outline=(150, 40, 90))
    d.ellipse((bx - 12 * S, by - 12 * S, bx + 12 * S, by + 12 * S), fill=PINKB, outline=(150, 40, 90))
    if glow:
        for i in range(6):
            a = i * 1.05 + t * 2; gx, gy, _ = sp(cx, fb, sc, 450 + math.cos(a) * 300, 800 + math.sin(a) * 320)
            d.line((gx - 14 * S, gy, gx + 14 * S, gy), fill=NEON, width=max(2, int(6 * S))); d.line((gx, gy - 14 * S, gx, gy + 14 * S), fill=NEON, width=max(2, int(6 * S)))
def JH(img, x, sc=0.64, fb=None, t=0, neon=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jhn' if neon else 'jh', x, sc, fb=fb, **kw)
    if neon: suit(d, x, fb, sc, t)
    return d
def scrap(d, x, y, a, s=1.0):
    pts = [(x + math.cos(a + i * 1.6) * 60 * s * (1 + 0.3 * (i % 2)), y + math.sin(a + i * 1.6) * 40 * s) for i in range(4)]
    d.polygon(pts, fill=(200, 175, 125), outline=(120, 100, 60))
def flag(d, x, y, s=1.0):
    d.rounded_rectangle((x - 40 * s, y - 30 * s, x + 40 * s, y + 30 * s), 8, fill=(250, 210, 0), outline=(20, 20, 20), width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JH(img, 540, 0.7, t=t, mouth='yell', eyes='wide', headset=True)
        for i in range(4): scrap(d, 200 + i * 230, 1300 + 120 * math.sin(t * 3 + i), t * 3 + i, 1.2)
        label(d, "HARBAUGH'S KHAKIS WERE TEARAWAYS", NEON, 880, 64)
    elif k == 'score':
        board(d, [("3RD QUARTER", WHITE), ("CHARGERS DOWN 20", (255, 90, 90)), ("OFFENSE: DEAD", (180, 180, 180))], y0=900, w=800)
        d = JH(img, 540, 0.5, fb=1900, neon=False, mouth='flat', eyes='angry', headset=True)
    elif k == 'spark':
        d = JH(img, 540, 0.68, neon=False, mouth='yell', eyes='angry', headset=True); label(d, "THE TEAM NEEDS A SPARK", CG, 880, 76)
    elif k == 'rip':
        if t < T(4):
            d = JH(img, 540, 0.68, neon=False, mouth='smug', eyes='angry', headset=True, arm_up=True); text(d, (540, 1000), "*GRAB*", F(FL, 100), fill=CG, stroke=10)
        else:
            d = P(img, 'jhr', 540, 0.68, mouth='laugh', eyes='wide', headset=True); suit(d, 540, FB, 0.68, t, glow=False, top=False)
            for i in range(3): scrap(d, 200 + i * 340, 1400 - (t - T(4)) * 300 + i * 60, t * 4 + i, 1.4)
            text(d, (540, 1000), "*RRRIP*", F(FL, 110), fill=CG, stroke=10)
    elif k == 'reveal':
        d = JH(img, 540, 0.74, t=t, mouth='smug', eyes='side_l', headset=True)
        label(d, step(t, [(T(5), "NEON GREEN"), (T(5) + 1.2, "LACE LINGERIE"), (T(5) + 2.6, "LITTLE PINK BOW")]), NEON, 880, 84)
    elif k == 'silent':
        d = JH(img, 540, 0.55, t=t, mouth='smug', headset=True); label(d, "...", WHITE, 900, 140); text(d, (540, 1150), "*CRICKETS*", F(FL, 60), fill=(170, 170, 170), stroke=6)
    elif k == 'jumbo':
        d.rectangle((90, 760, 990, 1380), fill=(15, 15, 20), outline=(80, 80, 90), width=16); d.rectangle((120, 790, 960, 1350), fill=(30, 40, 60))
        z = 0.9 + min(1, (t - T(7)) / 1.5) * 0.5; P(img, 'jhn', 540, z, fb=1350 + 650 * z, mouth='smug', eyes='side_l'); d = ImageDraw.Draw(img); suit(d, 540, 1350 + 650 * z, z, t)
        d.rectangle((0, 1380, W, H - 0), fill=(60, 60, 70)); d.rectangle((0, 1380, W, 1500), fill=(40, 40, 50)); label(d, "ZOOMED IN", WHITE, 1600, 90)
    elif k == 'herb':
        d = P(img, 'herb', 540, 0.68, mouth='o', eyes='wide'); ball(img, 700 + (t - T(8)) * 100, min(1820, 1300 + (t - T(8)) * 600), 0.9); d = ImageDraw.Draw(img)
        label(d, "DROPPED THE SNAP", WHITE, 880, 84)
    elif k == 'mcd':
        x = 540 - (t - T(9)) * 150; d = P(img, 'mcd', x, 0.64, mouth='flat', eyes='sleep'); label(d, "WALKED STRAIGHT TO THE TUNNEL", WHITE, 880, 64)
    elif k == 'ref':
        d = P(img, 'ref', 330, 0.62, mouth='o', eyes='wide', arm_up=t < T(10) + 2.0); d = JH(img, 800, 0.55, t=t, mouth='smug', headset=True)
        if t < T(10) + 2.0: x, y, S = sp(330, FB, 0.62, 680, 200); flag(d, x + (t - T(10)) * 120, y + (t - T(10)) * 300, 1.4); label(d, "FLAG!", (250, 210, 0), 880, 100)
        else: flag(d, 380, 1830, 1.3); label(d, "NOTHING IN THE RULEBOOK", WHITE, 880, 70)
    elif k == 'pace':
        x = 540 + math.sin((t - T(11)) * 1.4) * 260; d = JH(img, x, 0.64, t=t, mouth='yell', eyes='wide', headset=True, arm_up=int(t * 3) % 2 == 0)
        bubble(d, 540, 940, 900, 150, "\"WHO'S GOT IT BETTER THAN US?\"", 52)
    elif k == 'pick':
        d = JH(img, 540, 0.7, t=t, mouth='flat', eyes='side_l', headset=True)
        if int(t * 2.5) % 2: text(d, (760, 1500), "*PICK*", F(FL, 80), fill=NEON, stroke=8)
        label(d, "RIDING UP EVERY 3 STEPS", NEON, 880, 76)
    elif k == 'goose':
        d = JH(img, 540, 1.3, fb=FB + 560, t=t, mouth='o', eyes='wide', headset=True); rnd = random.Random(2)
        for i in range(80):
            x = rnd.uniform(200, 880); y = rnd.uniform(1560, 1900); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(140, 255, 100))
        for i in range(10): fx = (i * 113 + t * 60) % 1080; fy = (i * 211 + t * 200) % 1900; d.ellipse((fx - 8, fy - 8, fx + 8, fy + 8), fill=WHITE)
        label(d, "GLOWING GOOSEBUMPS", NEON, 880, 84)
    elif k == 'stare':
        d = P(img, 'op1', 220, 0.52, mouth='o', eyes='side_l'); d = P(img, 'op2', 450, 0.52, mouth='o', eyes='side_l'); d = JH(img, 820, 0.55, t=t, mouth='laugh', headset=True)
        board(d, [("3 TOUCHDOWNS", CG), ("THEY COULDN'T STOP STARING", WHITE)], y0=880, w=860)
    elif k == 'pod':
        d = JH(img, 540, 0.62, fb=1700, t=t, mouth='flat', eyes='normal'); podium(d, 540, 1500, (30, 40, 60), 420)
        bubble(d, 540, 960, 860, 150, "\"WE HAD TO CHANGE SOMETHING.\"", 52)
    elif k == 'trash':
        d.polygon([(400, 1400), (680, 1400), (650, 1800), (430, 1800)], fill=(120, 125, 130), outline=(20, 20, 20)); scrap(d, 520, 1380, 0.4, 1.6); scrap(d, 580, 1360, 2.0, 1.3)
        label(d, "NO MORE KHAKIS", (200, 175, 125), 880, 90)
    elif k == 'bulk':
        for r in range(3):
            for c in range(4):
                x0 = 140 + c * 210; y0 = 1700 - r * 170; d.rectangle((x0, y0 - 150, x0 + 190, y0), fill=(190, 150, 100), outline=(100, 70, 40), width=5)
                text(d, (x0 + 95, y0 - 75), "NEON", F(FL, 40), fill=NEOND, stroke=0)
        label(d, "ORDERED IN BULK", NEON, 880, 90)
    elif k == 'outro':
        d = JH(img, 420, 0.55, t=t, mouth='smug', headset=True); vote(d, "NEON LINGERIE ALL SEASON?")
