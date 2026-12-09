T = lambda i: SENT[i][0]
GB = (29, 66, 138); GG = (255, 199, 44); BK = (20, 20, 20); SCS = (165, 115, 82); CORD = (190, 110, 150)
CHARS['sc'] = player('30', SCS, GB, numcol=GG, stroke=BK, pants=GB, hair=(25, 18, 12), style='short', beard='stubble', trim=GG)
CHARS['dg'] = player('23', (88, 58, 40), GB, numcol=GG, stroke=BK, pants=GB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=GG)
CHARS['sk'] = coach((238, 208, 190), (40, 45, 60), hair=(205, 205, 205), style='short', pants=(40, 40, 50))
CHARS['bb'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
CHARS['op'] = player('8', (120, 80, 55), (120, 30, 40), numcol=WHITE, stroke=BK, pants=(120, 30, 40), hair=(20, 15, 10), style='short')
CHARS['dr'] = civ((235, 205, 185), hair=(150, 120, 80), style='balding', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('sc', 'dg', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE CORD'), dict(k='prac', t=T(1), title='WARRIORS PRACTICE'), dict(k='cord', t=T(3), title='STEPH CURRY'),
 dict(k='grow', t=T(7), title='ANOTHER INCH'), dict(k='trip', t=T(11), title='DRAYMOND GREEN'), dict(k='hose', t=T(12), title='STEVE KERR'),
 dict(k='shoot', t=T(13), title='HE KEPT SHOOTING'), dict(k='boy', t=T(16), title='THE BALL BOY'), dict(k='sling', t=T(17), title='THE SLINGSHOT'),
 dict(k='basket', t=T(20), title='BY CHRISTMAS'), dict(k='fans', t=T(21), title='THE FRONT ROW'), dict(k='store', t=T(22), title='THE TEAM STORE'),
 dict(k='doc', t=T(23), title='THE DOCTORS'), dict(k='outro', t=T(24), title='YOU DECIDE')]
CT = court(GB, GG, name='GOLDEN STATE'); BG = {s['k']: CT for s in SCENES}
def navel(x, fb, sc): return sp(x, fb, sc, 450, 835)
def cord(d, pts):
    d.line(pts, fill=(90, 40, 70), width=16, joint='curve'); d.line(pts, fill=CORD, width=10, joint='curve')
def cord_to(d, a, b, t, sag=60, wig=8):
    pts = [(a[0] + (b[0] - a[0]) * q + math.sin(q * 9 + t * 4) * wig, a[1] + (b[1] - a[1]) * q + math.sin(q * math.pi) * sag) for q in [i / 40 for i in range(41)]]; cord(d, pts)
def SC(img, x, sc=0.6, fb=None, L=0, t=0, end=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'sc', x, sc, fb=fb, **kw); cx, cy, S = navel(x, fb, sc)
    d.rounded_rectangle((cx - 75 * S, cy - 30 * S, cx + 75 * S, cy + 28 * S), int(14 * S), fill=SCS, outline=BK, width=4); d.ellipse((cx - 13 * S, cy - 13 * S, cx + 13 * S, cy + 13 * S), fill=(150, 90, 80))
    if end is not None: cord_to(d, (cx, cy), end, t); return d
    if L > 0:
        floor = fb - 10; side = cx + 150 * S; pts = [(cx + (side - cx) * i / 6, cy + 20 * S * (i / 6) ** 2) for i in range(7)]; drop = min(L, floor - pts[-1][1]); y0 = pts[-1][1]; pts += [(side + math.sin(i / 8 + t * 3) * 6, y0 + drop * i / 20) for i in range(1, 21)]; cx = side
        rest = L - drop
        if rest > 0: pts += [(cx - rest * i / 20, floor - abs(math.sin(i / 3 + t * 2)) * 10) for i in range(1, 21)]
        cord(d, pts)
    return d
def hose(d, x, y, n=4, s=1.0):
    for i in range(n): d.ellipse((x - (90 - i * 10) * s, y - 30 * s - i * 14 * s, x + (90 - i * 10) * s, y + 30 * s - i * 14 * s), outline=(90, 40, 70), width=14); d.ellipse((x - (90 - i * 10) * s, y - 30 * s - i * 14 * s, x + (90 - i * 10) * s, y + 30 * s - i * 14 * s), outline=CORD, width=8)
def bball(d, x, y, r=40):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 120, 40), outline=BK, width=4); d.line((x - r, y, x + r, y), fill=BK, width=3); d.arc((x - r * 0.6, y - r, x + r * 0.6, y + r), 90, 270, fill=BK, width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = SC(img, 540, 0.62, L=520, t=t, mouth='smile'); label(d, "STEPH CURRY'S UMBILICAL CORD", WHITE, 880, 64)
    elif k == 'prac':
        d = SC(img, 540, 0.62, L=0 if t < T(2) + 2.5 else 160, t=t, mouth='smile', arm_up=t < T(2) + 2.5)
        label(d, "WARRIORS PRACTICE" if t < T(2) else ("NUMBER 30 HITS A THREE" if t < T(2) + 2.5 else "SOMETHING SLIPS OUT"), WHITE, 880, 80)
    elif k == 'cord':
        d = SC(img, 540, 0.62, L=300, t=t, mouth='o' if t < T(6) else 'smile', eyes='wide' if t < T(6) else 'normal')
        if t < T(4): label(d, "A LONG PINK CORD", WHITE, 880, 90)
        elif t < T(5): label(d, "HIS UMBILICAL CORD", CORD, 880, 90)
        elif t < T(6): counter(d, "STILL ATTACHED: 38 YEARS", (255, 120, 100), 900)
        else: bubble(d, 540, 990, 560, 110, "BEEN THERE THE\nWHOLE TIME", 46)
    elif k == 'grow':
        inch = sum(t >= T(i) for i in (7, 8, 9)) + (1 if t >= T(10) else 0); d = SC(img, 540, 0.62, L=300 + inch * 140, t=t, mouth='laugh', arm_up=t < T(10))
        if t < T(10): counter(d, f"+{inch} INCH" + ("ES" if inch > 1 else ""), GG, 900)
        else: label(d, "DRAGGING ON THE FLOOR", WHITE, 880, 84)
    elif k == 'trip':
        d = SC(img, 260, 0.52, fb=1880, L=900, t=t, mouth='smile'); d = P(img, 'dg', 760, 0.56, fb=1880, mouth='o', eyes='wide', angle=-14); speedlines(d, 760, 1400, t)
        label(d, "NUMBER 23 KEEPS TRIPPING", WHITE, 880, 78)
    elif k == 'hose':
        d = P(img, 'sk', 300, 0.56, mouth='yell', arm_up=True); d = SC(img, 780, 0.56, L=200, t=t, mouth='smile'); hose(d, 560, 1800, 4)
        label(d, "TIMEOUT. COIL THE CORD.", WHITE, 880, 80)
    elif k == 'shoot':
        n = 10 if t >= T(15) else 0; d = SC(img, 540, 0.62, L=400 + (500 if n else 0), t=t, mouth='smug', arm_up=True); bball(d, 700, 1000 - ((t * 400) % 300), 40)
        if t < T(14): label(d, "STEPH DID NOT CARE", WHITE, 880, 84)
        elif t < T(15): label(d, "HE KEPT SHOOTING", WHITE, 880, 90)
        else: counter(d, "10 THREES = 10 INCHES", GG, 900)
    elif k == 'boy':
        x = 760 - ((t - T(16)) * 120) % 300; cx, cy, S = navel(x, 1880, 0.5); d = SC(img, x, 0.5, fb=1880, t=t, end=(x - 380, 1620), mouth='smile'); d = P(img, 'bb', x - 420, 0.4, fb=1900, mouth='flat'); d = ImageDraw.Draw(img)
        label(d, "A BALL BOY. ONE JOB.", WHITE, 880, 84)
    elif k == 'sling':
        if t < T(17) + 3.0:
            pull = min(1, (t - T(17)) / 2.5); d = P(img, 'op', 820, 0.54, fb=1880, mouth='smug'); hx, hy = sp(820, 1880, 0.54, 300, 700)[:2]
            d = SC(img, 380, 0.56, t=t, end=(hx, hy), mouth='o' if pull > 0.6 else 'smile'); label(d, "DEFENDERS GRAB THE CORD", WHITE, 880, 74)
        elif t < T(18): x = 380 - (t - T(17) - 3.0) * 600; d = SC(img, max(150, x), 0.56, L=200, t=t, mouth='laugh'); speedlines(d, max(150, x) + 200, 1400, t); label(d, "SLINGSHOT TO THE CORNER", WHITE, 880, 74)
        else: d = SC(img, 200, 0.56, L=300, t=t, mouth='laugh', arm_up=True); bball(d, 540, 1050, 44); burst(d, 700, 1150, 1.2, "SPLASH" if t < T(19) else "+1 INCH")
    elif k == 'basket':
        d.rectangle((100, 1700, 1000, 1760), fill=(120, 90, 60), outline=BK, width=6); d.rounded_rectangle((640, 1520, 900, 1700), 20, fill=(220, 200, 150), outline=BK, width=6)
        for i in range(5): d.arc((660 + i * 30, 1480 + (i % 2) * 20, 860 - i * 10, 1580), 180, 360, fill=CORD, width=12)
        d = SC(img, 330, 0.56, fb=1700, t=t, end=(760, 1520), mouth='smile'); label(d, "A LAUNDRY BASKET UNDER THE BENCH", WHITE, 880, 60)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.42, fb=1900, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); cord(d, [(i * 27, 1640 + math.sin(i / 3 + t * 3) * 20) for i in range(41)])
        label(d, "FANS HOLD IT DURING FREE THROWS", WHITE, 880, 62)
    elif k == 'store':
        d.rounded_rectangle((200, 1100, 880, 1700), 20, fill=(240, 240, 245), outline=BK, width=8); text(d, (540, 1170), "TEAM STORE", F(FA, 60), fill=GB, stroke=0)
        for i in range(3): cord(d, [(300 + i * 200 + math.sin(j / 2) * 20, 1280 + j * 15) for j in range(20)]); text(d, (300 + i * 200, 1620), "$30/FT", F(FA, 34), fill=BK, stroke=0)
        label(d, "SOLD BY THE FOOT", WHITE, 880, 90)
    elif k == 'doc':
        d = P(img, 'dr', 260, 0.54, mouth='smile', arm_up=True); d = SC(img, 760, 0.58, L=400, t=t, mouth='yell'); d = ImageDraw.Draw(img)
        d.line((380, 1560, 470, 1490), fill=(180, 185, 190), width=10); d.line((380, 1490, 470, 1560), fill=(180, 185, 190), width=10)
        bubble(d, 760, 990, 360, 110, "NO.", 70) if t > T(23) + 2 else label(d, "DOCTORS OFFER TO CUT IT", WHITE, 880, 76)
    elif k == 'outro':
        d = SC(img, 540, 0.6, L=900, t=t, mouth='smug'); vote2(d, "400 THREES = HOW LONG?", "33 FEET", "MILES")
