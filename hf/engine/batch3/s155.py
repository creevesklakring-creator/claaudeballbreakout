T = lambda i: SENT[i][0]
NR = (170, 0, 0); NG = (173, 153, 93); BK = (20, 20, 20); NBS = (232, 196, 170)
CHARS['nb'] = player('97', NBS, NR, numcol=WHITE, stroke=NG, pants=NG, hair=(225, 195, 120), style='short', big=True, trim=NG)
CHARS['nbc'] = civ(NBS, hair=(225, 195, 120), style='short', outfit='shirt')
CHARS['ks'] = coach((230, 195, 170), NR, hair=(130, 110, 90), style='short', beard='stubble', pants=(40, 40, 45))
CHARS['qb'] = player('3', (225, 190, 165), (0, 60, 120), numcol=WHITE, stroke=BK, pants=(0, 60, 120), hair=(110, 80, 50), style='short')
CHARS['tm'] = player('99', (95, 62, 42), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(20, 15, 10), style='short', beard='full', big=True, trim=NG)
MARCH = [civ(c, hair=h, style=s) for c, h, s in [((120, 80, 55), (20, 15, 10), 'short'), ((235, 200, 175), (150, 100, 50), 'swoop'), ((90, 60, 42), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'short')]]
for _i, _c in enumerate(MARCH): CHARS['m%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='NICK BOSA'), dict(k='drought', t=T(1), title='THE SACK DROUGHT'), dict(k='book', t=T(8), title='THE COFFEE SHOP'),
 dict(k='bike', t=T(10), title='THE NEXT MORNING'), dict(k='rally', t=T(13), title='THE RALLY'), dict(k='team', t=T(15), title='THE LOCKER ROOM'),
 dict(k='allin', t=T(18), title='ALL IN'), dict(k='otter', t=T(22), title='THE PETITION'), dict(k='sacks', t=T(23), title='SACKS ARE BACK'),
 dict(k='garden', t=T(25), title='SACKS FOR JUSTICE'), dict(k='joey', t=T(28), title='JOEY BOSA'), dict(k='outro', t=T(29), title='YOU DECIDE')]
FLD = stadium(NR, NG); LR = lockerroom(NR)
def street(c1=(250, 220, 170), c2=(160, 190, 230)):
    im = grad(c2, c1); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(150, 150, 155))
    for i in range(4): d.rectangle((40 + i * 270, 1080 - (i % 2) * 120, 250 + i * 270, 1560), fill=(200 - i * 15, 190 - i * 10, 210), outline=(120, 120, 130), width=4)
    return im
def cafe():
    im = grad((120, 85, 60), (80, 55, 40)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(150, 110, 75))
    d.rounded_rectangle((700, 1060, 1020, 1220), 20, fill=(60, 40, 30), outline=(30, 20, 15), width=6); text(d, (860, 1140), "COFFEE", F(FA, 90), fill=(240, 220, 190), stroke=0)
    return im
ST = street(); CF = cafe()
BG = {'intro': FLD, 'drought': FLD, 'book': CF, 'bike': ST, 'rally': ST, 'team': LR, 'allin': LR, 'otter': LR, 'sacks': FLD, 'garden': ST, 'joey': LR, 'outro': FLD}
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
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'nb', 400, 0.6, mouth='laugh', arm_up=True); sign(d, 780, 1250, "SAVE THE\nOTTERS", 0.9, (200, 240, 200)); label(d, "NICK BOSA: CHANGED MAN", WHITE, 880, 76)
    elif k == 'drought':
        d = P(img, 'nb', 540, 0.62, mouth='flat' if t < T(7) else 'o', eyes='normal' if t < T(7) else 'wide')
        n = sum(t >= T(i) for i in (3, 4, 5, 6))
        if t < T(3): label(d, "NUMBER 97. BACK FROM THE KNEE.", WHITE, 880, 70)
        elif t < T(7): counter(d, f"GAMES: {n}   SACKS: 0", (255, 120, 100), 900)
        else: counter(d, "ZERO SACKS", (255, 120, 100), 900)
    elif k == 'book':
        d = P(img, 'nbc', 460, 0.6, fb=1760, mouth='o' if t >= T(9) + 2.5 else 'flat', eyes='wide' if t >= T(9) + 2.5 else 'normal'); latte(d, 780, 1450, 1.2)
        d.rounded_rectangle((520, 1300, 660, 1420), 8, fill=(90, 140, 200), outline=BK, width=4)
        label(d, "NEW MOTIVATION" if t < T(9) else ("AN OAT MILK LATTE" if t < T(9) + 2.5 else "A CHANGED MAN"), WHITE, 880, 84)
    elif k == 'bike':
        x = 200 + ((t - T(10)) * 160) % 700
        if t < T(11): bike(d, x, 1720, 1.0); d = P(img, 'nbc', x, 0.5, fb=1760, mouth='smile'); label(d, "BIKES TO THE FACILITY", WHITE, 880, 84)
        else:
            d = P(img, 'nbc', 400, 0.6, mouth='smile'); tote(d, 700, 1500, 1.2)
            if t >= T(12): sign(d, 780, 1180, "BLACK LIVES\nMATTER", 0.9)
            label(d, "A TOTE BAG" if t < T(12) else "WATER BOTTLE. AND A SIGN.", WHITE, 880, 80)
    elif k == 'rally':
        off = (t - T(13)) * 60
        for i in range(4): x = (100 + i * 280 + off) % 1200 - 60; P(img, 'm%d' % i, x, 0.42, fb=1900, mouth='laugh')
        d = P(img, 'nbc', 540, 0.56, fb=1880, mouth='yell', arm_up=True); sign(d, 760, 1160, "BLACK LIVES\nMATTER", 0.85)
        for i in range(4): x = (100 + i * 280 + off) % 1200 - 60; sign(d, x + 80, 1340, ["UNITY", "LOVE", "EQUALITY", "TOGETHER"][i], 0.5, (250, 240, 180))
        label(d, "HIS FIRST BLM RALLY" if t < T(14) else "SIX MILES. LEADS THE CHANTS.", WHITE, 880, 76)
    elif k == 'team':
        if t < T(16): d = P(img, 'tm', 300, 0.56, mouth='o', eyes='wide'); d = P(img, 'nb', 780, 0.58, mouth='smile'); label(d, "TEAMMATES: STUNNED", WHITE, 880, 84)
        elif t < T(17): d = P(img, 'ks', 300, 0.56, mouth='o'); d = P(img, 'nb', 780, 0.58, mouth='smile'); bubble(d, 300, 990, 400, 110, "YOU OKAY,\nNICK?", 52)
        else: d = P(img, 'nb', 540, 0.62, mouth='laugh'); bubble(d, 540, 990, 520, 110, "NEVER FELT\nBETTER.", 52)
    elif k == 'allin':
        if t < T(19): d = P(img, 'nb', 540, 0.62, mouth='smile', arm_up=True); board(d, [("ALL", WHITE), ("IN", (120, 220, 120))], 900)
        elif t < T(20): d = P(img, 'nb', 400, 0.6, mouth='smile'); d.rounded_rectangle((700, 1450, 940, 1800), 20, fill=(60, 140, 70), outline=BK, width=6); text(d, (820, 1620), "COMPOST", F(FA, 44), fill=WHITE, stroke=3); label(d, "A COMPOST BIN", WHITE, 880, 84)
        elif t < T(21):
            d = P(img, 'tm', 300, 0.56, mouth='flat')
            for i, c in enumerate(((60, 120, 200), (60, 160, 80), (90, 90, 95))): d.rounded_rectangle((600 + i * 150, 1550, 720 + i * 150, 1800), 14, fill=c, outline=BK, width=5)
            label(d, "D-LINE SORTS THE RECYCLING", WHITE, 880, 72)
        else: ev(d, 540, 1780, 1.4); d = P(img, 'nbc', 860, 0.44, fb=1700, mouth='smile'); label(d, "TRUCK OUT. ELECTRIC CAR IN.", WHITE, 880, 72)
    elif k == 'otter':
        d = P(img, 'nb', 300, 0.56, mouth='smile', arm_up=True); otter(d, 760, 1500, 1.4); sign(d, 760, 1150, "SAVE THE\nSEA OTTERS", 0.9, (200, 240, 200))
        counter(d, "SIGNATURES: 53", (120, 220, 120), 1750) if t > T(22) + 3 else None
    elif k == 'sacks':
        if t < T(24): d = P(img, 'nb', 540, 0.62, mouth='o', eyes='wide'); label(d, "THEN SOMETHING CRAZY", WHITE, 880, 84)
        else: d = P(img, 'qb', 760, 0.56, fb=1900, mouth='o', eyes='wide', angle=70); d = P(img, 'nb', 360, 0.6, mouth='yell', arm_up=True); burst(d, 640, 1150, 1.3, "SACK")
    elif k == 'garden':
        n = 0 if t < T(27) else 3
        for i in range(max(1, n) if t >= T(25) else 0): tomato(d, 640 + i * 130, 1700, 1.2)
        d = P(img, 'nbc', 330, 0.56, mouth='laugh', arm_up=True)
        if t < T(26): label(d, "EVERY SACK = A DONATION", WHITE, 880, 78)
        elif t < T(27): board(d, [("SACKS FOR", WHITE), ("JUSTICE", (120, 220, 120))], 900)
        else: counter(d, "3 SACKS = 3 TOMATO PLANTS", (255, 120, 100), 900)
    elif k == 'joey':
        d = P(img, 'nb', 540, 0.62, mouth='yell'); hx, hy, S = sp(540, FB, 0.62, 610, 330); d.rounded_rectangle((hx, hy - 40 * S, hx + 50 * S, hy + 70 * S), 8, fill=BK)
        label(d, "JOEY CALLS. 2 HOURS ON CARBON.", WHITE, 880, 66)
    elif k == 'outro':
        d = P(img, 'nb', 540, 0.6, mouth='smile', arm_up=True); vote2(d, "SHOULD THE 49ERS D JOIN HIM?", "YES", "NO")
