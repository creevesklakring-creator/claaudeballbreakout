T = lambda i: SENT[i][0]
PG = (24, 48, 40); PY = (255, 184, 28); BK = (20, 20, 20); JLS = (192, 142, 106); MLS = (240, 205, 185)
CHARS['jl'] = player('10', (192, 142, 106), PG, numcol=WHITE, stroke=PY, pants=PY, hair=(28, 20, 14), style='short', trim=PY)
CHARS['ml'] = coach(MLS, PG, hair=(110, 80, 55), style='short', pants=(40, 40, 45))
CHARS['lb'] = player('52', (110, 72, 50), (10, 30, 70), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(20, 15, 10), style='short', big=True)
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE CORD'), dict(k='lr', t=T(1), title='THE LOCKER ROOM'), dict(k='stare', t=T(5), title='THE DISCOVERY'),
 dict(k='tie', t=T(7), title='THE ONLY LOGICAL THING'), dict(k='game', t=T(9), title='GAME DAY'), dict(k='code', t=T(11), title='THE CODE'),
 dict(k='def', t=T(14), title='THE DEFENSE'), dict(k='boot', t=T(16), title='THE BOOTLEG'), dict(k='chains', t=T(17), title='THE REFS'),
 dict(k='head', t=T(18), title='NO HEADSETS'), dict(k='fans', t=T(19), title='LAMBEAU'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FLD = stadium(PG, PY); LR = lockerroom(PG)
BG = {s['k']: (LR if s['k'] in ('lr', 'stare', 'tie') else FLD) for s in SCENES}
CORD = (190, 110, 150)
def navel(x, fb, sc): return sp(x, fb, sc, 450, 780)
def cord(d, a, b, t, sag=80, buzz=0.0):
    pts = []
    for i in range(41):
        q = i / 40; x = a[0] + (b[0] - a[0]) * q; y = a[1] + (b[1] - a[1]) * q + math.sin(q * math.pi) * sag + math.sin(q * 30 - t * 40) * 8 * buzz
        pts.append((x, y))
    d.line(pts, fill=(90, 40, 70), width=16); d.line(pts, fill=CORD, width=10)
def bare(d, x, fb, sc, skin):
    cx, cy, S = navel(x, fb, sc); d.rounded_rectangle((cx - 100 * S, cy - 55 * S, cx + 100 * S, cy + 50 * S), int(20 * S), fill=skin, outline=BK, width=4)
    d.ellipse((cx - 12 * S, cy - 12 * S, cx + 12 * S, cy + 12 * S), fill=(150, 90, 80)); return cx, cy
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'ml', 260, 0.56, mouth='smug'); P(img, 'jl', 800, 0.56, mouth='smug'); d = ImageDraw.Draw(img)
        a = bare(d, 260, FB, 0.56, MLS); b = bare(d, 800, FB, 0.56, JLS); cord(d, a, b, t, 120, buzz=0.6); label(d, "JORDAN LOVE. MATT LAFLEUR.", WHITE, 880, 74)
    elif k == 'lr':
        if t < T(2) + 2.5: d = P(img, 'jl', 540, 0.62, mouth='smile'); label(d, "NUMBER 10 CHANGES HIS SHIRT", WHITE, 880, 70)
        else:
            d = P(img, 'ml', 280, 0.58, mouth='o', eyes='wide'); P(img, 'jl', 760, 0.58, mouth='flat'); d = ImageDraw.Draw(img); b = bare(d, 760, FB, 0.58, JLS)
            cord(d, b, (b[0] + 220, b[1] + 30), t, 50)
            if t >= T(3): a = bare(d, 280, FB, 0.58, MLS); cord(d, a, (a[0] - 220, a[1] + 30), t, 50)
            label(d, "A LONG CORD..." if t < T(3) else ("HE HAS ONE TOO" if t >= T(4) else "LAFLEUR LIFTS HIS SHIRT"), WHITE, 880, 80)
    elif k == 'stare':
        d = P(img, 'ml', 280, 0.6, mouth='o', eyes='wide'); P(img, 'jl', 780, 0.6, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        a = bare(d, 280, FB, 0.6, MLS); b = bare(d, 780, FB, 0.6, JLS); cord(d, a, (a[0] - 200, a[1] + 30), t, 50); cord(d, b, (b[0] + 200, b[1] + 30), t, 50)
        label(d, "THEY STARE AT EACH OTHER" if t < T(6) else "NEVER BEEN CUT", WHITE, 880, 76)
    elif k == 'tie':
        d = P(img, 'ml', 300, 0.58, mouth='laugh'); P(img, 'jl', 780, 0.58, mouth='laugh'); d = ImageDraw.Draw(img)
        a = bare(d, 300, FB, 0.58, MLS); b = bare(d, 780, FB, 0.58, JLS); cord(d, a, b, t, 160)
        if t >= T(8): mx = (a[0] + b[0]) / 2; my = a[1] + 160; d.ellipse((mx - 30, my - 30, mx + 30, my + 30), fill=CORD, outline=(90, 40, 70), width=6); label(d, "TIED TOGETHER", (255, 200, 60), 880, 96)
        else: label(d, "THE ONLY LOGICAL THING", WHITE, 880, 80)
    elif k == 'game':
        d = P(img, 'ml', 170, 0.48, fb=1880, mouth='smug'); P(img, 'jl', 850, 0.48, fb=1700, mouth='smile'); d = ImageDraw.Draw(img)
        a = navel(170, 1880, 0.48); b = navel(850, 1700, 0.48); bz = 1.0 if t >= T(10) else 0.0; cord(d, a[:2], b[:2], t, 60, buzz=bz)
        label(d, "SIDELINE TO HUDDLE" if t < T(10) else "TAP... BZZZ", WHITE, 880, 90)
    elif k == 'code':
        d = P(img, 'ml', 260, 0.56, mouth='smug'); P(img, 'jl', 820, 0.56, mouth='smile'); d = ImageDraw.Draw(img)
        a = navel(260, FB, 0.56); b = navel(820, FB, 0.56); cord(d, a[:2], b[:2], t, 100, buzz=1.0)
        if t < T(12): board(d, [("• •", WHITE), ("RUN THE BALL", PY)], 900)
        elif t < T(13): board(d, [("—", WHITE), ("THROW IT DEEP", PY)], 900)
        else: board(d, [("• • •", WHITE), ("HE FORGOT THE PLAY", (255, 120, 100))], 900)
    elif k == 'def':
        if t < T(15): d = P(img, 'lb', 540, 0.62, mouth='o', eyes='wide'); text(d, (540, 1060), "???", F(FA, 120), fill=PY, stroke=8); label(d, "HOW ARE THEY SO FAST?", WHITE, 880, 80)
        else:
            d = P(img, 'lb', 540, 0.58, fb=FB - 120, mouth='o', eyes='wide'); cord(d, (0, 1640), (W, 1600), t, 30); d.polygon([(800, 1180), (900, 1170), (880, 1210)], fill=PY)
            label(d, "TRIPPED. FLAGGED FOR HOLDING.", WHITE, 880, 68)
    elif k == 'boot':
        x = 300 + ((t - T(16)) * 120) % 400; d = P(img, 'jl', x + 250, 0.5, fb=1700, mouth='laugh'); P(img, 'ml', x - 120, 0.5, fb=1880, mouth='yell'); d = ImageDraw.Draw(img)
        a = navel(x - 120, 1880, 0.5); b = navel(x + 250, 1700, 0.5); cord(d, a[:2], b[:2], t, 20); speedlines(d, x - 120, 1600, t); label(d, "LAFLEUR RUNS WITH HIM", WHITE, 880, 80)
    elif k == 'chains':
        d = P(img, 'ref', 540, 0.58, mouth='flat'); cord(d, (60, 1680), (1020, 1680), t, 20)
        for x in (150, 930): d.line((x, 1250, x, 1700), fill=(240, 120, 30), width=12); d.rectangle((x - 30, 1220, x + 30, 1260), fill=(240, 120, 30))
        label(d, "MEASURED WITH THE CHAINS", WHITE, 880, 76)
    elif k == 'head':
        d = P(img, 'ml', 540, 0.62, mouth='smug'); a = navel(540, FB, 0.62); cord(d, a[:2], (1080, 1500), t, 40, buzz=1.0)
        d.ellipse((140, 1500, 300, 1600), outline=(40, 40, 45), width=14); d.line((120, 1460, 320, 1640), fill=(220, 30, 40), width=14); label(d, "HEADSETS: RETIRED", WHITE, 880, 90)
    elif k == 'fans':
        for x, key in ((230, 'f1'), (540, 'f2'), (850, 'f1')): P(img, key, x, 0.48, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); label(d, "THIRD DOWN. EVERYBODY TAPS.", WHITE, 880, 74)
    elif k == 'outro':
        d = P(img, 'ml', 260, 0.56, mouth='flat'); P(img, 'jl', 820, 0.56, mouth='flat'); d = ImageDraw.Draw(img)
        a = navel(260, FB, 0.56); b = navel(820, FB, 0.56); cord(d, a[:2], b[:2], t, 100, buzz=0.5)
        sx = 540 + math.sin(t * 3) * 30; d.line((sx - 40, 1700, sx + 40, 1560), fill=(200, 200, 210), width=12); d.line((sx + 40, 1700, sx - 40, 1560), fill=(200, 200, 210), width=12)
        vote2(d, "WHAT IF SOMEBODY CUTS THE CORD?", "OFFENSE DIES", "THEY GROW NEW ONES")
