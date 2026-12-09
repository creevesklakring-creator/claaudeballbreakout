T = lambda i: SENT[i][0]
TX = (191, 87, 0); SKA = (238, 205, 180); HA = (120, 80, 45)
CHARS['am'] = player('16', SKA, TX, numcol=WHITE, stroke=(60, 30, 0), pants=WHITE, hair=HA, style='swoop', trim=WHITE)
CHARS['as'] = player('16', SKA, (110, 110, 120), numcol=WHITE, stroke=(40, 40, 50), pants=(200, 200, 200), hair=HA, style='swoop', trim=(40, 40, 50))
CHARS['ad2'] = player('16', SKA, (120, 30, 40), numcol=WHITE, stroke=(230, 200, 80), pants=(230, 200, 80), hair=HA, style='swoop', trim=(230, 200, 80))
CHARS['awh'] = coach(SKA, (200, 60, 50), hair=HA, style='swoop', pants=(40, 40, 50))
CHARS['doug'] = player('7', (225, 190, 160), (120, 30, 40), numcol=WHITE, stroke=(230, 200, 80), pants=(230, 200, 80), hair=(200, 160, 90), style='short', beard='mustache', trim=(230, 200, 80))
CHARS['sc1'] = coach((215, 175, 145), (60, 60, 70), hair=(90, 70, 50), style='balding')
CHARS['sc2'] = coach((120, 82, 58), (40, 60, 90), hair=(20, 15, 10), style='short', beard='full')
CHARS['mom'] = coach((240, 212, 190), (180, 100, 160), hair=(150, 110, 70), style='swoop', pants=(60, 60, 80))
SCENES = [dict(k='intro', t=0.0, title='ARCH SMITH'), dict(k='same', t=T(1), title='SAME GUY'), dict(k='hs', t=T(4), title='HIGH SCHOOL'),
 dict(k='rec', t=T(6), title='RECRUITING'), dict(k='call', t=T(7), title='SIGNING DAY'), dict(k='mom', t=T(9), title='HIS MOM'),
 dict(k='offer', t=T(10), title='THE OFFER'), dict(k='scout', t=T(11), title='THE SCOUTS'), dict(k='doug', t=T(14), title='COLLEGE'),
 dict(k='cut', t=T(15), title='THE PROS'), dict(k='wh', t=T(18), title='NOW'), dict(k='outro', t=T(21), title='YOU DECIDE')]
FIELD = stadium(TX, WHITE); GRAYF = stadium((110, 110, 120), (200, 200, 200)); D2 = stadium((120, 30, 40), (230, 200, 80))
def diner():
    im = grad((250, 240, 200), (230, 215, 170)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(140, 110, 80))
    d.rectangle((0, 1350, W, 1560), fill=(120, 120, 125), outline=(70, 70, 75), width=6)
    for i in range(4): d.rectangle((80 + i * 240, 800, 260 + i * 240, 1000), fill=(150, 200, 240), outline=(90, 90, 95), width=6)
    return im
def town():
    im = grad((150, 200, 240), (220, 235, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(90, 90, 95))
    d.line((540, 900, 540, 1500), fill=(60, 60, 65), width=16); d.rounded_rectangle((490, 800, 590, 1000), 14, fill=(40, 40, 45))
    for i, c in enumerate([(230, 60, 60), (240, 200, 60), (70, 200, 90)]): d.ellipse((515, 815 + i * 60, 565, 865 + i * 60), fill=c)
    return im
DIN = diner(); TOWN = town(); HOME = grad((245, 230, 210), (220, 200, 175)); TVR = grad((70, 60, 80), (40, 35, 45))
BG = dict(intro=FIELD, same=FIELD, hs=GRAYF, rec=HOME, call=HOME, mom=HOME, offer=TOWN, scout=D2, doug=D2, cut=GRAYF, wh=DIN, outro=DIN)
def nametag(d, cx, fb, sc, s='ARCH'):
    x, y, S = sp(cx, fb, sc, 330, 640); d.rectangle((x - 70 * S, y - 40 * S, x + 70 * S, y + 40 * S), fill=WHITE, outline=(20, 20, 20), width=max(2, int(4 * S)))
    text(d, (x, y), s, F(FL, max(14, int(40 * S))), fill=(200, 40, 40), stroke=0)
def stars(d, x, y, n, tot=5, s=1.0):
    for i in range(tot):
        cx = x + (i - tot / 2 + 0.5) * 110 * s; pts = []
        for j in range(10): a = -math.pi / 2 + j * math.pi / 5; r = (45 if j % 2 == 0 else 18) * s; pts.append((cx + math.cos(a) * r, y + math.sin(a) * r))
        d.polygon(pts, fill=(255, 210, 50) if i < n else (120, 120, 120))
def phone(d, x, y, s=1.0):
    d.rounded_rectangle((x - 70 * s, y - 130 * s, x + 70 * s, y + 130 * s), int(16 * s), fill=(30, 30, 35)); d.rectangle((x - 58 * s, y - 108 * s, x + 58 * s, y + 108 * s), fill=(140, 200, 255))
    text(d, (x, y - 40 * s), "0", F(FL, int(80 * s)), fill=(20, 20, 20), stroke=0); text(d, (x, y + 40 * s), "CALLS", F(FL, int(30 * s)), fill=(20, 20, 20), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'am', 540, 0.68, mouth='o', eyes='wide'); d.rounded_rectangle((260, 880, 820, 1000), 14, fill=WHITE, outline=(20, 20, 20), width=6)
        text(d, (400, 940), "MANNING", F(FL, 52), fill=(150, 150, 150), stroke=0); d.line((290, 940, 520, 940), fill=(220, 40, 40), width=10); text(d, (680, 940), "SMITH", F(FL, 60), fill=(220, 40, 40), stroke=0)
        label(d, "WHAT IF ARCH WAS NOT A MANNING?", TX, 780, 62)
    elif k == 'same':
        d = P(img, 'am', 540, 0.66, mouth='smile'); label(d, step(t, [(T(1), "SAME ARM"), (T(2), "SAME STATS"), (T(3), "DIFFERENT LAST NAME")]), WHITE, 880, 84)
    elif k == 'hs':
        d = P(img, 'as', 540, 0.66, mouth='smile', arm_up=True); board(d, [("DECENT NUMBERS", WHITE)], y0=880, w=600)
        if t >= T(5): label(d, "NOBODY CARED", (180, 180, 180), 1120, 84)
    elif k == 'rec':
        d.rounded_rectangle((140, 900, 940, 1500), 20, fill=WHITE, outline=(60, 60, 60), width=6); text(d, (540, 970), "ARCH SMITH", F(FL, 60), fill=(20, 20, 20), stroke=0)
        stars(d, 540, 1080, 2, 5, 1.0); d.rectangle((400, 1160, 680, 1440), fill=(200, 200, 200)); P(img, 'doug', 540, 0.22, fb=1440 + 0, mouth='flat'); d = ImageDraw.Draw(img)
        label(d, "WRONG KID IN THE PHOTO", WHITE, 1600, 70)
    elif k == 'call':
        d = P(img, 'as', 330, 0.62, mouth='flat', eyes='side_l'); phone(d, 780, 1350, 1.4); label(d, "TEXAS DIDN'T CALL" if t < T(8) else "NOBODY CALLED", WHITE, 880, 80)
    elif k == 'mom':
        d = P(img, 'mom', 760, 0.6, mouth='smug', eyes='side_l'); d = P(img, 'as', 330, 0.6, mouth='o', eyes='wide'); bubble(d, 760, 980, 560, 140, "\"GAME MANAGER.\"", 60)
    elif k == 'offer':
        d = P(img, 'as', 260, 0.55, mouth='flat'); d.rectangle((640, 1250, 1040, 1500), fill=(200, 190, 170), outline=(90, 80, 70), width=6); d.rectangle((640, 1180, 1040, 1250), fill=(240, 200, 60), outline=(90, 80, 70), width=6)
        text(d, (840, 1215), "DINER", F(FL, 50), fill=(20, 20, 20), stroke=0); label(d, "ONE OFFER. DIVISION TWO.", WHITE, 1100, 74)
    elif k == 'scout':
        if t < T(13):
            x = 1080 - (t - T(12)) * 250 if t >= T(12) + 1.5 else 760
            d = P(img, 'sc1', x, 0.55, mouth='laugh' if t >= T(12) else 'flat'); d = P(img, 'sc2', x + 200, 0.55, mouth='laugh' if t >= T(12) else 'flat'); d = P(img, 'ad2', 260, 0.55, mouth='o', eyes='wide')
            label(d, "THEY LEFT AT HALFTIME FOR WINGS" if t >= T(12) + 1.5 else "THEY LOOKED AT HIS NUMBERS", WHITE, 880, 64)
        else:
            d.rectangle((140, 900, 940, 1400), fill=(250, 245, 210), outline=(150, 140, 100), width=6)
            for i in range(6): d.line((180, 970 + i * 70, 900, 970 + i * 70), fill=(150, 190, 230), width=3)
            text(d, (540, 1080), "\"THROWS LIKE HE'S", F(FL, 52), fill=(30, 30, 120), stroke=0); text(d, (540, 1180), "SKIPPING A ROCK\"", F(FL, 52), fill=(30, 30, 120), stroke=0)
            for i in range(4): rx = 300 + i * 160; d.ellipse((rx - 30, 1600 - abs(math.sin(t * 6 + i)) * 100, rx + 30, 1630 - abs(math.sin(t * 6 + i)) * 100), fill=(130, 130, 135))
    elif k == 'doug':
        bench(d, 1700); d = P(img, 'ad2', 300, 0.5, fb=1720, mouth='flat', eyes='sleep'); d = P(img, 'doug', 760, 0.62, mouth='laugh', arm_up=True)
        counter(d, "YEARS ON THE BENCH: " + str(min(4, 1 + int((t - T(14)) * 1.2))), (255, 210, 50), 880, 760); text(d, (760, 1150), "DOUG (WALK ON)", F(FL, 44), fill=WHITE, stroke=6)
    elif k == 'cut':
        d = P(img, 'as', 540, 0.62, mouth='flat', eyes='sleep')
        rows = [("CUT: ARENA LEAGUE", (255, 90, 90))]
        if t >= T(16): rows.append(("CUT: OHIO SEMI PRO", (255, 90, 90)))
        if t >= T(17): rows.append(("CUT: CHURCH FLAG LEAGUE", (255, 90, 90)))
        board(d, rows, y0=800, w=860)
    elif k == 'wh':
        if t < T(19):
            d = P(img, 'awh', 540, 0.66, fb=1640, mouth='flat', eyes='sleep'); d.rectangle((260, 1460, 820, 1560), fill=(60, 60, 65)); nametag(d, 540, 1640, 0.66)
            for i in range(4): stink(d, 360 + i * 120, 1420, t + i * 0.3, (230, 230, 230))
            label(d, "WORKS THE GRILL", WHITE, 880, 90)
        elif t < T(20):
            img.paste(TVR); d = ImageDraw.Draw(img); d.rectangle((240, 700, 840, 1020), fill=(15, 15, 20), outline=(60, 60, 70), width=12); d.rectangle((270, 730, 810, 990), fill=(70, 150, 70))
            d = P(img, 'awh', 540, 0.5, fb=1880, mouth='yell', eyes='angry', arm_up=True); x, y, S = sp(540, 1880, 0.5, 450, 760)
            for i in range(5): d.rectangle((x - 120 + i * 50, y + (i % 2) * 60, x - 80 + i * 50, y + 30 + (i % 2) * 60), fill=(215, 170, 90))
            bubble(d, 540, 1130, 760, 140, "\"I COULD'VE DONE THAT!\"", 56)
        else:
            d = P(img, 'awh', 540, 1.2, fb=FB + 480, mouth='flat', eyes='sleep'); nametag(d, 540, FB + 480, 1.2); label(d, "NAME TAG: JUST \"ARCH\"", WHITE, 900, 80)
    elif k == 'outro':
        d = P(img, 'awh', 420, 0.55, mouth='flat'); nametag(d, 420, FB, 0.55); vote2(d, "WHAT SHOULD SCOUTS LOOK AT?", "STATS", "LAST NAME")
