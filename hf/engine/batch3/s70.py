T = lambda i: SENT[i][0]
RP = (36, 23, 115); RG = (158, 124, 12); LSK = (110, 70, 48)
CHARS['lj'] = player('8', LSK, RP, numcol=WHITE, stroke=RG, pants=WHITE, hair=(20, 15, 10), beard='mustache', trim=RG)
CHARS['lt'] = player('70', (95, 62, 44), RP, numcol=WHITE, stroke=RG, pants=WHITE, big=True, beard='full', trim=RG)
CHARS['ol'] = player('64', (215, 175, 145), RP, numcol=WHITE, stroke=RG, pants=WHITE, big=True, beard='full', hair=(90, 60, 35), trim=RG)
CHARS['jm'] = coach((232, 196, 170), RP, hair=(110, 75, 45), style='swoop')
CHARS['fan'] = civ((235, 200, 175), hair=(170, 120, 60), beard='full')
SCENES = [dict(k='intro', t=0.0, title='BRAIN ROT'), dict(k='bio', t=T(1), title='THE MVP'), dict(k='power', t=T(6), title='THIS SEASON'),
 dict(k='shark', t=T(7), title='THE GATEWAY'), dict(k='binge', t=T(9), title='THE BINGE'), dict(k='scroll', t=T(13), title='SCROLLING'),
 dict(k='thumb', t=T(16), title='THE INJURY'), dict(k='ital', t=T(19), title='THE LANGUAGE'), dict(k='tung', t=T(22), title='THE O-LINE'),
 dict(k='pass', t=T(25), title='THE THROW'), dict(k='phone', t=T(26), title='THE COACH'), dict(k='brain', t=T(28), title='BRAIN SCAN'), dict(k='outro', t=T(29), title='YOU DECIDE')]
FIELD = stadium(RP, (20, 20, 20))
BG = {k: FIELD for k in ['intro', 'bio', 'power', 'shark', 'binge', 'scroll', 'thumb', 'ital', 'tung', 'pass', 'phone', 'brain', 'outro']}
BG['power'] = night_bg(); BG['binge'] = night_bg(); BG['brain'] = grad((30, 30, 50), (10, 10, 20))
def phone(d, x, y, s=1.0, glow=True):
    if glow:
        for r in (110, 90): d.ellipse((x - r * s, y - (r + 30) * s, x + r * s, y + (r + 30) * s), outline=(150, 210, 255), width=max(2, int(5 * s)))
    d.rounded_rectangle((x - 45 * s, y - 80 * s, x + 45 * s, y + 80 * s), int(12 * s), fill=(20, 20, 25), outline=(150, 150, 160), width=max(2, int(4 * s)))
    d.rectangle((x - 38 * s, y - 70 * s, x + 38 * s, y + 70 * s), fill=(120, 200, 255))
def sneakers(d, x, y, s):
    for k in (-1, 1): d.rounded_rectangle((x + k * 40 * s - 35 * s, y, x + k * 40 * s + 35 * s, y + 30 * s), int(10 * s), fill=WHITE, outline=(20, 20, 20), width=3); d.line((x + k * 40 * s - 20 * s, y + 15 * s, x + k * 40 * s + 20 * s, y + 8 * s), fill=(20, 20, 20), width=4)
def shark(d, x, y, s=1.0, t=0):
    y += math.sin(t * 3) * 10 * s
    d.ellipse((x - 150 * s, y - 60 * s, x + 150 * s, y + 60 * s), fill=(110, 150, 190), outline=(20, 20, 20), width=5)
    d.polygon([(x - 20 * s, y - 50 * s), (x + 30 * s, y - 130 * s), (x + 50 * s, y - 50 * s)], fill=(110, 150, 190), outline=(20, 20, 20))
    d.polygon([(x - 150 * s, y), (x - 220 * s, y - 60 * s), (x - 220 * s, y + 60 * s)], fill=(110, 150, 190), outline=(20, 20, 20))
    d.ellipse((x + 80 * s, y - 25 * s, x + 100 * s, y - 5 * s), fill=(20, 20, 20)); d.line((x + 60 * s, y + 25 * s, x + 140 * s, y + 20 * s), fill=(20, 20, 20), width=4)
    for i in range(5): d.polygon([(x + 70 * s + i * 14 * s, y + 22 * s), (x + 77 * s + i * 14 * s, y + 36 * s), (x + 84 * s + i * 14 * s, y + 22 * s)], fill=WHITE)
    for k in (-1, 1): d.line((x + k * 50 * s, y + 50 * s, x + k * 50 * s, y + 110 * s), fill=(110, 150, 190), width=int(22 * s))
    sneakers(d, x, y + 105 * s, s * 0.8)
def croc(d, x, y, s=1.0, t=0):
    x += math.sin(t * 2) * 40 * s
    d.ellipse((x - 140 * s, y - 40 * s, x + 140 * s, y + 40 * s), fill=(110, 150, 70), outline=(20, 20, 20), width=5)
    d.polygon([(x - 60 * s, y), (x + 40 * s, y), (x - 10 * s, y - 120 * s)], fill=(150, 150, 160), outline=(20, 20, 20)); d.polygon([(x - 60 * s, y), (x + 40 * s, y), (x - 10 * s, y + 120 * s)], fill=(150, 150, 160), outline=(20, 20, 20))
    d.ellipse((x + 90 * s, y - 30 * s, x + 110 * s, y - 10 * s), fill=(20, 20, 20))
def tung(d, x, y, s=1.0, t=0):
    d.rounded_rectangle((x - 50 * s, y - 140 * s, x + 50 * s, y + 140 * s), int(40 * s), fill=(170, 120, 70), outline=(20, 20, 20), width=5)
    for k in (-1, 1): d.ellipse((x + k * 20 * s - 12 * s, y - 80 * s, x + k * 20 * s + 12 * s, y - 56 * s), fill=WHITE); d.ellipse((x + k * 20 * s - 5 * s, y - 73 * s, x + k * 20 * s + 5 * s, y - 63 * s), fill=(20, 20, 20))
    a = math.sin(t * 8) * 0.5; d.line((x + 50 * s, y, x + 50 * s + math.cos(a - 1) * 150 * s, y + math.sin(a - 1) * 150 * s), fill=(120, 80, 40), width=int(24 * s))
def ballerina(d, x, y, s=1.0, t=0):
    d.polygon([(x - 90 * s, y + 60 * s), (x + 90 * s, y + 60 * s), (x, y - 10 * s)], fill=(250, 170, 200), outline=(20, 20, 20))
    d.rounded_rectangle((x - 60 * s, y - 140 * s, x + 60 * s, y - 10 * s), int(14 * s), fill=WHITE, outline=(20, 20, 20), width=5); d.ellipse((x - 60 * s, y - 160 * s, x + 60 * s, y - 120 * s), fill=(150, 100, 60), outline=(20, 20, 20), width=4)
    for k in (-1, 1): d.line((x + k * 20 * s, y + 50 * s, x + k * 20 * s + k * math.sin(t * 6) * 40 * s, y + 160 * s), fill=(235, 200, 175), width=int(14 * s))
def LJ(img, x, sc=0.62, fb=None, ph=True, glow=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'lj', x, sc, fb=fb, arm_up=ph, **kw)
    if ph: px, py, S = sp(x, fb, sc, 680, 330); phone(d, px, py, S * 1.3, glow)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        shark(d, 800, 1250, 0.8, t); d = LJ(img, 380, 0.68, mouth='o', eyes='side_r'); label(d, "LAMAR: BRAIN ROTTED", (120, 200, 255), 880, 84)
    elif k == 'bio':
        d = LJ(img, 770, ph=False, mouth='smug'); card(d, t, [(T(1), "LAMAR JACKSON"), (T(2), "RAVENS QB"), (T(3), "#8"), (T(4), "2X MVP"), (T(5), "NOT BAD FOR AN RB")], hl=RG, size=44, gap=72)
    elif k == 'power':
        d = LJ(img, 540, 0.7, mouth='o', eyes='wide'); label(d, "MORE POWERFUL THAN FOOTBALL", (120, 200, 255), 880, 70)
    elif k == 'shark':
        shark(d, 540, 1400, 1.4, t); label(d, "TRALALERO TRALALA" if t < T(8) else "A SHARK IN NIKES", (120, 200, 255), 880, 84)
    elif k == 'binge':
        if t < T(10): d = LJ(img, 540, 0.7, mouth='o', eyes='wide'); label(d, "CAN'T STOP WATCHING", WHITE, 880, 84)
        else:
            i = step(t, [(T(10), 0), (T(11), 1), (T(12), 2)])
            [croc, tung, ballerina][i](d, 540, 1500, 2.4, t)
            label(d, ["BOMBARDIRO CROCODILO", "TUNG TUNG TUNG SAHUR", "BALLERINA CAPPUCCINA"][i], (120, 200, 255), 880, 72)
    elif k == 'scroll':
        i = step(t, [(T(13), 0), (T(14), 1), (T(15), 2)])
        if i == 0:
            for x in (180, 900): d = P(img, 'ol', x, 0.5, mouth='flat', eyes='side_l' if x > 500 else 'side_r')
        elif i == 1: bench(d, 1700)
        else: d = P(img, 'lt', 820, 0.55, angle=-15, mouth='o', eyes='side_l')
        d = LJ(img, 540 if i != 2 else 380, 0.62, mouth='o', eyes='wide')
        label(d, ["IN THE HUDDLE", "ON THE SIDELINE", "UNDER CENTER"][i], WHITE, 880, 90)
    elif k == 'thumb':
        d = LJ(img, 540, 0.68, mouth='flat', eyes='side_r'); x, y, S = sp(540, FB, 0.68, 590, 330)
        d.rounded_rectangle((x - 30, y - 70, x + 30, y + 10), 14, fill=WHITE, outline=(20, 20, 20), width=5)
        label(d, step(t, [(T(16), "THUMB: HURT"), (T(17), "THEY WON'T SAY HOW"), (T(18), "IT WAS THE SCROLLING")]), (255, 220, 80) if t >= T(18) else WHITE, 880, 84)
    elif k == 'ital':
        d = P(img, 'lj', 380, 0.62, mouth='yell', arm_up=True)
        bubble(d, 700, 960, 560, 140, step(t, [(T(19), "MAMMA MIA!"), (T(20), "BOMBARDIRO!"), (T(21), "BOMBARDIRO??")]), 64)
        if t >= T(21) - 1.2:
            for x in (850,): d = P(img, 'ol', x, 0.5, mouth='o', eyes='wide'); text(d, (x, 1300), "?", F(FL, 100), fill=WHITE, stroke=8)
    elif k == 'tung':
        d = P(img, 'lt', 540, 0.68, mouth='smile'); tung(d, 880, 1500, 0.8, t)
        board(d, [("LEFT TACKLE:", WHITE), ("TUNG TUNG TUNG", (255, 220, 80))] + ([("HE ANSWERS TO IT", WHITE)] if t >= T(24) else []), y0=860, w=620)
    elif k == 'pass':
        d.rectangle((640, 1000, W, 1600), fill=(60, 60, 80))
        for i in range(3):
            for j in range(3): d = P(img, 'fan', 700 + i * 150, 0.28, fb=1200 + j * 180, mouth='o')
        f = min(1, (t - T(25)) / 2); bx, by = 300 + f * 520, 1500 - math.sin(f * 3.14) * 500 - f * 200; ball(img, bx, by, 0.8, int(f * 360)); d = ImageDraw.Draw(img)
        d = P(img, 'lj', 260, 0.55, mouth='laugh', arm_up=True); label(d, "PASS TO A FAN. (SHARK?)", WHITE, 880, 76)
    elif k == 'phone':
        if t < T(27): d = P(img, 'jm', 800, 0.62, mouth='yell', eyes='angry', arm_up=True); d = LJ(img, 360, 0.62, mouth='o', eyes='wide'); label(d, "JESSE MINTER: GIVE IT", WHITE, 880, 80)
        else:
            d = P(img, 'jm', 800, 0.62, mouth='o', eyes='side_l'); d = P(img, 'lj', 360, 0.62, mouth='smug', eyes='side_r')
            x, y, S = sp(360, FB, 0.62, 450, 300); d.chord((x - 260 * S, y - 260 * S, x + 260 * S, y + 200 * S), 180, 360, fill=RP, outline=(20, 20, 20), width=6); phone(d, x, y - 110 * S, S * 0.6, True)
            label(d, "HIDDEN IN HIS HELMET", WHITE, 880, 84)
    elif k == 'brain':
        cx, cy, r = 540, 1480, 290
        d.pieslice((cx - r, cy - r, cx + r, cy + r), -90, -90 + 324, fill=(250, 170, 200), outline=(20, 20, 20), width=6); d.pieslice((cx - r, cy - r, cx + r, cy + r), -90 + 324, 270, fill=(150, 100, 60), outline=(20, 20, 20), width=6)
        text(d, (cx - 40, cy + 40), "90%", F(FL, 120), fill=WHITE, stroke=10); text(d, (cx + 150, cy - 230), "10%", F(FL, 50), fill=WHITE, stroke=6)
        board(d, [("CAPPUCCINO BALLERINA: 90%", (250, 170, 200)), ("FOOTBALL: 10%", WHITE)], y0=860, w=820)
    elif k == 'outro':
        shark(d, 820, 1500, 0.6, t); d = LJ(img, 360, 0.55, mouth='o', eyes='wide')
        vote2(d, "WOULD YOU RATHER...", "LOSE TO LAMAR", "LOSE YOUR BRAIN")
