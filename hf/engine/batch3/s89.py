T = lambda i: SENT[i][0]
HB = (3, 32, 47); HR = (167, 25, 48)
CHARS['dm'] = player('10', (238, 205, 180), HB, numcol=WHITE, stroke=HR, pants=WHITE, hair=(140, 100, 60), style='short', trim=HR)
CHARS['dms'] = civ((238, 205, 180), hair=(140, 100, 60), outfit='suit')
CHARS['cj'] = player('7', (110, 72, 50), HB, numcol=WHITE, stroke=HR, pants=WHITE, hair=(20, 15, 10), trim=HR)
CHARS['dr'] = coach((95, 62, 44), HB, hair=(20, 15, 10), style='balding', beard='full')
CHARS['lb'] = player('54', (120, 80, 55), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
SCENES = [dict(k='intro', t=0.0, title='AGENT MILLS'), dict(k='sus', t=T(1), title='THE BACKUP'), dict(k='photo', t=T(3), title='THE LOCKER ROOM'),
 dict(k='bleach', t=T(5), title='UNDER THE BLEACHERS'), dict(k='ship', t=T(9), title='THE SHIPMENT'), dict(k='lose', t=T(10), title='THE LOSSES'),
 dict(k='wink', t=T(12), title='THE WINK'), dict(k='card', t=T(13), title='THE EVIDENCE'), dict(k='start', t=T(15), title='THE START'),
 dict(k='back', t=T(17), title='RETURN TO SENDER'), dict(k='plan', t=T(20), title='NOW'), dict(k='outro', t=T(21), title='YOU DECIDE')]
FIELD = stadium(HB, HR); LOCK = lockerroom((20, 50, 75))
def under():
    im = grad((25, 25, 30), (10, 10, 14)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(40, 40, 45))
    for i in range(7): y = 300 + i * 160; d.line((0, y, W, y + 120), fill=(70, 70, 80), width=26)
    return im
UND = under(); POST = grad((200, 180, 150), (170, 150, 120))
BG = dict(intro=LOCK, sus=LOCK, photo=LOCK, bleach=UND, ship=POST, lose=FIELD, wink=FIELD, card=LOCK, start=FIELD, back=LOCK, plan=LOCK, outro=FIELD)
def shades(d, cx, fb, sc):
    for s in (-1, 1): x, y, S = sp(cx, fb, sc, 450 + s * 70, 300); d.rounded_rectangle((x - 60 * S, y - 32 * S, x + 60 * S, y + 32 * S), int(12 * S), fill=(15, 15, 18))
    x, y, S = sp(cx, fb, sc, 450, 290); d.line((x - 20 * S, y, x + 20 * S, y), fill=(15, 15, 18), width=max(2, int(8 * S)))
def laptop(d, x, y, s=1.0, t=0):
    d.polygon([(x - 160 * s, y), (x + 160 * s, y), (x + 190 * s, y + 40 * s), (x - 190 * s, y + 40 * s)], fill=(80, 80, 90)); d.rectangle((x - 150 * s, y - 200 * s, x + 150 * s, y), fill=(30, 30, 35), outline=(90, 90, 100), width=4)
    for i in range(6):
        if (t * 4 + i) % 6 > i * 0.6: d.line((x - 130 * s, y - 180 * s + i * 28 * s, x - 130 * s + (60 + (i * 47) % 180) * s, y - 180 * s + i * 28 * s), fill=(80, 255, 120), width=4)
def box(d, x, y, s=1.0, lab='TO: BEIJING'):
    d.rectangle((x - 200 * s, y - 130 * s, x + 200 * s, y + 130 * s), fill=(190, 150, 100), outline=(110, 80, 50), width=6); d.rectangle((x - 200 * s, y - 15 * s, x + 200 * s, y + 15 * s), fill=(230, 210, 160))
    d.rectangle((x - 150 * s, y + 30 * s, x + 150 * s, y + 110 * s), fill=WHITE, outline=(60, 60, 60), width=3); text(d, (x, y + 70 * s), lab, F(FL, int(40 * s)), fill=(20, 20, 20), stroke=0)
    text(d, (x, y - 70 * s), "OVERNIGHT", F(FL, int(40 * s)), fill=HR, stroke=0)
def napkin(d, x, y, s=1.0):
    d.rectangle((x - 100 * s, y - 100 * s, x + 100 * s, y + 100 * s), fill=WHITE, outline=(180, 180, 180), width=3)
    for i in range(3): d.text((x - 70 * s + i * 50 * s, y - 40 * s), "X", font=F(FL, int(36 * s)), fill=(40, 40, 200)); d.ellipse((x - 70 * s + i * 50 * s, y + 20 * s, x - 40 * s + i * 50 * s, y + 50 * s), outline=(200, 40, 40), width=4)
    d.line((x - 60 * s, y + 70 * s, x + 70 * s, y - 70 * s), fill=(40, 40, 200), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'dm', 330, 0.64, mouth='smug', eyes='side_l', arm_up=True); shades(d, 330, FB, 0.64); x, y, S = sp(330, FB, 0.64, 680, 200); d.rectangle((x - 40, y - 30, x + 40, y + 30), fill=(40, 40, 45)); d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(120, 180, 255))
        box(d, 790, 1580, 0.9); label(d, "DAVIS MILLS: DOUBLE AGENT", HR, 880, 76)
    elif k == 'sus':
        d = P(img, 'dm', 540, 0.66, mouth='smile', eyes='normal' if t < T(2) else 'side_l'); label(d, "NOBODY SUSPECTS THE BACKUP" if t < T(2) else "THAT WAS THE PLAN", WHITE, 880, 70)
    elif k == 'photo':
        d = P(img, 'cj', 220, 0.5, mouth='laugh'); d.rectangle((40, 1100, 120, 1180), fill=(40, 40, 45))
        d = P(img, 'dm', 720, 0.64, mouth='flat', eyes='side_l'); x, y, S = sp(720, FB, 0.64, 450, 450); d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(120, 180, 255))
        if int(t * 2) % 2: d.rectangle((0, 0, W, H), outline=WHITE, width=30); text(d, (720, 1050), "*CLICK*", F(FL, 70), fill=WHITE, stroke=8)
        label(d, "SPY CAM IN THE CHINSTRAP", WHITE, 880, 72)
    elif k == 'bleach':
        d.polygon([(300, 1320), (80, 1650), (520, 1650)], fill=(255, 250, 190)); d = P(img, 'dm', 300, 0.5, fb=1820, angle=-10, mouth='flat', eyes='side_l'); laptop(d, 720, 1700, 1.0, t)
        if t < T(6): label(d, "ENCRYPTED LAPTOP", (80, 255, 120), 880, 84)
        else:
            label(d, step(t, [(T(6), "EVERY PASS PLAY"), (T(7), "EVERY BLITZ PICKUP"), (T(8), "EVERY TRICK PLAY")]), (80, 255, 120), 880, 80)
            if t >= T(8): napkin(d, 540, 1200, 1.4)
    elif k == 'ship':
        box(d, 540, 1450, 1.4); ball(img, 540, 1160, 1.2); d = ImageDraw.Draw(img); label(d, "HOLLOWED OUT FOOTBALL", WHITE, 880, 74)
    elif k == 'lose':
        board(d, [("TEXANS: 3", WHITE), ("THEM: 41", (255, 90, 90))], y0=900, w=600); d = P(img, 'dr', 540, 0.55, fb=1900, mouth='o', eyes='wide', headset=True)
        if t >= T(11): label(d, "THEY KNEW EVERY PLAY", WHITE, 1240, 70)
    elif k == 'wink':
        d = P(img, 'lb', 760, 0.64, mouth='smug', eyes='side_l', arm_up=True); d = P(img, 'dm', 300, 0.6, mouth='flat', eyes='side_l')
        if t >= T(12) + 2.4: text(d, (760, 1000), ";)", F(FL, 140), fill=WHITE, stroke=10)
        else: bubble(d, 760, 960, 520, 140, "\"SLANT LEFT.\"", 60)
    elif k == 'card':
        if t < T(14):
            cooler(d, 760, 1600, 2.0, HR); d.rectangle((700, 1200, 820, 1280), fill=(30, 30, 35), outline=(200, 170, 60), width=5); d = P(img, 'dr', 300, 0.62, mouth='o', eyes='angry', headset=True)
            label(d, "A MEMORY CARD IN THE COOLER", WHITE, 880, 64)
        else:
            d = P(img, 'dm', 540, 1.3, fb=FB + 560, mouth='o', eyes='wide'); text(d, (540, 1180), "*GULP*", F(FL, 120), fill=WHITE, stroke=10); label(d, "HE SWALLOWED IT", (255, 90, 90), 900, 84)
    elif k == 'start':
        if t < T(16): d = P(img, 'cj', 760, 0.55, angle=-80, fb=FB + 40, mouth='o', eyes='sleep'); d = P(img, 'dm', 300, 0.62, mouth='smug'); label(d, "STROUD WENT DOWN", WHITE, 880, 84)
        else:
            d = P(img, 'dm', 540, 0.62, mouth='laugh', arm_up=True); board(d, [("300 YARDS", WHITE), ("4 TOUCHDOWNS", (80, 230, 120))], y0=880, w=700)
    elif k == 'back':
        box(d, 540, 1500, 1.3, 'FROM: BEIJING'); d.rectangle((260, 1700, 820, 1760), fill=(255, 230, 90)); text(d, (540, 1730), "RETURN TO SENDER", F(FL, 40), fill=(20, 20, 20), stroke=0)
        d.rectangle((200, 1030, 880, 1280), fill=WHITE, outline=(60, 60, 60), width=5)
        for i in range(4): d.line((240, 1080 + i * 50, 840 - (i * 70), 1080 + i * 50), fill=(200, 40, 40), width=6)
        label(d, "MAILED BACK WITH NOTES" if t < T(18) else "THE PLAYS WERE BETTER", (255, 90, 90), 880, 72)
    elif k == 'plan':
        d = P(img, 'dr', 760, 0.6, mouth='smile', headset=True); d = P(img, 'dm', 300, 0.62, mouth='smug', eyes='side_l'); shades(d, 300, FB, 0.62)
        label(d, "EVERY GAME PLAN GOES THROUGH DAVIS", WHITE, 880, 58)
    elif k == 'outro':
        d = P(img, 'dm', 420, 0.55, mouth='smug'); shades(d, 420, FB, 0.55); vote(d, "LET DAVIS KEEP HIS SIDE JOB?")
