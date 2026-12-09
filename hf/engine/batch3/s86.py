T = lambda i: SENT[i][0]
JT = (0, 103, 120); JG = (215, 162, 42); JK = (16, 24, 32); SKP = (95, 62, 44)
CHARS['pw'] = player('11', SKP, JT, numcol=WHITE, stroke=JG, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=JG)
CHARS['tl'] = player('16', (238, 205, 180), JT, numcol=WHITE, stroke=JG, pants=WHITE, hair=(170, 130, 80), style='swoop', beard='full', trim=JG)
CHARS['tr'] = coach((215, 175, 145), JK, hair=(60, 45, 30), style='short')
CHARS['lb'] = player('54', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['sf'] = player('31', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['cb'] = player('24', (120, 80, 55), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['cam'] = civ((225, 190, 160), hair=(90, 70, 50))
SCENES = [dict(k='intro', t=0.0, title='THE BACK LEG'), dict(k='bump', t=T(1), title='HOW IT STARTED'), dict(k='out', t=T(2), title='ONE MORNING'),
 dict(k='cleat', t=T(4), title='THE TRAINERS'), dict(k='kick1', t=T(5), title='SUNDAY'), dict(k='mule', t=T(8), title='NEXT PLAY'),
 dict(k='noans', t=T(10), title='THE DEFENSE'), dict(k='mind', t=T(12), title='A MIND OF ITS OWN'), dict(k='tl', t=T(15), title='TREVOR LAWRENCE'),
 dict(k='smell', t=T(16), title='THE SMELL'), dict(k='fine', t=T(18), title='THE FINES'), dict(k='outro', t=T(19), title='YOU DECIDE')]
FIELD = stadium(JT, JG); LOCK = lockerroom((0, 90, 105))
BG = dict(intro=FIELD, bump=LOCK, out=LOCK, cleat=LOCK, kick1=FIELD, mule=FIELD, noans=FIELD, mind=FIELD, tl=FIELD, smell=LOCK, fine=LOCK, outro=FIELD)
def leg(d, cx, fb, sc, t=0, ang=0.0, cleat=True, side=1, L=1.0, stink_=False):
    x0, y0, S = sp(cx, fb, sc, 450 + side * 120, 560); S *= 1.45
    a1 = math.radians(-30 + ang) if side > 0 else math.radians(210 - ang)
    kx, ky = x0 + math.cos(a1) * 260 * S * L, y0 + math.sin(a1) * 260 * S * L
    a2 = a1 + math.radians(70 * side)
    fx, fy = kx + math.cos(a2) * 250 * S * L, ky + math.sin(a2) * 250 * S * L
    d.line((x0, y0, kx, ky), fill=(20, 20, 20), width=max(6, int(92 * S))); d.line((x0, y0, kx, ky), fill=WHITE, width=max(4, int(78 * S)))
    d.line((kx, ky, fx, fy), fill=(20, 20, 20), width=max(5, int(70 * S))); d.line((kx, ky, fx, fy), fill=SKP, width=max(4, int(58 * S)))
    d.ellipse((kx - 40 * S, ky - 40 * S, kx + 40 * S, ky + 40 * S), fill=SKP, outline=(20, 20, 20), width=max(2, int(5 * S)))
    for i in range(6):
        hx = kx + (fx - kx) * (0.2 + i * 0.12); hy = ky + (fy - ky) * (0.2 + i * 0.12)
        d.line((hx, hy, hx + 14 * S * side, hy - 18 * S), fill=(20, 15, 10), width=max(2, int(4 * S)))
    fa = a2 + math.radians(90 * side); tx, ty = fx + math.cos(fa) * 90 * S, fy + math.sin(fa) * 90 * S
    if cleat:
        d.line((fx, fy, tx, ty), fill=(20, 20, 20), width=max(6, int(70 * S))); d.line((fx, fy, tx, ty), fill=JK, width=max(5, int(56 * S)))
    else:
        d.line((fx, fy, tx, ty), fill=(20, 20, 20), width=max(6, int(70 * S))); d.line((fx, fy, tx, ty), fill=SKP, width=max(5, int(56 * S)))
        d.ellipse((tx - 22 * S, ty - 18 * S, tx + 22 * S, ty + 18 * S), fill=(230, 200, 60), outline=(150, 120, 30), width=max(2, int(4 * S)))
    if stink_:
        for i in range(3): stink(d, tx - 40 + i * 50, ty - 80, t + i * 0.4, (230, 210, 120))
    return tx, ty
def PW(img, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb
    ang = kw.pop('ang', 0.0); cl = kw.pop('cleat', True); L = kw.pop('L', 1.0); stk = kw.pop('stk', False)
    d = P(img, 'pw', x, sc, fb=fb, **kw); return d, leg(d, x, fb, sc, t, ang, cl, 1, L, stk)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        ph = (t * 1.5) % 1; d = P(img, 'lb', 820, 0.55, angle=-ph * 70, mouth='o', eyes='wide'); d, _ = PW(img, 340, 0.62, t=t, ang=-40 + ph * 60, mouth='smug')
        label(d, "PARKER WASHINGTON GREW A BACK LEG", JG, 880, 60)
    elif k == 'bump':
        d = P(img, 'pw', 540, 0.68, mouth='o', eyes='side_l'); x, y, S = sp(540, FB, 0.68, 600, 520); d.ellipse((x - 30, y - 50, x + 60, y + 30), fill=SKP, outline=(20, 20, 20), width=4)
        label(d, "A WEIRD BUMP", WHITE, 880, 90)
    elif k == 'out':
        L = min(1.0, 0.3 + (t - T(2)) * 0.5); d, (tx, ty) = PW(img, 360, 0.62, t=t, ang=20, cleat=False, L=L, mouth='o', eyes='wide')
        label(d, step(t, [(T(2), "A FULL LEG"), (T(3), "HAIRY SHIN"), (T(3) + 2.4, "SIZE 13"), (T(3) + 3.6, "CRUSTY YELLOW TOENAIL")]), (230, 200, 60), 880, 76)
    elif k == 'cleat':
        d = P(img, 'tr', 820, 0.55, mouth='o', eyes='wide'); d, _ = PW(img, 360, 0.6, t=t, ang=20, mouth='smile'); label(d, "THEY JUST GAVE IT A CLEAT", WHITE, 880, 74)
    elif k == 'kick1':
        if t < T(6):
            d = P(img, 'lb', 860 - (t - T(5)) * 120, 0.55, angle=-15, mouth='yell', eyes='angry'); d, _ = PW(img, 330, 0.6, t=t, arm_up=True, mouth='smug'); x, y, S = sp(330, FB, 0.6, 680, 200); ball(img, x, y, 0.7); d = ImageDraw.Draw(img)
            label(d, "LINEBACKER INCOMING", WHITE, 880, 80)
        else:
            ph = min(1, (t - T(6)) / 0.6); d = P(img, 'lb', 760 + ph * 120, 0.55, angle=-ph * 160 if t >= T(7) else -ph * 40, mouth='o', eyes='sleep'); d, _ = PW(img, 330, 0.6, t=t, ang=-60 + ph * 40, mouth='laugh')
            text(d, (700, 1000), "FACE MASK!" if t < T(7) else "FLIP!", F(FL, 90), fill=JG, stroke=8)
    elif k == 'mule':
        ph = min(1, max(0, (t - T(9)) / 0.8)); d = P(img, 'sf', 120 - ph * 50, 0.5 * (1 - ph * 0.5), fb=FB - ph * 900, angle=ph * 200, mouth='o', eyes='wide')
        d = P(img, 'pw', 560, 0.62, mouth='smug'); leg(d, 560, FB, 0.62, t, ang=-20 * ph, side=-1)
        label(d, "MULE KICK" if t >= T(9) else "GRABBED FROM BEHIND", JG, 880, 84)
        if ph > 0.5: text(d, (300, 700), "THIRD ROW", F(FL, 60), fill=WHITE, stroke=6)
    elif k == 'noans':
        board(d, [("TACKLE FROM FRONT", (255, 90, 90)), ("TACKLE FROM SIDE", (255, 90, 90)), ("TACKLE FROM BEHIND", (255, 90, 90))], y0=780, w=760)
        ph = (t * 2) % 1; d, _ = PW(img, 540, 0.55, fb=1880, t=t, ang=-40 + ph * 50, mouth='smug')
    elif k == 'mind':
        if t < T(13): d, _ = PW(img, 540, 0.64, t=t, ang=30 * math.sin(t * 5), mouth='flat', eyes='side_l'); label(d, "IT HAS A MIND OF ITS OWN", WHITE, 880, 70)
        elif t < T(14):
            d = P(img, 'cb', 820, 0.55, angle=-30, mouth='o', eyes='wide'); d, _ = PW(img, 360, 0.6, t=t, ang=-50, mouth='o', eyes='wide'); label(d, "DURING THE ANTHEM", WHITE, 880, 80)
        else:
            d = P(img, 'cam', 820, 0.55, angle=-40, mouth='o', eyes='wide'); d.rectangle((900, 1300, 1040, 1400), fill=(40, 40, 45)); d, _ = PW(img, 360, 0.6, t=t, ang=-50, mouth='o', eyes='wide'); label(d, "THE CAMERAMAN", WHITE, 880, 80)
    elif k == 'tl':
        d = P(img, 'tl', 820, 0.58, angle=-25, mouth='o', eyes='wide'); d, _ = PW(img, 360, 0.6, t=t, ang=-55, mouth='flat', eyes='angry'); label(d, "FOR OVERTHROWING HIM", WHITE, 880, 76)
    elif k == 'smell':
        d, _ = PW(img, 400, 0.62, t=t, ang=20, cleat=False, stk=True, mouth='flat', eyes='sleep')
        if t >= T(17) + 2.0:
            for i in range(5): stink(d, 600 + i * 70, 1100, t + i * 0.3, (230, 210, 120))
        label(d, "NEVER GOT A SOCK" if t < T(17) + 2.0 else "CHEESE LEFT IN A HOT CAR", (230, 210, 120), 880, 74)
    elif k == 'fine':
        d, _ = PW(img, 360, 0.6, t=t, ang=20, mouth='flat'); d.rectangle((650, 1150, 950, 1500), fill=WHITE, outline=(20, 20, 20), width=6)
        text(d, (800, 1230), "FINED", F(FL, 60), fill=(220, 40, 40), stroke=0); text(d, (800, 1330), "ILLEGAL USE", F(FL, 36), fill=(20, 20, 20), stroke=0); text(d, (800, 1390), "OF A LEG", F(FL, 36), fill=(20, 20, 20), stroke=0)
        label(d, "EVERY. SINGLE. WEEK.", WHITE, 880, 80)
    elif k == 'outro':
        d, _ = PW(img, 420, 0.55, t=t, ang=20 * math.sin(t * 3), mouth='smug'); vote(d, "BAN PARKER'S BACK LEG?")
