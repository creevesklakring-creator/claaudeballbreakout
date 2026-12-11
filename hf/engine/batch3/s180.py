T = lambda i: SENT[i][0]
NR = (180, 20, 30); NG = (185, 151, 91); BK = (20, 20, 20); GKS = (240, 205, 180); GKH = (215, 140, 80)
CHARS['gk'] = player('85', GKS, NR, numcol=WHITE, stroke=NG, pants=NG, hair=GKH, style='swoop', beard='full', big=True)
CHARS['tm'] = player('', (120, 80, 56), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(20, 15, 10), style='short', big=True)
CHARS['eq'] = civ((200, 150, 115), hair=(40, 30, 20), style='short', outfit='polo')
CHARS['tr'] = civ((150, 100, 70), hair=(25, 18, 12), style='short', outfit='polo')
CHARS['ref'] = civ((225, 190, 160), hair=(100, 70, 45), style='short', outfit='ref')
CHARS['co'] = coach((230, 195, 170), NR, hair=(150, 150, 150), style='short', pants=(60, 60, 70))
CHARS['df'] = player('', (110, 72, 50), (20, 60, 140), numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', big=True)
SCENES = [dict(k='intro', t=0.0, title='SHARP NIPPLES'), dict(k='prac', t=T(1), title='NINERS PRACTICE'), dict(k='pop1', t=T(3), title='POP'),
 dict(k='again', t=T(7), title='AGAIN'), dict(k='eq', t=T(11), title='EQUIPMENT ROOM'), dict(k='tr', t=T(12), title='THE TRAINERS'),
 dict(k='tried', t=T(16), title='THEY TRIED EVERYTHING'), dict(k='game', t=T(23), title='GAME DAY'), dict(k='ref', t=T(26), title='THE RULEBOOK'),
 dict(k='coach', t=T(28), title='NEW PLAN'), dict(k='def', t=T(30), title='UNTOUCHABLE'), dict(k='td', t=T(34), title='BY DECEMBER'),
 dict(k='outro', t=T(35), title='YOU DECIDE')]
ST = stadium(NR, NG); LR = lockerroom(NR)
BG = {s['k']: (LR if s['k'] in ('tr', 'eq', 'tried') else ST) for s in SCENES}
def GK(img, x, sc=0.62, fb=None, bare=False, t=0, **kw):
    fb = FB if fb is None else fb; d0 = ImageDraw.Draw(img); hx, hy, S = sp(x, fb, sc, 450, 330)
    d0.ellipse((hx - 240 * S, hy - 230 * S, hx + 240 * S, hy + 230 * S), fill=GKH); d0.rounded_rectangle((hx - 240 * S, hy, hx + 240 * S, hy + 420 * S), int(90 * S), fill=GKH)
    d = P(img, 'gk', x, sc, fb=fb, **kw); pts = None
    if bare:
        pts = chest_skin(d, x, fb, sc, GKS, nips=False)
        for (nx, ny) in pts:
            S2 = sc * 1.25; d.polygon([(nx - 16 * S2, ny + 10 * S2), (nx + 16 * S2, ny + 10 * S2), (nx, ny - 34 * S2)], fill=(170, 100, 90), outline=BK)
            if int(t * 4) % 2: d.line((nx + 6 * S2, ny - 40 * S2, nx + 20 * S2, ny - 54 * S2), fill=WHITE, width=4)
    return d, pts
def flat(d, x, y, s=1.0):
    d.ellipse((x - 90 * s, y - 25 * s, x + 90 * s, y + 25 * s), fill=(140, 80, 40), outline=BK, width=4); d.line((x - 30 * s, y, x + 30 * s, y), fill=WHITE, width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, pts = GK(img, 540, 0.64, bare=True, t=t, mouth='o', eyes='wide'); flat(d, 760, 1450); burst(d, 250, 1500, 1.0, "POP")
        label(d, "GEORGE KITTLE'S POINTY PROBLEM", WHITE, 880, 68)
    elif k == 'prac':
        d, _ = GK(img, 540, 0.62, mouth='smile'); speedlines(d, 540, 1400, t) if t >= T(2) else None
        label(d, "A NINERS PRACTICE" if t < T(2) else "NUMBER 85 RUNS OVER THE MIDDLE", WHITE, 880, 70)
    elif k == 'pop1':
        n = sum(t >= T(i) for i in (4, 5, 6)); d, _ = GK(img, 540, 0.62, mouth='o' if n else 'smile', eyes='wide' if n else None)
        if n == 0: ball(img, 860, 1250, 1.0); d = ImageDraw.Draw(img); label(d, "RIGHT IN THE CHEST", WHITE, 880, 80)
        elif n == 1: burst(d, 540, 1520, 1.1, "POP"); label(d, "POP", WHITE, 880, 90)
        elif n == 2: flat(d, 540, 1700, 1.2); label(d, "FLAT LIKE A PARTY BALLOON", WHITE, 880, 76)
        else: d = P(img, 'tm', 860, 0.5, fb=1880, mouth='laugh'); flat(d, 400, 1760); label(d, "EVERYBODY LAUGHED", WHITE, 880, 80)
    elif k == 'again':
        n = sum(t >= T(i) for i in (8, 9, 10)); d, _ = GK(img, 540, 0.62, mouth='o', eyes='wide')
        for i in range(min(n, 2) if n < 3 else 2): flat(d, 300 + i * 480, 1780)
        if n in (1, 3): burst(d, 540, 1520, 1.1, "POP")
        label(d, ["IT HAPPENED AGAIN", "POP", "AND AGAIN", "POP"][n], WHITE, 880, 84)
    elif k == 'eq':
        d = P(img, 'eq', 540, 0.6, mouth='o', eyes='wide'); d.rectangle((700, 1580, 1000, 1800), fill=(90, 90, 100), outline=BK, width=6)
        for i in range(4): flat(d, 760 + i * 60, 1610 - i * 10, 0.5)
        label(d, "OUT OF FOOTBALLS BY LUNCH", WHITE, 880, 76)
    elif k == 'tr':
        n = sum(t >= T(i) for i in (13, 14, 15)); d, pts = GK(img, 330, 0.62, bare=True, t=t, mouth='flat')
        d = P(img, 'tr', 820 + int(min(60, (t - T(12)) * 25)), 0.56, mouth='o', eyes='wide')
        label(d, ["THE TRAINERS BACK AWAY", "HIS NIPPLES GOT SHARP", "THUMBTACK SHARP", "CHIP-BAG-OPENING SHARP"][n], WHITE, 880, 74)
    elif k == 'tried':
        n = sum(t >= T(i) for i in (17, 18, 19, 20)); d, pts = GK(img, 540, 0.62, bare=n == 0 or n >= 4, t=t, mouth='o' if n >= 4 else 'flat')
        hx, hy, S = sp(540, FB, 0.62, 450, 700)
        if n == 1: d.rounded_rectangle((hx - 190 * S, hy - 140 * S, hx + 190 * S, hy + 120 * S), int(30 * S), fill=(210, 235, 250), outline=BK, width=4); [d.ellipse((hx - 160 * S + j % 5 * 75 * S, hy - 110 * S + j // 5 * 75 * S, hx - 110 * S + j % 5 * 75 * S, hy - 60 * S + j // 5 * 75 * S), outline=(160, 190, 210), width=3) for j in range(15)]
        if n == 2: [d.rounded_rectangle((hx + sx * 90 * S - 70 * S, hy - 120 * S, hx + sx * 90 * S + 70 * S, hy + 60 * S), int(30 * S), fill=(240, 120, 40), outline=BK, width=4) for sx in (-1, 1)]
        if n == 3: d.rounded_rectangle((hx - 210 * S, hy - 150 * S, hx + 210 * S, hy + 130 * S), int(60 * S), fill=WHITE, outline=BK, width=5)
        if n >= 4: burst(d, 220 + (int(t * 3) % 2) * 640, 1450, 0.9, "POP")
        label(d, ["THEY TRIED EVERYTHING", "BUBBLE WRAP", "OVEN MITTS", "A PILLOW TAPED ON", "POP. POP. POP."][n], WHITE, 880, 80)
    elif k == 'game':
        n = sum(t >= T(i) for i in (24, 25)); d, _ = GK(img, 540, 0.62, mouth='o' if n == 2 else 'smile', arm_up=n == 1)
        if n == 2: burst(d, 540, 1520, 1.1, "POP")
        elif n == 1: ball(img, 700, 1120, 0.9); d = ImageDraw.Draw(img)
        label(d, ["GAME DAY", "A PASS OVER THE MIDDLE", "POP. INCOMPLETE."][n], WHITE, 880, 80)
    elif k == 'ref':
        d = P(img, 'ref', 540, 0.62, mouth='o', eyes='wide'); d.rectangle((640, 1400, 820, 1560), fill=(200, 30, 40), outline=BK, width=5); text(d, (730, 1480), "RULES", F(FA, 40), fill=WHITE, stroke=0)
        if t < T(27): label(d, "THE REF HAS NEVER SEEN THIS", WHITE, 880, 74)
        else: bubble(d, 540, 990, 520, 100, "NOTHING ABOUT NIPPLES.", 44)
    elif k == 'coach':
        d = P(img, 'co', 330, 0.6, mouth='yell', arm_up=True); d, _ = GK(img, 790, 0.58, mouth='smile')
        if t < T(29): label(d, "THE NINERS GET CREATIVE", WHITE, 880, 78)
        else: bubble(d, 330, 990, 400, 100, "HANDS ONLY!", 54)
    elif k == 'def':
        n = sum(t >= T(i) for i in (31, 32, 33))
        if n < 3:
            d, _ = GK(img, 380, 0.62, mouth='smug'); d = P(img, 'df', 800 + (40 if n >= 1 else 0), 0.58, mouth='o', eyes='wide', angle=15 if n >= 1 else 0)
            label(d, ["THEN SOMETHING BETTER", "DEFENDERS BOUNCE OFF", "NOBODY WANTS TO HIT HIM"][n], WHITE, 880, 76)
        else: d, _ = GK(img, 540, 0.62, mouth='laugh', angle=-8); speedlines(d, 540, 1400, t); label(d, "RUNNING THROUGH WHOLE DEFENSES", WHITE, 880, 70)
    elif k == 'td':
        if t < T(34) + 2.5: d, _ = GK(img, 540, 0.64, mouth='laugh', arm_up=True); counter(d, "KITTLE: 12 TOUCHDOWNS", NG, 900)
        else: d = P(img, 'eq', 330, 0.56, mouth='o'); [ball(img, 640 + (i % 3) * 120, 1500 + (i // 3) * 110, 0.8) for i in range(9)]; d = ImageDraw.Draw(img); label(d, "FOOTBALLS ORDERED IN BULK", WHITE, 880, 78)
    elif k == 'outro':
        d, _ = GK(img, 330, 0.6, bare=True, t=t, mouth='smug'); flat(d, 800, 1700); vote2(d, "SHOULD THEY EVEN BE LEGAL?", "YES", "NO")
