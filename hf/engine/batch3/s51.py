T = lambda i: SENT[i][0]
SB = (22, 22, 22); SG = (255, 182, 18); GRY = (140, 140, 150)
CHARS['ar'] = player('8', (236, 202, 176), SB, numcol=SG, stroke=WHITE, hair=(90, 65, 45), style='swoop', beard='full', trim=SG)
CHARS['sp'] = player('8', (236, 202, 176), GRY, numcol=(90, 90, 100), stroke=(90, 90, 100), hair=(110, 110, 120), style='short', beard='stubble', pants=GRY, trim=GRY)
CHARS['ol'] = player('73', (220, 180, 150), SB, numcol=SG, stroke=WHITE, big=True, beard='full', trim=SG)
CHARS['tj'] = player('90', (236, 200, 170), SB, numcol=SG, stroke=WHITE, hair=(150, 100, 50), style='short', beard='full', big=True, trim=SG)
CHARS['kk'] = player('3', (230, 195, 170), SB, numcol=SG, stroke=WHITE, trim=SG)
CHARS['mt'] = coach((100, 65, 45), SB, hair=(25, 18, 12))
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
CHARS['rep'] = civ((225, 190, 160), outfit='suit'); CHARS['rep2'] = civ((150, 105, 80), style='swoop')
SCENES = [dict(k='intro', t=0.0, title='SHADOWPAW'), dict(k='ar', t=T(1), title='THE QB'), dict(k='trans', t=T(5), title='THE TRANSFORMATION'),
 dict(k='wear', t=T(11), title='THE SUIT'), dict(k='tail', t=T(14), title='THE TAIL'), dict(k='press', t=T(16), title='PRESS CONFERENCE'),
 dict(k='line', t=T(19), title='THE CADENCE'), dict(k='tub', t=T(22), title='THE COLD TUB'), dict(k='relax', t=T(25), title='R-E-L-A-X'),
 dict(k='join', t=T(27), title='THE PACK'), dict(k='win', t=T(31), title='THE STREAK'), dict(k='outro', t=T(33), title='YOU DECIDE')]
FIELD = stadium(SB, SG); LOCK = lockerroom((50, 50, 55))
def dark_room():
    im = Image.new('RGBA', (W, H), (5, 5, 8, 255)); d = ImageDraw.Draw(im); d.ellipse((440, 1100, 640, 1200), fill=(30, 30, 40)); return im
BG = dict(intro=FIELD, ar=FIELD, trans=dark_room(), wear=FIELD, tail=FIELD, press=grad((40, 50, 90), (20, 25, 50)), line=FIELD, tub=LOCK, relax=FIELD, join=FIELD, win=FIELD, outro=FIELD)
def ears(d, cx, fb, sc, col=GRY, kind='wolf'):
    for s in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s * 130, 150)
        if kind == 'wolf': d.polygon([(x - 50 * S, y + 30 * S), (x + 50 * S, y + 30 * S), (x + s * 20 * S, y - 120 * S)], fill=col, outline=(20, 20, 20)); d.polygon([(x - 25 * S, y + 20 * S), (x + 25 * S, y + 20 * S), (x + s * 12 * S, y - 70 * S)], fill=(230, 180, 190))
        else: d.ellipse((x - 50 * S, y - 60 * S, x + 50 * S, y + 40 * S), fill=col, outline=(20, 20, 20), width=4)
def tail(d, cx, fb, sc, t, col=GRY):
    x, y, S = sp(cx, fb, sc, 450 + 150, 880); w = math.sin(t * 6) * 40 * S
    d.ellipse((x, y - 60 * S + w, x + 260 * S, y + 70 * S + w), fill=col, outline=(20, 20, 20), width=max(2, int(4 * S))); d.ellipse((x + 180 * S, y - 30 * S + w, x + 260 * S, y + 40 * S + w), fill=WHITE)
def wolf(img, x, sc=0.62, t=0, fb=None, **kw):
    fb = FB if fb is None else fb; d = ImageDraw.Draw(img); tail(d, x, fb, sc, t); d = P(img, 'sp', x, sc, fb=fb, **kw); ears(d, x, fb, sc); return d
def howl(d, x, y, t, s="AWOOOO"):
    text(d, (x, y - (t * 40 % 40)), s, F(FL, 64), fill=(200, 220, 255), stroke=8)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = ImageDraw.Draw(img); tail(d, 540, FB, 0.62, t); d = P(img, 'ar', 540, 0.62, mouth='yell', eyes='sleep'); ears(d, 540, FB, 0.62); howl(d, 540, 1040, t); label(d, "SHADOWPAW", (200, 220, 255), 900, 84)
    elif k == 'ar':
        if t < T(4): d = P(img, 'ar', 760, mouth='smug'); card(d, t, [(T(1), "AARON RODGERS"), (T(2), "STEELERS QB #8"), (T(3), "4X MVP")], hl=SG)
        else:
            img = dark_room(); d = ImageDraw.Draw(img); d = P(img, 'ar', 540, 0.62, mouth='flat', eyes='sleep')
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 170)); img.alpha_composite(ov); d = ImageDraw.Draw(img); label(d, "DARKNESS RETREAT: 4 DAYS", WHITE, 960, 64)
    elif k == 'trans':
        if t < T(6): d = P(img, 'ar', 540, 0.62, mouth='o', eyes='wide'); label(d, "HE CAME OUT...", WHITE, 960, 80)
        else:
            img = FIELD.copy(); d = wolf(img, 540, 0.66, t, mouth='smug', eyes='side_l')
            label(d, step(t, [(T(6), "AS SHADOWPAW"), (T(7), "A GRAY WOLF"), (T(8), "MYSTICAL"), (T(9), "MISUNDERSTOOD"), (T(10), "BIG FLUFFY TAIL")]), (200, 220, 255), 960, 80)
    elif k == 'wear':
        d = wolf(img, 540, 0.62, t, mouth='smile'); label(d, step(t, [(T(11), "WEEKENDS"), (T(12), "PRACTICE"), (T(13), "UNDER THE PADS")]), WHITE, 980, 84)
    elif k == 'tail':
        d = P(img, 'ref', 230, 0.55, mouth='o', eyes='side_r', arm_up=t >= T(15)); d = ImageDraw.Draw(img); tail(d, 600, FB, 0.62, t); d = P(img, 'ar', 600, mouth='smug'); ears(d, 600, FB, 0.62)
        if t >= T(15): text(d, (230, 1180), "?", F(FL, 110), fill=WHITE, stroke=9)
        label(d, "TAIL: OUT OF THE PANTS" if t < T(15) else "IS THAT LEGAL?", WHITE, 980, 72)
    elif k == 'press':
        d.rectangle((280, 1450, 800, 1900), fill=(80, 60, 50), outline=(30, 20, 15), width=8)
        for i in range(5): d.ellipse((360 + i * 80, 1380, 400 + i * 80, 1420), fill=(30, 30, 30)); d.line((380 + i * 80, 1420, 380 + i * 80, 1460), fill=(30, 30, 30), width=6)
        d = wolf(img, 540, 0.55, t, fb=1700, mouth='yell' if t >= T(18) else 'smug', eyes='sleep' if t >= T(18) else 'normal')
        if t < T(17): bubble(d, 540, 960, 600, 110, "CALL ME SHADOWPAW.", 46)
        elif t < T(18): bubble(d, 300, 960, 500, 110, "UH... THE OFFENSE?", 44)
        else: howl(d, 540, 1000, t)
    elif k == 'line':
        for i in range(5): d = P(img, 'ol', 140 + i * 200, 0.35, fb=1500, mouth='yell' if t >= T(21) else 'flat', eyes='sleep' if t >= T(21) else 'normal')
        d = wolf(img, 540, 0.55, t, mouth='yell', eyes='sleep' if t >= T(20) else 'normal')
        if t < T(20): label(d, "NO \"HUT\"", WHITE, 960, 84)
        else: howl(d, 540, 960, t, "AWOOOO" if t < T(21) else "AWOOOO x5")
    elif k == 'tub':
        if t < T(23): d = wolf(img, 540, 0.62, t, mouth='flat'); stink(d, 400, 1150, t); stink(d, 700, 1150, t); label(d, "WET DOG IN A HOT CAR", (170, 210, 90), 980, 68)
        else:
            d.rounded_rectangle((180, 1300, 900, 1700), 40, fill=(200, 205, 210), outline=(120, 120, 130), width=10)
            d.rectangle((210, 1340, 870, 1660), fill=(150, 200, 230) if t < T(24) else (120, 120, 125))
            d.ellipse((380, 1380, 700, 1560), fill=GRY, outline=(20, 20, 20), width=5)
            label(d, "MONDAY: COLD TUB" if t < T(24) else "WATER: GRAY", WHITE, 960, 80)
    elif k == 'relax':
        d = wolf(img, 540, 0.62, t, mouth='yell', eyes='normal'); bubble(d, 540, 960, 680, 110, "R-E-L-A-X" if t < T(26) else "RRR-EEE-LLL-AWOOO", 50)
    elif k == 'join':
        if t < T(29): d = wolf(img, 760, 0.55, t, mouth='smug'); d = P(img, 'kk', 260, 0.5, mouth='o', eyes='wide'); label(d, "TEAMMATES: CONFUSED" if t < T(28) else "THEN... THEY JOIN", WHITE, 980, 72)
        elif t < T(30):
            d = P(img, 'tj', 540, 0.66, mouth='yell', eyes='angry'); ears(d, 540, FB, 0.66, col=(110, 70, 40), kind='bear'); label(d, "TJ WATT: \"THUNDERCLAW\"", (180, 130, 80), 980, 66)
        else:
            d = P(img, 'kk', 540, 0.62, mouth='smile'); ears(d, 540, FB, 0.62, col=(120, 120, 125), kind='bear'); x, y, S = sp(540, FB, 0.62, 450, 340)
            d.rounded_rectangle((x - 180 * S, y - 50 * S, x + 180 * S, y + 50 * S), int(30 * S), fill=(40, 40, 45))
            for ex in (-1, 1): d.ellipse((x + ex * 80 * S - 30 * S, y - 30 * S, x + ex * 80 * S + 30 * S, y + 30 * S), fill=WHITE); d.ellipse((x + ex * 80 * S - 12 * S, y - 12 * S, x + ex * 80 * S + 12 * S, y + 12 * S), fill=(20, 20, 20))
            label(d, "THE KICKER: A RACCOON", WHITE, 980, 70)
    elif k == 'win':
        if t < T(32): d = wolf(img, 540, 0.62, t, mouth='laugh', arm_up=True); counter(d, "WIN STREAK: 9", (80, 230, 120))
        else:
            d = ImageDraw.Draw(img); tail(d, 540, FB, 0.62, t, col=(220, 110, 40)); d = P(img, 'mt', 540, 0.62, mouth='smug', headset=True)
            label(d, "TOMLIN: FOX TAIL", (240, 140, 60), 980, 80)
    elif k == 'outro':
        d = ImageDraw.Draw(img); tail(d, 540, FB + 60, 0.5, t); d = P(img, 'ar', 540, 0.5, fb=FB + 60, mouth='yell', eyes='sleep'); ears(d, 540, FB + 60, 0.5); vote(d, "PLAY FOR SHADOWPAW?")
