T = lambda i: SENT[i][0]
NR = (170, 0, 0); NG = (173, 153, 93); DRC = (85, 60, 35); DRD = (40, 26, 16)
CHARS['cmc'] = player('23', (238, 205, 180), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(110, 75, 45), style='short', trim=NG)
CHARS['bp'] = player('13', (238, 205, 180), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(120, 85, 50), style='short', trim=NG)
CHARS['gk'] = player('85', (235, 200, 175), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(120, 85, 50), style='swoop', beard='full', big=True, trim=NG)
CHARS['ks'] = coach((232, 196, 170), (30, 30, 35), hair=(90, 70, 50), style='short', beard='stubble')
CHARS['lb'] = player('54', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['de'] = player('97', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), big=True, beard='full')
CHARS['sf'] = player('31', (120, 80, 55), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='stubble')
SCENES = [dict(k='intro', t=0.0, title='NIPPLE DREADS'), dict(k='hairs', t=T(1), title='HOW IT STARTED'), dict(k='thu', t=T(4), title='THURSDAY'),
 dict(k='team', t=T(5), title='THE LOCKER ROOM'), dict(k='alive', t=T(6), title='SUNDAY'), dict(k='cl', t=T(7), title='THE CLOTHESLINE'),
 dict(k='slam', t=T(8), title='THE LEFT ONE'), dict(k='slap', t=T(9), title='THE RIGHT ONE'), dict(k='ks', t=T(10), title='KYLE SHANAHAN'),
 dict(k='stats', t=T(13), title='THE STAT LINE'), dict(k='face', t=T(16), title='15 YARDS'), dict(k='smell', t=T(17), title='THE SMELL'),
 dict(k='purdy', t=T(19), title='THE HANDOFF'), dict(k='nip', t=T(20), title='THE PLAY'), dict(k='outro', t=T(21), title='YOU DECIDE')]
FIELD = stadium(NR, NG); LOCK = lockerroom((150, 20, 20))
BG = dict(intro=FIELD, hairs=LOCK, thu=LOCK, team=LOCK, alive=FIELD, cl=FIELD, slam=FIELD, slap=FIELD, ks=FIELD, stats=FIELD, face=FIELD, smell=LOCK, purdy=FIELD, nip=FIELD, outro=FIELD)
def dread(d, x0, y0, x1, y1, t, S=1.0, wig=1.0, seed=0):
    pts = []
    for i in range(13):
        f = i / 12; mx = x0 + (x1 - x0) * f; my = y0 + (y1 - y0) * f
        nx, ny = -(y1 - y0), (x1 - x0); L = math.hypot(nx, ny) or 1
        w = math.sin(f * 6 + t * 7 + seed) * 22 * S * wig * math.sin(f * 3.14)
        pts.append((mx + nx / L * w, my + ny / L * w))
    d.line(pts, fill=DRD, width=max(4, int(60 * S))); d.line(pts, fill=DRC, width=max(3, int(46 * S)))
    for i in range(1, 12, 2): px, py = pts[i]; d.ellipse((px - 11 * S, py - 11 * S, px + 11 * S, py + 11 * S), fill=(150, 130, 80))
    tx, ty = pts[-1]; d.ellipse((tx - 32 * S, ty - 32 * S, tx + 32 * S, ty + 32 * S), fill=DRC, outline=DRD, width=max(2, int(4 * S)))
def dreads(d, cx, fb, sc, t, targets=None, L=1.0):
    for j, s in enumerate((-1, 1)):
        x, y, S = chestpt(cx, fb, sc, s)
        if targets and targets[j]: tx, ty = targets[j]
        else: tx, ty = x + s * 30 * S + math.sin(t * 3 + j) * 40 * S, y + 520 * S * L
        dread(d, x, y, tx, ty, t, S * (0.5 + 0.5 * min(1, L)), seed=j * 2)
def CM(img, x, sc=0.62, fb=None, t=0, L=1.0, targets=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cmc', x, sc, fb=fb, **kw)
    if L > 0: dreads(d, x, fb, sc, t, targets, L)
    return d
def trash(d, x, y, s=1.0):
    d.polygon([(x - 90 * s, y - 150 * s), (x + 90 * s, y - 150 * s), (x + 70 * s, y + 100 * s), (x - 70 * s, y + 100 * s)], fill=(120, 125, 130), outline=(20, 20, 20))
    d.rectangle((x - 100 * s, y - 170 * s, x + 100 * s, y - 145 * s), fill=(90, 95, 100), outline=(20, 20, 20))
def glove(d, x, y, s=1.0):
    d.rounded_rectangle((x - 40 * s, y - 50 * s, x + 40 * s, y + 50 * s), int(20 * s), fill=(250, 240, 120), outline=(20, 20, 20), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'lb', 800, 0.58, angle=-25 + math.sin(t * 4) * 5, mouth='o', eyes='wide'); x, y, S = sp(800, FB, 0.58, 450, 450)
        d = CM(img, 330, 0.64, t=t, targets=[None, (x - 40, y)], mouth='smug', eyes='angry')
        label(d, "CMC'S NIPPLE DREADS BLOCK FOR HIM", (230, 200, 140), 880, 60)
    elif k == 'hairs':
        L = 0.05 if t < T(2) else (0.35 if t < T(3) else 0.7)
        d = CM(img, 540, 1.3, fb=FB + 560, t=t, L=L, mouth='o', eyes='wide' if t >= T(2) else 'side_l')
        label(d, step(t, [(T(1), "TWO LITTLE HAIRS"), (T(2), "THEN THEY GREW"), (T(3), "AND GREW")]), WHITE, 900, 84)
    elif k == 'thu':
        d = CM(img, 540, 0.68, t=t, L=1.2, mouth='smug'); flies(d, 540, 1500, t, 5)
        label(d, "THICK. CRUSTY. KNEE LENGTH." if t < T(4) + 3.5 else "LIKE WET MOP HEADS", (230, 200, 140), 880, 74)
    elif k == 'team':
        d = P(img, 'bp', 150, 0.5, mouth='o', eyes='wide'); d = P(img, 'gk', 930, 0.5, mouth='flat', eyes='side_l'); d = CM(img, 540, 0.6, t=t, L=1.2, mouth='smile')
        label(d, "WHAT ARE THEY MADE OF?" if t < T(5) + 2.4 else "NOBODY WANTS TO KNOW", WHITE, 880, 76)
    elif k == 'alive':
        ph = min(1, (t - T(6)) / 2.0); x, y, S = sp(540, FB, 0.66, 450, 700)
        tg = [(x - 260 - 60 * math.sin(t * 5), y - 300 * ph + 200), (x + 260 + 60 * math.sin(t * 5 + 1), y - 300 * ph + 200)]
        d = CM(img, 540, 0.66, t=t, targets=tg, mouth='laugh', arm_up=True); x2, y2, _ = sp(540, FB, 0.66, 680, 200); ball(img, x2, y2, 0.7); d = ImageDraw.Draw(img)
        label(d, "THEY CAME ALIVE", (230, 200, 140), 880, 90)
    elif k == 'cl':
        ang = -min(80, (t - T(7)) * 70); d = P(img, 'lb', 820, 0.6, angle=ang, mouth='o', eyes='wide'); x, y, S = sp(820, FB, 0.6, 450, 420)
        d = CM(img, 300, 0.6, t=t, targets=[None, (x, y)], mouth='smug', eyes='angry'); text(d, (700, 1150), "CLOTHESLINE!", F(FL, 70), fill=(255, 220, 60), stroke=8)
    elif k == 'slam':
        up = (t - T(8)) < 1.6
        if up: d = P(img, 'de', 760, 0.55, fb=1500, angle=20, mouth='o', eyes='wide'); x, y, S = sp(760, 1500, 0.55, 450, 700)
        else: d = P(img, 'de', 780, 0.55, fb=FB + 40, angle=-80, mouth='o', eyes='sleep'); x, y = 740, 1780; text(d, (780, 1500), "SLAM!", F(FL, 90), fill=(255, 220, 60), stroke=8)
        d = CM(img, 300, 0.62, t=t, targets=[(x, y), None], mouth='yell', eyes='angry')
    elif k == 'slap':
        d = P(img, 'sf', 780, 0.6, mouth='o', eyes='wide'); hx, hy = 620 + math.sin(t * 12) * 60, 1250
        d.chord((hx - 70, hy - 60, hx + 70, hy + 60), 180, 360, fill=WHITE, outline=(20, 20, 20), width=6)
        d = CM(img, 300, 0.6, t=t, targets=[None, (hx, hy)], mouth='laugh')
        if int(t * 4) % 2: text(d, (760, 1050), "SLAP!", F(FL, 90), fill=(255, 220, 60), stroke=8)
    elif k == 'ks':
        trash(d, 800, 1700, 1.4); d = P(img, 'ks', 400, 0.62, mouth='yell' if t >= T(11) else 'smug', arm_up=t < T(11), headset=True)
        if t < T(11): d.rectangle((560, 1200, 700, 1380), fill=WHITE, outline=(20, 20, 20), width=4); text(d, (630, 1290), "FB", F(FL, 50), fill=NR, stroke=0); label(d, "FULLBACK PACKAGE: TRASH", WHITE, 880, 74)
        else: bubble(d, 540, 960, 880, 180, "\"WE DON'T NEED A FULLBACK.\nWE HAVE THE NIPPLES.\"" if t >= T(12) else "\"WE DON'T NEED A FULLBACK\nANYMORE.\"", 52)
    elif k == 'stats':
        d = CM(img, 330, 0.5, t=t, L=1.2, mouth='smug')
        rows = [("NIPPLE DREADS", (230, 200, 140))]
        if t >= T(14): rows.append(("PANCAKES: 11", WHITE))
        if t >= T(15): rows.append(("HOLDING: 2", (255, 90, 90)))
        board(d, rows, y0=880, w=640)
    elif k == 'face':
        d = P(img, 'sf', 760, 0.64, mouth='o', eyes='wide'); x, y, S = sp(760, FB, 0.64, 450, 400)
        d = CM(img, 300, 0.62, t=t, targets=[None, (x, y)], mouth='smug')
        for i in range(3): d.arc((x - 110 + i * 10, y - 90 + i * 40, x + 110 - i * 10, y - 30 + i * 40), 0, 180, fill=DRC, width=26)
        d.rounded_rectangle((880, 1720, 1010, 1800), 12, fill=(250, 210, 0)); label(d, "UNNECESSARY ROUGHNESS", (250, 210, 0), 880, 70)
    elif k == 'smell':
        d = CM(img, 540, 0.66, t=t, L=1.2, mouth='smile')
        for i in range(4): stink(d, 360 + i * 120, 1200 + (i % 2) * 80, t + i * 0.3, (230, 220, 160))
        label(d, "THE SMELL..." if t < T(18) else "GYM BAG FULL OF HOT RANCH", (230, 220, 160), 880, 70)
    elif k == 'purdy':
        d = CM(img, 760, 0.6, t=t, L=1.2, mouth='smile'); d = P(img, 'bp', 320, 0.6, mouth='flat', eyes='side_l', arm_up=True)
        x, y, S = sp(320, FB, 0.6, 680, 200); glove(d, x, y, 1.2); label(d, "GLOVES ONLY", (250, 240, 120), 880, 90)
    elif k == 'nip':
        d = CM(img, 540, 0.66, t=t, L=1.2, mouth='smug', eyes='angry'); label(d, "THE NIP AND TUCK", (230, 200, 140), 880, 100)
    elif k == 'outro':
        d = CM(img, 420, 0.55, t=t, L=1.2, mouth='smile'); vote(d, "NIPPLE DREADS TO THE PRO BOWL?")
