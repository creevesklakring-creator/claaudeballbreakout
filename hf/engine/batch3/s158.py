T = lambda i: SENT[i][0]
PN = (0, 45, 98); PG = (253, 187, 48); BK = (20, 20, 20); JHS = (238, 205, 185)
CHARS['jh'] = player('32', JHS, PN, numcol=PG, stroke=BK, pants=PN, hair=(120, 85, 55), style='short', beard='stubble', big=True, trim=PG)
CHARS['jhc'] = civ(JHS, hair=(120, 85, 55), style='short', beard='stubble', outfit='shirt')
CHARS['st1'] = player('0', (100, 66, 46), PN, numcol=PG, stroke=BK, pants=PN, hair=(20, 15, 10), style='short', trim=PG)
CHARS['fo'] = civ((230, 200, 180), hair=(150, 150, 155), style='balding', outfit='shirt')
BENCH = [player(n, c, PN, numcol=PG, stroke=BK, pants=PN, hair=h, style='short', trim=PG) for n, c, h in (('5', (120, 80, 55), (20, 15, 10)), ('14', (230, 200, 175), (90, 60, 30)), ('25', (95, 62, 44), (20, 15, 10)))]
for _i, _c in enumerate(BENCH): CHARS['b%d' % _i] = _c
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('jh', 'st1', 'b0', 'b1', 'b2'): CHARS[_k]['bball'] = True
def street(c1=(250, 220, 170), c2=(160, 190, 230)):
    im = grad(c2, c1); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(150, 150, 155))
    for i in range(4): d.rectangle((40 + i * 270, 1080 - (i % 2) * 120, 250 + i * 270, 1560), fill=(200 - i * 15, 190 - i * 10, 210), outline=(120, 120, 130), width=4)
    return im
    im = grad((120, 85, 60), (80, 55, 40)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(150, 110, 75))
    d.rounded_rectangle((700, 1060, 1020, 1220), 20, fill=(60, 40, 30), outline=(30, 20, 15), width=6); text(d, (860, 1140), "COFFEE", F(FA, 90), fill=(240, 220, 190), stroke=0)
    return im
def sign(d, x, y, txt, s=1.0, col=WHITE):
    d.line((x, y + 70 * s, x, y + 260 * s), fill=(140, 100, 60), width=max(4, int(12 * s)))
    d.rounded_rectangle((x - 170 * s, y - 70 * s, x + 170 * s, y + 70 * s), int(10 * s), fill=col, outline=BK, width=max(3, int(5 * s)))
    lines = txt.split('\n')
    for i, ln in enumerate(lines): text(d, (x, y + (i - (len(lines) - 1) / 2) * 50 * s), ln, F(FA, int(42 * s)), fill=BK, stroke=0)
def bike(d, x, y, s=1.0):
    for wx in (-110, 110): d.ellipse((x + wx * s - 80 * s, y - 80 * s, x + wx * s + 80 * s, y + 80 * s), outline=BK, width=max(3, int(8 * s)))
    d.line((x - 110 * s, y, x, y - 100 * s, x + 110 * s, y, x - 20 * s, y), fill=(40, 140, 80), width=max(3, int(10 * s)))
def tote(d, x, y, s=1.0):
    d.arc((x - 50 * s, y - 120 * s, x + 50 * s, y - 20 * s), 180, 360, fill=(200, 190, 160), width=max(3, int(10 * s))); d.rectangle((x - 80 * s, y - 70 * s, x + 80 * s, y + 90 * s), fill=(235, 225, 195), outline=BK, width=4)
    text(d, (x, y + 10 * s), "TOTE", F(FA, int(34 * s)), fill=(60, 120, 70), stroke=0)
def latte(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y - 70 * s), (x + 50 * s, y - 70 * s), (x + 38 * s, y + 60 * s), (x - 38 * s, y + 60 * s)], fill=WHITE, outline=BK); d.rectangle((x - 40 * s, y - 20 * s, x + 40 * s, y + 20 * s), fill=(170, 120, 80))
def otter(d, x, y, s=1.0):
    d.ellipse((x - 90 * s, y - 50 * s, x + 90 * s, y + 50 * s), fill=(120, 85, 55), outline=BK, width=4); d.ellipse((x + 40 * s, y - 90 * s, x + 130 * s, y - 10 * s), fill=(140, 100, 65), outline=BK, width=4)
    d.ellipse((x + 85 * s, y - 70 * s, x + 101 * s, y - 54 * s), fill=BK); d.ellipse((x + 110 * s, y - 50 * s, x + 126 * s, y - 38 * s), fill=BK)
def tomato(d, x, y, s=1.0):
    d.line((x, y, x, y - 90 * s), fill=(60, 150, 60), width=max(3, int(8 * s))); d.ellipse((x - 30 * s, y - 130 * s, x + 30 * s, y - 70 * s), fill=(220, 40, 40), outline=BK, width=3)
def ev(d, x, y, s=1.0):
    d.rounded_rectangle((x - 210 * s, y - 100 * s, x + 210 * s, y), int(40 * s), fill=(230, 235, 240), outline=BK, width=5); d.rounded_rectangle((x - 120 * s, y - 170 * s, x + 110 * s, y - 90 * s), int(30 * s), fill=(150, 200, 230), outline=BK, width=5)
    for wx in (-130, 130): d.ellipse((x + wx * s - 40 * s, y - 40 * s, x + wx * s + 40 * s, y + 40 * s), fill=BK)
    text(d, (x, y - 50 * s), "EV", F(FA, int(50 * s)), fill=(60, 160, 90), stroke=0)
ST = street()
SCENES = [dict(k='intro', t=0.0, title='COMRADE HUFF'), dict(k='bench', t=T(1), title='THE END OF THE BENCH'), dict(k='new', t=T(4), title='A NEW MAN'),
 dict(k='class', t=T(6), title='THE RULING CLASS'), dict(k='union', t=T(8), title='THE UNION'), dict(k='demands', t=T(13), title='THE DEMANDS'),
 dict(k='garden', t=T(15), title='THE GARDEN'), dict(k='scoot', t=T(16), title='THE SCOOTER'), dict(k='pod', t=T(17), title='THE PODCAST'),
 dict(k='block', t=T(18), title='FOR THE PEOPLE'), dict(k='crazy', t=T(19), title='THEN...'), dict(k='five', t=T(21), title='FIVE BLOCKS'),
 dict(k='fans', t=T(22), title='INDIANAPOLIS'), dict(k='ext', t=T(24), title='THE EXTENSION'), dict(k='outro', t=T(25), title='YOU DECIDE')]
CT = court(PN, PG, name='INDIANA'); LR = lockerroom(PN)
BG = {s['k']: (ST if s['k'] in ('new', 'garden', 'scoot') else LR if s['k'] in ('union', 'demands', 'pod', 'ext', 'class') else CT) for s in SCENES}
def beanie(d, x, fb, sc, col=(200, 60, 50)):
    hx, hy, S = sp(x, fb, sc, 450, 170); d.chord((hx - 175 * S, hy - 120 * S, hx + 175 * S, hy + 110 * S), 180, 360, fill=col, outline=BK, width=4)
    d.rectangle((hx - 178 * S, hy - 10 * S, hx + 178 * S, hy + 25 * S), fill=(170, 45, 40), outline=BK, width=3); d.ellipse((hx - 25 * S, hy - 150 * S, hx + 25 * S, hy - 100 * S), fill=(240, 240, 240), outline=BK)
def JH(img, x, sc=0.62, fb=None, civ_=False, hat=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jhc' if civ_ else 'jh', x, sc, fb=fb, **kw)
    if hat and civ_: beanie(d, x, fb, sc)
    return d
def scooter(d, x, y, s=1.0):
    d.line((x - 120 * s, y, x + 120 * s, y), fill=(60, 60, 70), width=max(4, int(16 * s))); d.line((x + 110 * s, y, x + 90 * s, y - 260 * s), fill=(60, 60, 70), width=max(4, int(12 * s)))
    d.line((x + 50 * s, y - 260 * s, x + 130 * s, y - 260 * s), fill=BK, width=max(3, int(10 * s)))
    for wx in (-120, 120): d.ellipse((x + wx * s - 34 * s, y - 34 * s + 20 * s, x + wx * s + 34 * s, y + 34 * s + 20 * s), fill=BK)
def mic(d, x, y, s=1.0):
    d.line((x, y, x, y + 200 * s), fill=BK, width=max(3, int(10 * s))); d.rounded_rectangle((x - 40 * s, y - 110 * s, x + 40 * s, y + 10 * s), int(40 * s), fill=(80, 80, 90), outline=BK, width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JH(img, 420, 0.62, mouth='yell', arm_up=True); sign(d, 800, 1250, "BENCH\nPOWER", 0.9, (250, 240, 180)); label(d, "JAY HUFF: RADICALIZED", WHITE, 880, 80)
    elif k == 'bench':
        bench_y = 1720; d.rectangle((60, bench_y, 1020, bench_y + 60), fill=PG, outline=BK, width=6)
        d = JH(img, 760, 0.56, fb=1760, mouth='o' if t >= T(3) else 'flat'); d.rounded_rectangle((560, 1380, 700, 1520), 8, fill=(200, 40, 40), outline=BK, width=4); text(d, (630, 1450), "BOOK", F(FA, 32), fill=WHITE, stroke=0)
        label(d, "NUMBER 32 READS ABOUT WORKERS' RIGHTS" if t < T(3) else "FINISHED BY THE 4TH QUARTER", WHITE, 880, 58)
    elif k == 'new':
        x = 200 + ((t - T(4)) * 150) % 700
        if t < T(5): label(d, "A COMPLETELY DIFFERENT MAN", WHITE, 880, 74); d = JH(img, 540, 0.62, civ_=True, mouth='smile')
        else: bike(d, x, 1720, 1.0); d = JH(img, x, 0.5, fb=1760, civ_=True, mouth='smile'); tote(d, x + 160, 1500, 0.9); label(d, "BICYCLE. BEANIE. PAMPHLETS.", WHITE, 880, 74)
    elif k == 'class':
        if t < T(7): d = P(img, 'st1', 760, 0.58, mouth='o', eyes='wide'); d = JH(img, 300, 0.58, mouth='yell', arm_up=True); bubble(d, 300, 990, 440, 110, "THE RULING\nCLASS!", 52)
        else: d = JH(img, 540, 0.62, mouth='smile'); board(d, [("BENCH PLAYERS:", WHITE), ("THE BACKBONE", PG)], 900)
    elif k == 'union':
        n = sum(t >= T(i) for i in (10, 11, 12))
        if t < T(9): d = JH(img, 540, 0.62, mouth='smug'); label(d, "HE STARTS ORGANIZING", WHITE, 880, 84)
        else:
            for i in range(min(3, n)): P(img, 'b%d' % i, [180, 900, 360][i], 0.48, fb=1880, mouth='laugh', arm_up=True)
            d = JH(img, 600, 0.58, mouth='laugh', arm_up=True)
            lab = ["BENCH PLAYERS UNION", "THE ROOKIES JOIN", "TWO WAY CONTRACTS JOIN", "EVEN THE MASCOT"][n]; label(d, lab, WHITE, 880, 76)
            if n >= 3: d.ellipse((20, 1720, 200, 1900), fill=PG, outline=BK, width=6); d.ellipse((65, 1780, 95, 1810), fill=BK); d.ellipse((125, 1780, 155, 1810), fill=BK)
    elif k == 'demands':
        d = JH(img, 300, 0.56, mouth='yell', arm_up=True)
        d.rounded_rectangle((520, 1100, 1000, 1700), 16, fill=WHITE, outline=BK, width=8); text(d, (760, 1160), "DEMANDS", F(FA, 56), fill=PN, stroke=0)
        text(d, (760, 1280), "1. EQUAL MINUTES", F(FA, 40), fill=BK, stroke=0)
        if t >= T(14): text(d, (760, 1370), "2. OAT MILK", F(FA, 40), fill=BK, stroke=0)
    elif k == 'garden':
        for i in range(4): tomato(d, 600 + i * 120, 1720, 1.2)
        d = JH(img, 300, 0.56, civ_=True, mouth='laugh', arm_up=True); label(d, "FREE TOMATOES AFTER GAMES", WHITE, 880, 74)
    elif k == 'scoot':
        x = 200 + ((t - T(16)) * 200) % 700; scooter(d, x, 1760, 1.2); d = JH(img, x, 0.5, fb=1750, civ_=True, mouth='smile'); label(d, "CAR OUT. ELECTRIC SCOOTER IN.", WHITE, 880, 70)
    elif k == 'pod':
        mic(d, 740, 1250, 1.3); d = JH(img, 380, 0.6, civ_=True, mouth='yell'); label(d, "PODCAST: POWER TO THE BIG MEN", PG, 880, 66)
    elif k == 'block':
        d = P(img, 'st1', 800, 0.52, fb=1880, mouth='o', eyes='wide'); d = JH(img, 380, 0.6, mouth='yell', arm_up=True); burst(d, 620, 1120, 1.2, "BLOCKED")
        bubble(d, 380, 990, 480, 110, "THAT ONE WAS\nFOR THE PEOPLE!", 44) if t > T(18) + 1.6 else None
    elif k == 'crazy':
        d = JH(img, 540, 0.62, mouth='laugh', arm_up=t >= T(20)); label(d, "THEN SOMETHING CRAZY" if t < T(20) else "BEST BASKETBALL OF HIS LIFE", WHITE, 880, 74)
    elif k == 'five':
        d = JH(img, 400, 0.6, mouth='laugh', arm_up=True); counter(d, "BLOCKS: 5", PG, 900)
        if t > T(21) + 2.5: d.rounded_rectangle((720, 1600, 980, 1700), 30, fill=WHITE, outline=BK, width=6); label(d, "SHOES DONATED", WHITE, 1150, 60)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.42, fb=1900, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img)
        if t < T(23): label(d, "HUFF! HUFF! HUFF!", PG, 880, 90)
        else: d.rounded_rectangle((300, 1080, 780, 1260), 12, fill=(200, 40, 40), outline=BK, width=6); text(d, (540, 1170), "COMRADE HUFF", F(FA, 64), fill=WHITE, stroke=0)
    elif k == 'ext':
        d = P(img, 'fo', 300, 0.56, mouth='smile', arm_up=True); d = JH(img, 760, 0.6, mouth='flat'); d.rectangle((420, 1300, 540, 1460), fill=WHITE, outline=BK, width=4)
        bubble(d, 760, 990, 520, 110, "ONLY IF THE BALL\nBOYS GET A RAISE", 42) if t > T(24) + 2.2 else label(d, "A CONTRACT EXTENSION", WHITE, 880, 80)
    elif k == 'outro':
        d = JH(img, 540, 0.6, mouth='smug', arm_up=True); vote2(d, "SHOULD EVERY BENCH PLAYER UNIONIZE?", "YES", "NO")
