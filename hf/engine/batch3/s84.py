T = lambda i: SENT[i][0]
RS = (165, 172, 175); RK = (20, 20, 22)
CHARS['fm'] = player('15', (225, 190, 160), RK, numcol=WHITE, stroke=RS, pants=RS, hair=(35, 25, 18), style='swoop', trim=RS)
CHARS['fmh'] = coach((225, 190, 160), RK, hair=(35, 25, 18), style='swoop', pants=(60, 60, 70))
CHARS['ref'] = coach((215, 175, 145), (240, 240, 240), hair=(60, 45, 30), style='short', pants=WHITE)
CHARS['cop'] = coach((120, 82, 58), (30, 45, 90), hair=(20, 15, 10), style='short', pants=(30, 45, 90), beard='mustache')
CHARS['rc'] = coach((230, 195, 170), RK, hair=(100, 80, 60), style='short')
SCENES = [dict(k='intro', t=0.0, title='THE GOOD BOY'), dict(k='nice', t=T(1), title='THE NICEST GUY'), dict(k='lane', t=T(5), title='THE COMMUTE'),
 dict(k='nobody', t=T(6), title='NOBODY CARED'), dict(k='shake', t=T(8), title='FERNANDO CARED'), dict(k='cry', t=T(10), title='THE SHOULDER'),
 dict(k='prac', t=T(11), title='PRACTICE'), dict(k='cop', t=T(14), title='THE POLICE STATION'), dict(k='paid', t=T(17), title='THE TICKET'),
 dict(k='letter', t=T(18), title='THE OVERPASS'), dict(k='sig', t=T(19), title='NOW'), dict(k='outro', t=T(22), title='YOU DECIDE')]
def road():
    im = grad((140, 190, 235), (200, 225, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1100, W, H), fill=(80, 80, 85))
    for y in (1350, 1650):
        for x in range(0, W, 200): d.rectangle((x, y - 8, x + 110, y + 8), fill=(240, 240, 240))
    return im
def station():
    im = grad((120, 130, 150), (80, 85, 100)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(70, 70, 80))
    d.rectangle((250, 450, 830, 560), fill=(30, 45, 90)); text(d, (540, 505), "POLICE", F(FL, 70), fill=WHITE, stroke=0); return im
def overpass():
    im = grad((140, 190, 235), (200, 225, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(80, 80, 85))
    d.rectangle((0, 850, W, 1020), fill=(150, 150, 155), outline=(90, 90, 95), width=8)
    for x in (120, 960): d.rectangle((x - 40, 1020, x + 40, 1500), fill=(130, 130, 135))
    return im
ROAD = road(); STA = station(); OVR = overpass(); FIELD = stadium(RK, RS); LOCK = lockerroom((60, 60, 65))
def store():
    im = grad((235, 235, 225), (215, 215, 205)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(200, 200, 195))
    for x in (60, 760):
        d.rectangle((x, 700, x + 260, 1550), fill=(180, 120, 70))
        for j in range(5):
            d.line((x, 800 + j * 150, x + 260, 800 + j * 150), fill=(120, 80, 40), width=6)
            for i in range(4): d.rectangle((x + 15 + i * 60, 740 + j * 150, x + 60 + i * 60, 795 + j * 150), fill=[(220, 60, 60), (60, 150, 220), (240, 200, 60), (80, 180, 90)][(i + j) % 4])
    return im
STORE = store()
BG = dict(intro=ROAD, nice=FIELD, lane=ROAD, nobody=ROAD, shake=ROAD, cry=ROAD, prac=FIELD, cop=STA, paid=STA, letter=OVR, sig=LOCK, outro=FIELD)
def halo(d, cx, fb, sc, t):
    x, y, S = sp(cx, fb, sc, 450, 40 + 10 * math.sin(t * 3)); d.ellipse((x - 120 * S, y - 30 * S, x + 120 * S, y + 30 * S), outline=(255, 225, 80), width=max(4, int(14 * S)))
def signal(d, x, y, t, s=1.0, right=True):
    if int(t * 3) % 2:
        d.polygon([(x, y - 40 * s), (x + (70 if right else -70) * s, y), (x, y + 40 * s)], fill=(255, 170, 30), outline=(20, 20, 20))
def drive(img, d, x, y, t, s=1.3, cry=False, haz=False):
    d.rounded_rectangle((x - 70 * s, y - 95 * s, x + 70 * s, y - 40 * s), int(16 * s), fill=(170, 210, 240), outline=(20, 20, 20), width=5)
    sc = 0.27 * s; fb = y - 50 * s + (1100 - 950) * sc
    d = P(img, 'fm', x + 40 * s, sc, fb=fb, mouth='o' if cry else 'smile', eyes='sleep' if cry else 'normal', arm_up=True)
    if cry: tears(d, x + 40 * s, fb, sc, t)
    d.rounded_rectangle((x - 120 * s, y - 50 * s, x + 120 * s, y + 30 * s), int(20 * s), fill=(40, 40, 45), outline=(20, 20, 20), width=5)
    for k2 in (-1, 1): d.ellipse((x + k2 * 75 * s - 30 * s, y + 5 * s, x + k2 * 75 * s + 30 * s, y + 65 * s), fill=(20, 20, 20))
    if haz and int(t * 3) % 2:
        for k2 in (-1, 1): d.ellipse((x + k2 * 120 * s - 15 * s, y - 30 * s, x + k2 * 120 * s + 15 * s, y), fill=(255, 170, 30))
    return d
def snot(d, cx, fb, sc, t):
    x, y, S = sp(cx, fb, sc, 455, 375); d.line((x, y, x + 4 * S, y + 40 * S + 10 * S * math.sin(t * 3)), fill=(170, 220, 120), width=max(3, int(14 * S)))
def puffy(d, cx, fb, sc):
    for s in (-1, 1): x, y, S = sp(cx, fb, sc, 450 + s * 70, 330); d.arc((x - 50 * S, y - 10 * S, x + 50 * S, y + 50 * S), 0, 180, fill=(220, 120, 130), width=max(3, int(10 * S)))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = drive(img, d, 540, 1680, t, 2.0, cry=True, haz=True); label(d, "MENDOZA FORGOT HIS TURN SIGNAL", (255, 170, 30), 880, 66)
        text(d, (540, 1050), "ONE TIME", F(FL, 90), fill=(255, 90, 90), stroke=10)
    elif k == 'nice':
        if t < T(2):
            d = P(img, 'fm', 540, 0.66, mouth='smile'); halo(d, 540, FB, 0.66, t); label(d, "NICEST GUY IN THE NFL", (255, 225, 80), 880, 80)
        elif t < T(3):
            d = P(img, 'ref', 780, 0.58, mouth='o', eyes='wide'); d = P(img, 'fm', 320, 0.62, mouth='smile'); halo(d, 320, FB, 0.62, t); bubble(d, 360, 960, 560, 140, "\"PLEASE, SIR.\"", 60)
        elif t < T(4):
            d.rectangle((0, 1100, W, H), fill=(80, 80, 85)); d = P(img, 'fmh', 380, 0.62, mouth='smile', arm_up=False); halo(d, 380, FB, 0.62, t)
            d.rectangle((600, 1450, 880, 1620), outline=(180, 180, 190), width=10); d.ellipse((620, 1640, 660, 1680), fill=(20, 20, 20)); d.ellipse((820, 1640, 860, 1680), fill=(20, 20, 20))
            for i in range(25): rx = (i * 83 + t * 300) % 1080; ry = (i * 137 + t * 900) % 1900; d.line((rx, ry, rx - 10, ry + 40), fill=(150, 190, 240), width=3)
            label(d, "RETURNS THE CART IN THE RAIN", WHITE, 880, 66)
        else:
            d = P(img, 'fm', 540, 0.66, mouth='smile'); halo(d, 540, FB, 0.66, t); counter(d, "TIMES LATE: 0", (80, 230, 120), 880, 600)
    elif k == 'lane':
        x = 300 + (t - T(5)) * 120; y = 1750 - min(1, (t - T(5)) / 2.5) * 250; d = drive(img, d, x, y, t, 1.3)
        label(d, "CHANGED LANES", WHITE, 880, 84); text(d, (540, 1000), "NO SIGNAL", F(FL, 80), fill=(255, 90, 90), stroke=8)
    elif k == 'nobody':
        d = drive(img, d, 540, 1200, t, 1.3); car(d, 300, 1550, (200, 60, 60), 1.2); car(d, 800, 1550, (60, 150, 90), 1.2)
        label(d, "NOBODY HONKED" if t < T(7) else "NOBODY NOTICED", WHITE, 880, 84)
    elif k == 'shake':
        d = P(img, 'fmh', 540 + (math.sin(t * 50) * 6 if t >= T(9) else 0), 1.3, fb=FB + 560, mouth='o', eyes='wide')
        if t >= T(9):
            d.ellipse((240, 1500, 840, 2100), outline=(30, 30, 30), width=40)
        label(d, "BUT FERNANDO NOTICED" if t < T(9) else "HANDS SHAKING", (255, 90, 90), 900, 80)
    elif k == 'cry':
        d = drive(img, d, 540, 1680, t, 2.0, cry=True, haz=True); counter(d, "CRYING: " + str(min(45, int((t - T(10)) * 10))) + " MINUTES", (120, 190, 255), 880, 760)
    elif k == 'prac':
        d = P(img, 'fm', 540, 0.7 if t < T(13) else 1.3, fb=FB if t < T(13) else FB + 560, mouth='flat' if t < T(13) else 'o', eyes='sleep')
        sc = 0.7 if t < T(13) else 1.3; fb = FB if t < T(13) else FB + 560; puffy(d, 540, fb, sc); snot(d, 540, fb, sc, t)
        if t < T(12): label(d, "PUFFY EYES. SNOT.", (170, 220, 120), 880, 84)
        elif t < T(13): label(d, "WOULDN'T THROW A PASS", WHITE, 880, 80)
        else: bubble(d, 540, 960, 900, 150, "\"I DON'T DESERVE TO BE OUT HERE.\"", 48)
    elif k == 'cop':
        d = P(img, 'cop', 780, 0.62, mouth='flat', eyes='side_l'); d = P(img, 'fmh', 320, 0.62, mouth='o', eyes='wide', arm_up=t < T(15))
        if t < T(15): label(d, "TRIED TO TURN HIMSELF IN", WHITE, 880, 72)
        elif t < T(16): bubble(d, 760, 960, 560, 140, "\"THERE'S NO CRIME.\"", 54)
        else: bubble(d, 340, 960, 560, 140, "\"PLEASE. WRITE IT.\"", 56)
    elif k == 'paid':
        d = P(img, 'fmh', 540, 0.66, mouth='smile', arm_up=True); x, y, S = sp(540, FB, 0.66, 680, 200)
        d.rectangle((x - 60, y - 80, x + 60, y + 80), fill=WHITE, outline=(20, 20, 20), width=4); text(d, (x, y), "PAID\nx2", F(FL, 40), fill=(40, 160, 60), stroke=0)
        label(d, "PAID IT TWICE", (80, 230, 120), 880, 90)
    elif k == 'letter':
        for i in range(8): x0 = 80 + i * 120; d.rectangle((x0, 880, x0 + 100, 990), fill=WHITE, outline=(150, 150, 150), width=3); d.line((x0 + 15, 920, x0 + 85, 920), fill=(120, 120, 120), width=3); d.line((x0 + 15, 950, x0 + 70, 950), fill=(120, 120, 120), width=3)
        car(d, 300 + (t * 200) % 700, 1700, (200, 60, 60), 1.2); d = P(img, 'fmh', 540, 0.32, fb=860, mouth='smile', arm_up=True)
        label(d, "SORRY LETTERS FOR EVERY DRIVER", WHITE, 1150, 64)
    elif k == 'sig':
        if t >= T(20):
            img.paste(STORE); d = ImageDraw.Draw(img)
        d = P(img, 'fm' if t < T(20) else 'fmh', 540, 0.66, mouth='smile' if t < T(21) else 'o', eyes='normal' if t < T(21) else 'sleep', arm_up=True)
        x, y, S = sp(540, FB, 0.66, 680, 200); signal(d, x + 40, y, t, 1.3)
        label(d, "SIGNALS IN THE HALLWAY" if t < T(20) else ("SIGNALS IN THE GROCERY STORE" if t < T(21) else "SIGNALS BEFORE HE SNEEZES"), (255, 170, 30), 880, 64)
        if t >= T(21) + 1.2: text(d, (540, 1150), "AH-CHOO!", F(FL, 90), fill=WHITE, stroke=8)
    elif k == 'outro':
        d = P(img, 'fm', 420, 0.55, mouth='flat', eyes='sleep'); puffy(d, 420, FB, 0.55); vote(d, "SHOULD MENDOZA FORGIVE HIMSELF?")
