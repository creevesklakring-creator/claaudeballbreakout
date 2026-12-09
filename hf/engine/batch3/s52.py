T = lambda i: SENT[i][0]
CN = (11, 22, 42); CO = (200, 56, 3)
CHARS['km'] = player('25', (90, 58, 40), CN, numcol=WHITE, stroke=CO, beard='stubble', trim=CO)
CHARS['kmpj'] = player('25', (90, 58, 40), CN, numcol=CO, stroke=WHITE, pants=CN, beard='stubble', trim=CO)
CHARS['cw'] = player('18', (125, 85, 60), CN, numcol=WHITE, stroke=CO, beard='stubble', trim=CO)
CHARS['ds'] = player('4', (100, 65, 45), CN, numcol=WHITE, stroke=CO, beard='stubble', trim=CO)
CHARS['bj'] = coach((232, 196, 170), CN, hair=(110, 80, 50), beard='stubble')
CHARS['cb'] = player('21', (200, 160, 125), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130))
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
SCENES = [dict(k='intro', t=0.0, title='THE HUNTER'), dict(k='km', t=T(1), title='THE RB'), dict(k='caf', t=T(7), title='THE CAFETERIA'),
 dict(k='hunt', t=T(9), title='THE HUNT'), dict(k='prey', t=T(14), title='THE MENU'), dict(k='raw', t=T(19), title='DINNER'),
 dict(k='lot', t=T(23), title='THE PARKING LOT'), dict(k='game', t=T(25), title='GAME DAY'), dict(k='bite', t=T(29), title='THE BITE'),
 dict(k='half', t=T(32), title='HALFTIME'), dict(k='coach', t=T(33), title='THE REVIEWS'), dict(k='outro', t=T(35), title='YOU DECIDE')]
FIELD = stadium(CN, CO)
def bushes():
    im = night_bg((30, 60, 30)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1100, 500, 1500), fill=(120, 110, 100), outline=(70, 60, 50), width=8); text(d, (250, 1180), "HALAS HALL", F(FL, 44), fill=WHITE, stroke=6)
    for i in range(7): d.ellipse((i * 170 - 40, 1420, i * 170 + 150, 1620), fill=(30, 90, 40))
    return im
def parking():
    im = night_bg((60, 60, 65)); d = ImageDraw.Draw(im)
    for i in range(6): d.line((i * 200, 1550, i * 200 + 40, 1900), fill=(220, 220, 60), width=6)
    return im
BG = dict(intro=bushes(), km=FIELD, caf=grad((200, 200, 190), (160, 160, 150)), hunt=bushes(), prey=bushes(), raw=bushes(), lot=parking(), game=FIELD, bite=FIELD, half=FIELD, coach=FIELD, outro=FIELD)
def crawl(img, x, sc=0.55, t=0, y=1780, **kw):
    bob = abs(math.sin(t * 8)) * 10; return P(img, 'km', x, sc, fb=y - bob, angle=-75, **kw)
def squirrel(d, x, y, s=1.0):
    d.ellipse((x - 40 * s, y - 30 * s, x + 40 * s, y + 30 * s), fill=(140, 100, 70), outline=(60, 40, 20), width=3); d.ellipse((x + 25 * s, y - 50 * s, x + 65 * s, y - 10 * s), fill=(140, 100, 70), outline=(60, 40, 20), width=3)
    d.ellipse((x - 100 * s, y - 90 * s, x - 30 * s, y + 10 * s), fill=(160, 120, 85), outline=(60, 40, 20), width=3); d.ellipse((x + 45 * s, y - 38 * s, x + 53 * s, y - 30 * s), fill=(20, 20, 20))
def pigeon(d, x, y, s=1.0):
    d.ellipse((x - 50 * s, y - 30 * s, x + 50 * s, y + 30 * s), fill=(140, 150, 165), outline=(60, 60, 70), width=3); d.ellipse((x + 30 * s, y - 60 * s, x + 70 * s, y - 20 * s), fill=(120, 130, 145), outline=(60, 60, 70), width=3)
    d.polygon([(x + 68 * s, y - 42 * s), (x + 90 * s, y - 38 * s), (x + 68 * s, y - 34 * s)], fill=(240, 160, 60)); d.ellipse((x + 50 * s, y - 48 * s, x + 58 * s, y - 40 * s), fill=(230, 90, 30))
def raccoon(d, x, y, s=1.0):
    d.ellipse((x - 70 * s, y - 40 * s, x + 70 * s, y + 50 * s), fill=(120, 120, 125), outline=(50, 50, 55), width=3); d.ellipse((x + 40 * s, y - 70 * s, x + 110 * s, y), fill=(130, 130, 135), outline=(50, 50, 55), width=3)
    d.rounded_rectangle((x + 45 * s, y - 50 * s, x + 105 * s, y - 25 * s), int(10 * s), fill=(30, 30, 35))
def goose(d, x, y, s=1.0, t=0):
    d.ellipse((x - 70 * s, y - 40 * s, x + 70 * s, y + 40 * s), fill=(240, 240, 235), outline=(90, 90, 90), width=3); d.line((x + 50 * s, y - 20 * s, x + 80 * s, y - 120 * s), fill=(30, 30, 30), width=int(22 * s))
    d.ellipse((x + 60 * s, y - 150 * s, x + 110 * s, y - 100 * s), fill=(30, 30, 30)); d.polygon([(x + 105 * s, y - 130 * s), (x + 140 * s, y - 120 * s + math.sin(t * 10) * 8), (x + 105 * s, y - 115 * s)], fill=(250, 160, 40))
def feathers(d, t, n=10):
    for i in range(n):
        ph = (t * 0.6 + i / n) % 1; x = 150 + (i * 97) % 800; y = 900 + ph * 900
        d.ellipse((x - 25, y - 8, x + 25, y + 8), fill=(235, 235, 240), outline=(150, 150, 160))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'kmpj', 330, 0.6, mouth='yell', eyes='angry', arm_up=True); nightcap(d, 330, FB, 0.6, CO); squirrel(d, 800, 1720, 1.2)
        x, y, S = mouthpt(330, FB, 0.6)
        for i in range(3): d.line((x - 50 + i * 40, y + 10, x - 40 + i * 40, y + 40), fill=WHITE, width=5)
        label(d, "MIDNIGHT HUNT", WHITE, 960, 84)
    elif k == 'km':
        d = P(img, 'km', 760, mouth='smile' if t < T(5) else 'o', eyes='normal' if t < T(5) else 'wide')
        card(d, t, [(T(1), "KYLE MONANGAI"), (T(2), "BEARS RB"), (T(3), "#25"), (T(4), "7TH ROUND PICK"), (T(5), "HUNGRY"), (T(6), "VERY HUNGRY")], hl=CO, size=42, gap=68)
    elif k == 'caf':
        d.rectangle((60, 1450, 1020, 1520), fill=(150, 110, 80))
        for i in range(4): d.ellipse((120 + i * 230, 1400, 260 + i * 230, 1460), fill=WHITE, outline=(120, 120, 120), width=4)
        d = P(img, 'km', 540, 0.62, mouth='flat', eyes='angry'); label(d, "CAFETERIA: REJECTED" if t < T(8) else "DIDN'T CATCH IT? WON'T EAT IT", WHITE, 980, 60)
    elif k == 'hunt':
        crouch = t >= T(12)
        d = crawl(img, 540 if t >= T(11) else 300 + (t - T(9)) * 80, t=0 if crouch else t, mouth='flat', eyes='side_r' if t < T(13) else 'angry')
        if t >= T(11) and t < T(12):
            x, y, S = sp(540, 1780, 0.55, 450, 330)
            for i in range(3): d.arc((x + 80 + i * 30, y - 260 - i * 20, x + 160 + i * 30, y - 180 - i * 20), 200, 340, fill=WHITE, width=4)
        if t >= T(13): squirrel(d, 860, 1650, 1.0); text(d, (700, 1350), "POUNCE!", F(FL, 70), fill=(255, 220, 0), stroke=8)
        label(d, step(t, [(T(9), "ALL FOURS"), (T(10), "THROUGH THE BUSHES"), (T(11), "*SNIFF SNIFF*"), (T(12), "WAITING..."), (T(13), "*POUNCE*")]), WHITE, 960, 72)
    elif k == 'prey':
        kind = step(t, [(T(14), 0), (T(15), 1), (T(16), 2), (T(17), 3), (T(18), 4)])
        if kind < 4: d = crawl(img, 320, t=t, mouth='yell', eyes='angry')
        if kind == 0: squirrel(d, 820, 1700, 1.3)
        elif kind == 1: pigeon(d, 820, 1700, 1.3)
        elif kind == 2:
            d.rectangle((640, 1500, 1000, 1760), fill=(40, 90, 60), outline=(20, 40, 30), width=6); raccoon(d, 790, 1480, 1.1)
        elif kind == 3: goose(d, 820, 1700, 1.6, t)
        else:
            goose(d, 380 + math.sin(t * 6) * 60, 1700, 1.8, t); d = P(img, 'km', 820, 0.5, mouth='yell', eyes='wide', angle=20)
            feathers(d, t, 4)
        label(d, ["SQUIRRELS", "PIGEONS", "DUMPSTER RACCOON", "ONE TIME: A GOOSE", "THE GOOSE WON"][kind], WHITE, 960, 80)
    elif k == 'raw':
        d = P(img, 'km', 540, 1.1, fb=FB + 400, mouth='laugh', eyes='angry'); x, y, S = mouthpt(540, FB + 400, 1.1)
        if t >= T(20): feathers(d, t)
        if t >= T(21):
            for i in range(6): d.line((x - 60 + i * 25, y + 10, x - 50 + i * 25, y + 40), fill=(130, 100, 70), width=6)
        label(d, step(t, [(T(19), "ALL RAW"), (T(20), "FEATHERS"), (T(21), "FUR"), (T(22), "*CRUNCH*")]), WHITE, 830, 90)
    elif k == 'lot':
        d.rounded_rectangle((540, 1450, 1000, 1700), 40, fill=(200, 30, 40), outline=(20, 20, 20), width=6)
        for x in (620, 920): d.ellipse((x - 50, 1650, x + 50, 1750), fill=(20, 20, 20))
        d = P(img, 'cw', 330, 0.55, mouth='o', eyes='wide', arm_up=t >= T(24))
        text(d, (540, 1150), "*GRRRRR*", F(FL, 70), fill=(255, 90, 90), stroke=8)
        label(d, "GROWLING" if t < T(24) else "CALEB: LOCKS THE CAR", WHITE, 960, 72)
    elif k == 'game':
        if t < T(26): d = P(img, 'km', 540, mouth='smug'); label(d, "GAME DAY", WHITE, 980, 90)
        else:
            for i, x in enumerate((240, 820)): d = P(img, 'cb', x, 0.5, mouth='o', eyes='wide' if t < T(28) else 'side_l')
            d = crawl(img, 300 + ((t - T(26)) * 250) % 500, t=t, mouth='laugh', eyes='angry')
            x, y, S = sp(300 + ((t - T(26)) * 250) % 500, 1780, 0.55, 450, 800); ball(img, x, y, 0.9, 80); d = ImageDraw.Draw(img)
            if t >= T(28):
                for x in (240, 820): text(d, (x, 1250), "?", F(FL, 90), fill=WHITE, stroke=8)
            label(d, step(t, [(T(26), "ALL FOURS RUN"), (T(27), "LOWER THAN ANY LB"), (T(28), "WHERE'D HE GO?")]), WHITE, 980, 72)
    elif k == 'bite':
        if t < T(30):
            d = P(img, 'cb', 700, 0.6, mouth='yell', eyes='wide'); d = crawl(img, 420, t=0, mouth='yell', eyes='angry'); text(d, (650, 1600), "CHOMP", F(FL, 70), fill=(255, 220, 0), stroke=8)
            counter(d, "+15 YARDS", (80, 230, 120), y0=860)
        else:
            d = P(img, 'ref', 760, 0.58, mouth='yell' if t < T(31) else 'o', eyes='angry' if t < T(31) else 'wide', arm_up=t < T(31)); d = crawl(img, 330, t=t, mouth='yell', eyes='angry')
            if t < T(31): flag(d, 760, 900, t); label(d, "UNNECESSARY BITING", (255, 220, 0), 980, 66)
            else: text(d, (450, 1450), "GRRRR", F(FL, 70), fill=(255, 90, 90), stroke=8); label(d, "*GROWLS AT THE REF*", WHITE, 980, 66)
    elif k == 'half':
        px = 540 + math.sin(t * 2) * 360; pigeon(d, px + 220 * (1 if math.cos(t * 2) > 0 else -1), 1650, 1.0)
        d = crawl(img, px, t=t, mouth='laugh', eyes='angry')
        for i in range(5): text(d, (120 + i * 200, 1150 + (i % 2) * 40), "♪", F(FA, 70), fill=WHITE, stroke=0)
        label(d, "HALFTIME PIGEON CHASE", WHITE, 960, 70)
    elif k == 'coach':
        if t < T(34): d = P(img, 'bj', 540, mouth='smile', headset=True); bubble(d, 540, 980, 640, 120, "MOST NATURAL RB EVER.", 46)
        else:
            img = hotel_bg(); d = ImageDraw.Draw(img); d.rectangle((100, 1450, 980, 1650), fill=(240, 240, 250), outline=(120, 120, 140), width=6)
            d = P(img, 'ds', 820, 0.5, mouth='o', eyes='wide'); d = crawl(img, 360, 0.45, t=t, y=1500, mouth='laugh', eyes='angry')
            label(d, "SWIFT: NEW ROOMMATE PLEASE", WHITE, 960, 64)
    elif k == 'outro':
        d = crawl(img, 360, 0.45, t=t, y=1850, mouth='laugh', eyes='angry'); squirrel(d, 820, 1780, 0.9); vote(d, "HUNT ON ALL FOURS TO MAKE IT?")
