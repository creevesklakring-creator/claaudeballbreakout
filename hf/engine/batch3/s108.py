T = lambda i: SENT[i][0]
LB = (110, 180, 230); LN = (0, 42, 94); LY = (255, 194, 14); MB = (40, 120, 220)
CHARS['jh10'] = player('10', (240, 210, 190), LB, numcol=WHITE, stroke=LN, pants=WHITE, hair=(110, 75, 45), style='swoop', beard='stubble', trim=LY)
CHARS['mrb'] = coach((238, 205, 180), MB, hair=(95, 65, 40), style='swoop', beard='full', pants=(40, 40, 50))
CHARS['jhb'] = coach((232, 195, 165), LN, hair=(205, 205, 205), style='short', pants=(200, 175, 125))
CHARS['fan'] = civ((205, 160, 125), hair=(30, 22, 15), style='short', beard='stubble', outfit='shirt')
CHARS['hd'] = coach((110, 72, 50), (240, 240, 240), hair=(20, 15, 10), style='short', pants=(60, 60, 70))
SCENES = [dict(k='intro', t=0.0, title='THE PROMISE'), dict(k='promise', t=T(1), title='FREE CONTENT'), dict(k='d1', t=T(4), title='FIRST DRIVE'),
 dict(k='q2', t=T(7), title='SECOND QUARTER'), dict(k='wk4', t=T(10), title='WEEK 4'), dict(k='jh', t=T(11), title='JIM HARBAUGH'),
 dict(k='wk10', t=T(15), title='WEEK 10'), dict(k='car', t=T(17), title='ROCK BOTTOM'), dict(k='q4', t=T(18), title='FOURTH QUARTER'), dict(k='outro', t=T(21), title='YOU DECIDE')]
FIELD = stadium(LB, LY); LOCK = lockerroom((20, 60, 110))
def lotbg():
    im = grad((40, 40, 80), (90, 80, 120)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(70, 70, 75))
    d.chord((-200, 700, 1280, 1500), 180, 360, fill=(180, 190, 200), outline=(120, 130, 140), width=8); text(d, (540, 1050), "SOFI", F(FL, 110), fill=(60, 70, 90), stroke=0); return im
LOT = lotbg()
BG = dict(intro=FIELD, promise=LOCK, d1=FIELD, q2=FIELD, wk4=LOCK, jh=FIELD, wk10=LOCK, car=LOT, q4=LOT, outro=FIELD)
def check(d, x, y, s=1.0):
    d.rectangle((x - 200 * s, y - 80 * s, x + 200 * s, y + 80 * s), fill=(250, 250, 240), outline=(20, 20, 20), width=5); text(d, (x, y), "$1,000,000", F(FA, int(54 * s)), fill=(40, 120, 60), stroke=0)
def pick(d, t0, t):
    if t >= t0: text(d, (540, 950), "PICK!", F(FL, 130), fill=(230, 60, 60), stroke=12)
def bigcar(d, x, y, s=1.0):
    d.rounded_rectangle((x - 330 * s, y - 180 * s, x + 330 * s, y + 40 * s), int(40 * s), fill=(70, 70, 80), outline=(20, 20, 20), width=6)
    d.polygon([(x - 200 * s, y - 180 * s), (x - 140 * s, y - 320 * s), (x + 150 * s, y - 320 * s), (x + 220 * s, y - 180 * s)], fill=(70, 70, 80), outline=(20, 20, 20))
    d.polygon([(x - 170 * s, y - 185 * s), (x - 120 * s, y - 300 * s), (x + 10 * s, y - 300 * s), (x + 10 * s, y - 185 * s)], fill=(150, 200, 230))
    for wx in (x - 200 * s, x + 200 * s): d.ellipse((wx - 70 * s, y - 30 * s, wx + 70 * s, y + 110 * s), fill=(25, 25, 25))
def carfront(d, x, y, s=1.0):
    d.rounded_rectangle((x - 330 * s, y - 180 * s, x + 330 * s, y + 40 * s), int(40 * s), fill=(70, 70, 80), outline=(20, 20, 20), width=6)
    for wx in (x - 200 * s, x + 200 * s): d.ellipse((wx - 70 * s, y - 30 * s, wx + 70 * s, y + 110 * s), fill=(25, 25, 25))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jh10', 300, 0.62, mouth='o', eyes='wide', arm_up=True); d = P(img, 'mrb', 790, 0.6, mouth='yell', eyes='wide'); check(d, 790, 1500, 0.9)
        label(d, "$1 MILLION PER INTERCEPTION", (80, 230, 120), 880, 74)
    elif k == 'promise':
        d = P(img, 'mrb', 330, 0.62, mouth='laugh', arm_up=True)
        if t < T(2): label(d, "MRBEAST: FREE CONTENT", WHITE, 880, 84)
        else: board(d, [("ONE SEASON: 3 PICKS", WHITE)] + ([("ONE PLAYOFF GAME: 4", (230, 60, 60))] if t >= T(3) else []), y0=820, w=760)
    elif k == 'd1':
        if t < T(6): d = P(img, 'jh10', 540, 0.64, mouth='o', eyes='wide', arm_up=True); pick(d, T(5), t)
        else: d = P(img, 'fan', 540, 0.62, mouth='laugh', arm_up=True); check(d, 540, 1500, 1.0); label(d, "UPPER DECK FAN: MILLIONAIRE", (80, 230, 120), 880, 72)
    elif k == 'q2':
        if t < T(9): d = P(img, 'jh10', 540, 0.64, mouth='o', eyes='wide', arm_up=True); pick(d, T(8), t)
        else:
            d = P(img, 'hd', 540, 0.62, mouth='laugh', arm_up=True); d.rectangle((430, 1450, 650, 1500), fill=(200, 160, 110), outline=(20, 20, 20), width=4)
            for i in range(4): d.rounded_rectangle((445 + i * 50, 1420, 485 + i * 50, 1450), 10, fill=(230, 150, 80))
            label(d, "HOT DOG VENDOR QUITS ON THE SPOT", WHITE, 880, 66)
    elif k == 'wk4':
        d = P(img, 'mrb', 330, 0.62, mouth='o', eyes='sleep'); tears(d, 330, FB, 0.62, t)
        for i in range(6): d.rounded_rectangle((640 + (i % 3) * 120, 1500 + (i // 3) * 80, 740 + (i % 3) * 120, 1560 + (i // 3) * 80), 8, fill=(100, 60, 30), outline=(20, 20, 20), width=3)
        d.rounded_rectangle((640, 1360, 1000, 1460), 12, fill=WHITE, outline=(20, 20, 20), width=5); text(d, (820, 1410), "FOR SALE", F(FL, 50), fill=(200, 40, 40), stroke=0)
        board(d, [("CHARGERS: 0-4", LB), ("SELLING HIS CHOCOLATE CO.", WHITE)], y0=820, w=760)
    elif k == 'jh':
        d = P(img, 'jhb', 300, 0.62, mouth='yell', arm_up=t < T(13)); d = P(img, 'jh10', 790, 0.64, mouth='flat' if t < T(14) else 'o', eyes='side_l', arm_up=t >= T(13))
        if t < T(13): bubble(d, 440, 960, 760, 150, "\"WHO'S GOT IT BETTER THAN US?\"", 50)
        elif t < T(14): label(d, "HERBERT POINTS AT THE STANDS", WHITE, 880, 74)
        else: bubble(d, 640, 960, 760, 150, "\"LITERALLY ALL OF THEM, COACH.\"", 50)
    elif k == 'wk10':
        if t < T(16): d = P(img, 'jh10', 540, 0.64, mouth='flat', eyes='sleep'); board(d, [("WEEK 10", WHITE), ("PICKS > TOUCHDOWNS", (230, 60, 60))], y0=820, w=680)
        else:
            d = P(img, 'mrb', 330, 0.62, mouth='o', eyes='sleep'); tears(d, 330, FB, 0.62, t)
            rows = [(T(16), "SOLD: THE HOUSE"), (T(16) + 1.2, "SOLD: THE STUDIO"), (T(16) + 2.4, "SOLD: EVERY LAMBORGHINI")]
            board(d, [(s_, WHITE if i < 2 else (230, 60, 60)) for i, (tt, s_) in enumerate(rows) if t >= tt], y0=820, w=780)
    elif k == 'car':
        bigcar(d, 540, 1700, 1.2); P(img, 'mrb', 440, 0.42, fb=1800, mouth='flat', eyes='side_r'); d = ImageDraw.Draw(img); carfront(d, 540, 1700, 1.2)
        d.rounded_rectangle((500, 1380, 550, 1460), 8, fill=(25, 25, 30)); d.rectangle((506, 1390, 544, 1450), fill=(120, 200, 150))
        label(d, "SLEEPING IN HIS CAR. REFRESHING.", WHITE, 880, 70)
    elif k == 'q4':
        if t < T(20):
            img.paste(FIELD); d = P(img, 'jh10', 540, 0.64, mouth='o', eyes='wide', arm_up=True); pick(d, T(19), t)
            if t < T(19): label(d, "FOURTH QUARTER", WHITE, 880, 90)
        else:
            bigcar(d, 420, 1700, 1.2); P(img, 'mrb', 320, 0.42, fb=1800, mouth='flat', eyes='sleep'); d = ImageDraw.Draw(img); carfront(d, 420, 1700, 1.2); d = P(img, 'fan', 900, 0.55, mouth='laugh', eyes='wide', arm_up=True)
            x, y, S = sp(900, FB, 0.55, 680, 200); d.ellipse((x - 20, y - 60, x + 20, y - 20), outline=(200, 200, 210), width=6); d.rectangle((x - 6, y - 20, x + 6, y + 20), fill=(200, 200, 210))
            label(d, "HANDS A RANDOM FAN HIS CAR KEYS", WHITE, 880, 68)
    elif k == 'outro':
        d = P(img, 'jh10', 300, 0.55, mouth='flat'); d = P(img, 'mrb', 790, 0.55, mouth='o', eyes='wide')
        board(d, [("HOW MANY PICKS TO", WHITE), ("BANKRUPT MRBEAST?", (80, 230, 120))], y0=820, w=760)
