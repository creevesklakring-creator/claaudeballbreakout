T = lambda i: SENT[i][0]
JG = (18, 87, 64); BK = (20, 20, 20); GW = (98, 64, 45)
CHARS['gw'] = player('5', GW, JG, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='mustache', trim=WHITE)
CHARS['gs'] = player('7', (88, 58, 40), JG, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='full', trim=WHITE)
CHARS['ag'] = coach((80, 52, 36), JG, hair=(80, 52, 36), style='bald', beard='stubble', pants=(40, 40, 45))
CHARS['bh'] = player('20', (100, 66, 46), JG, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', trim=WHITE)
CHARS['dn'] = civ((235, 205, 185), hair=(150, 120, 80), style='balding', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='GOLDEN NIPPLES'), dict(k='lr', t=T(1), title='THE LOCKER ROOM'), dict(k='gs', t=T(6), title='GENO SMITH'),
 dict(k='bite', t=T(9), title='THE GOLD TEST'), dict(k='teeth', t=T(13), title='THE DAMAGE'), dict(k='ag', t=T(17), title='AARON GLENN'),
 dict(k='dent', t=T(19), title='THE DENTIST'), dict(k='guard', t=T(21), title='THE MOUTHGUARD'), dict(k='chest', t=T(22), title='CHEST CATCHES'),
 dict(k='bh', t=T(23), title='BREECE HALL'), dict(k='fans', t=T(24), title='THE FANS'), dict(k='ti', t=T(25), title='NEW TEETH'), dict(k='outro', t=T(26), title='YOU DECIDE')]
FLD = stadium(JG, WHITE); LR = lockerroom(JG)
BG = {s['k']: (FLD if s['k'] in ('intro', 'chest', 'fans', 'outro') else LR) for s in SCENES}
def GWD(img, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'gw', x, sc, fb=fb, **kw); twists_top(d, x, fb, sc); S = sc * 1.25
    for sx in (-1, 1):
        nx, ny, _ = sp(x, fb, sc, 450 + sx * 75, 710); r = 32 * S * (1 + 0.15 * math.sin(t * 6))
        d.ellipse((nx - r * 1.8, ny - r * 1.8, nx + r * 1.8, ny + r * 1.8), outline=(255, 230, 120), width=max(2, int(4 * S))); d.ellipse((nx - r, ny - r, nx + r, ny + r), fill=(250, 200, 40), outline=BK, width=2)
    return d
def GS(img, x, sc=0.6, gap=False, guard=False, ti=False, **kw):
    d = P(img, 'gs', x, sc, **kw); mx, my, S = sp(x, FB, sc, 450, 470)
    if gap: d.rounded_rectangle((mx - 60 * S, my - 14 * S, mx + 60 * S, my + 20 * S), int(8 * S), fill=WHITE, outline=BK, width=3); d.rectangle((mx - 26 * S, my - 14 * S, mx + 26 * S, my + 20 * S), fill=BK)
    if guard: d.rounded_rectangle((mx - 60 * S, my - 18 * S, mx + 60 * S, my + 22 * S), int(12 * S), fill=(60, 160, 240), outline=BK, width=3)
    if ti: d.rectangle((mx - 40 * S, my - 12 * S, mx + 40 * S, my + 10 * S), fill=(200, 205, 215), outline=BK, width=2)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = GWD(img, 330, 0.6, t=t, mouth='smug'); GS(img, 770, 0.58, gap=True, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); label(d, "GARRETT WILSON. GENO SMITH.", WHITE, 880, 70)
    elif k == 'lr':
        d = GWD(img, 540, 0.68 if t >= T(3) else 0.62, fb=FB + (120 if t >= T(3) else 0), t=t, mouth='smile')
        label(d, "NUMBER 5, AFTER PRACTICE" if t < T(3) else ("GOLD." if t < T(5) else "GLOWING."), (255, 210, 60) if t >= T(4) else WHITE, 880, 90)
    elif k == 'gs':
        d = GWD(img, 330, 0.6, t=t, mouth='flat'); GS(img, 770, 0.6, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        if t < T(7): label(d, "GENO STARES", WHITE, 880, 100)
        elif t < T(8): bubble(d, 770, 990, 440, 120, "THOSE LOOK LIKE\nSOLID GOLD", 44)
        else: bubble(d, 330, 990, 400, 110, "I DON'T KNOW, MAN", 42)
    elif k == 'bite':
        if t < T(10):
            d.rectangle((380, 1500, 700, 1880), fill=(200, 200, 210), outline=BK, width=6); d = P(img, 'f0', 540, 0.52, fb=1500, mouth='smile', arm_up=True)
            cx, cy, S = sp(540, 1500, 0.52, 450, 470); d.ellipse((cx + 40, cy - 20, cx + 110, cy + 50), fill=(250, 200, 40), outline=BK, width=4); label(d, "WHAT EVERY ATHLETE DOES", WHITE, 880, 74)
        else:
            d = GWD(img, 620, 0.6, t=t, mouth='flat'); GS(img, 400, 0.6, fb=FB + 60, mouth='o'); d = ImageDraw.Draw(img)
            if t >= T(11): burst(d, 520, 1380, 1.0, "CRACK!", (255, 230, 120))
            label(d, "THE GOLD MEDAL TEST" if t < T(11) else "CRACK.", WHITE, 880, 90)
    elif k == 'teeth':
        d = GS(img, 540, 0.66, fb=FB + 80, gap=True, mouth='smile')
        if t >= T(15):
            for i in range(2): d.rounded_rectangle((420 + i * 120, 1800, 460 + i * 120, 1850), 6, fill=WHITE, outline=BK, width=3)
        lab = "HE SMILES" if t < T(14) else ("TWO FRONT TEETH: GONE" if t < T(15) else ("ON THE FLOOR" if t < T(16) else "GARRETT FELT NOTHING"))
        label(d, lab, WHITE, 880, 84)
    elif k == 'ag':
        d = P(img, 'ag', 300, 0.6, mouth='yell', arm_up=True); GS(img, 760, 0.6, gap=True, mouth='smile'); d = ImageDraw.Draw(img)
        if t < T(18): bubble(d, 300, 990, 460, 110, "WHAT HAPPENED?", 46)
        else: bubble(d, 760, 990, 400, 110, "THEY'RE REAL.", 50)
    elif k == 'dent':
        d = P(img, 'dn', 320, 0.58, mouth='o', eyes='wide'); GS(img, 760, 0.58, gap=True, mouth='o'); d = ImageDraw.Draw(img)
        if t >= T(20): d.ellipse((140, 1620, 260, 1740), fill=(30, 30, 35), outline=BK, width=4); label(d, "HARDER THAN A BOWLING BALL", WHITE, 880, 72)
        else: label(d, "THE DENTIST, ON A SUNDAY", WHITE, 880, 78)
    elif k == 'guard':
        d = GS(img, 540, 0.62, guard=True, mouth='smile'); d.rounded_rectangle((300, 1650, 780, 1700), 10, fill=(140, 90, 50)); d.ellipse((620, 1610, 720, 1660), fill=WHITE, outline=BK, width=3)
        label(d, "MOUTHGUARD. EVEN AT DINNER.", WHITE, 880, 74)
    elif k == 'chest':
        d = GWD(img, 540, 0.6, t=t, mouth='laugh'); p = ((t - T(22)) % 1.4) / 1.4; bx = 540 + (p - 0.5) * 300; by = 1520 - math.sin(p * 3.14) * 120
        ball(img, bx, by, 0.9, p * 300); d = ImageDraw.Draw(img); label(d, "CATCHING WITH HIS CHEST", WHITE, 880, 80)
    elif k == 'bh':
        d = GWD(img, 700, 0.6, t=t, mouth='smug'); P(img, 'bh', 300, 0.58, mouth='yell', eyes='wide', arm_up=True); d = ImageDraw.Draw(img); dread_hair(d, 300, FB, 0.58, t, length=120, n=11)
        label(d, "SPRAINED FINGER", WHITE, 880, 96)
    elif k == 'fans':
        for i, x in enumerate((160, 420, 680, 930)):
            P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img); d.ellipse((x + 30, 1300, x + 100, 1370), fill=(250, 200, 40), outline=BK, width=4)
        label(d, "BITING FAKE GOLD MEDALS", WHITE, 880, 80)
    elif k == 'ti':
        d = GS(img, 540, 0.66, fb=FB + 80, ti=True, mouth='smile'); label(d, "TITANIUM TEETH", (200, 205, 215), 880, 96)
    elif k == 'outro':
        d = GWD(img, 330, 0.58, t=t, mouth='smug'); GS(img, 770, 0.58, ti=True, mouth='smile'); d = ImageDraw.Draw(img); vote2(d, "WHAT DO THE JETS DO IN THE PLAYOFFS?", "BITE HARDER", "BRING HELMETS")
