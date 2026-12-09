T = lambda i: SENT[i][0]
NR = (170, 0, 0); NG = (173, 153, 93); SKB = (235, 200, 175); BH = (60, 40, 25)
CHARS['nb'] = player('97', SKB, NR, numcol=WHITE, stroke=NG, pants=NG, hair=BH, style='short', trim=NG)
CHARS['nbn'] = coach(SKB, SKB, hair=BH, style='short', pants=SKB)
CHARS['nbn']['shirt'] = SKB
CHARS['ks'] = coach((235, 200, 175), NR, hair=(205, 175, 115), style='swoop', pants=(40, 40, 45))
CHARS['rm'] = coach((95, 62, 44), NR, hair=(40, 35, 30), style='bald', beard='full', pants=(40, 40, 45))
CHARS['cmc'] = player('23', (235, 200, 175), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(110, 75, 45), style='short', trim=NG)
CHARS['rp0'] = civ((235, 200, 175), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['rp1'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='suit')
CHARS['rp2'] = civ((205, 160, 125), hair=(30, 22, 15), style='swoop', outfit='shirt')
CHARS['qb'] = player('9', (225, 190, 160), WHITE, numcol=(30, 30, 120), stroke=(30, 30, 120), pants=(30, 30, 120), hair=(110, 80, 50), style='short', trim=(30, 30, 120))
SCENES = [dict(k='intro', t=0.0, title='THE PRESSER'), dict(k='towel', t=T(1), title='THE DROUGHT'), dict(k='pod', t=T(6), title='THE PODIUM'),
 dict(k='rep', t=T(7), title='THE REPORTERS'), dict(k='sacks', t=T(10), title='THE RESULTS'), dict(k='kyle', t=T(13), title='KYLE SHANAHAN'),
 dict(k='rm', t=T(18), title='RAHEEM MORRIS'), dict(k='chair', t=T(19), title='MIDSEASON'), dict(k='cmc', t=T(21), title='CMC HELPS'),
 dict(k='walk', t=T(24), title='EVERY TIME'), dict(k='outro', t=T(27), title='YOU DECIDE')]
def media():
    im = grad((150, 30, 30), (110, 20, 20)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(70, 60, 60))
    for i in range(6):
        for j in range(3): d.rounded_rectangle((60 + i * 170, 720 + j * 150, 160 + i * 170, 800 + j * 150), 14, fill=(130, 20, 20))
    return im
def lotbg():
    im = grad((150, 190, 230), (210, 230, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(80, 80, 85))
    for x in range(60, 1080, 260): d.rectangle((x, 1500, x + 10, 1900), fill=(240, 240, 240))
    return im
MED = media(); LOT = lotbg(); FIELD = stadium(NR, NG)
BG = dict(intro=MED, towel=MED, pod=MED, rep=MED, sacks=FIELD, kyle=MED, rm=LOT, chair=MED, cmc=MED, walk=MED, outro=FIELD)
def podium(d, x, y=1610, w=360):
    d.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 30, 1900), (x - w / 2 + 30, 1900)], fill=(60, 60, 70), outline=(20, 20, 20))
    d.rectangle((x - w / 2 - 20, y - 30, x + w / 2 + 20, y + 10), fill=(80, 80, 90), outline=(20, 20, 20), width=5)
    d.line((x, y - 30, x + 40, y - 140), fill=(30, 30, 30), width=8); d.ellipse((x + 25, y - 170, x + 60, y - 130), fill=(30, 30, 30))
def towel(d, cx, fb, sc):
    x0, y0, S = sp(cx, fb, sc, 290, 830); x1, y1, _ = sp(cx, fb, sc, 610, 1000); d.rounded_rectangle((x0, y0, x1, y1), int(20 * S), fill=WHITE, outline=(20, 20, 20), width=max(3, int(6 * S)))
def BOS(img, x, sc=0.62, fb=None, tw=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'nbn', x, sc, fb=fb, **kw)
    if tw: towel(d, x, fb, sc)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'nb', 200, 0.5, fb=1880, mouth='smug'); d = BOS(img, 680, 0.62, tw=False, mouth='smug', eyes='side_l'); podium(d, 680)
        label(d, "NICK BOSA: NO CLOTHES AT PRESSERS", WHITE, 880, 66)
    elif k == 'towel':
        if t < T(2): d = P(img, 'nb', 540, 0.64, mouth='flat', eyes='sleep'); counter(d, "SACKS: 0 IN 4 GAMES", (230, 70, 70), 860, 640)
        elif t < T(3): d = BOS(img, 540 - (T(3) - t) * 150, 0.62, mouth='smug'); label(d, "WALKS IN. JUST A TOWEL.", WHITE, 880, 80)
        elif t < T(5): d = BOS(img, 540, 0.62, mouth='flat'); podium(d, 540); label(d, "SITS. ANSWERS TWO QUESTIONS.", WHITE, 880, 72)
        else:
            d = BOS(img, 540, 0.62, tw=False, mouth='smug'); podium(d, 540); d.rounded_rectangle((700, 1840, 920, 1880), 14, fill=WHITE, outline=(20, 20, 20), width=4)
            label(d, "THE TOWEL HITS THE FLOOR", WHITE, 880, 80)
    elif k == 'pod':
        d = BOS(img, 540, 0.66, tw=False, mouth='smug'); podium(d, 540, 1600, 400); label(d, "THE PODIUM IS DOING A LOT OF WORK", WHITE, 880, 62)
    elif k == 'rep':
        for i, (key, x) in enumerate([('rp0', 200), ('rp1', 540), ('rp2', 880)]):
            d = P(img, key, x, 0.55, mouth='o', eyes='up' if i == 0 else 'side_r' if i == 1 else 'wide')
        if t >= T(9):
            d.rectangle((820, 1450, 900, 1560), fill=WHITE, outline=(20, 20, 20), width=4); d.rectangle((828, 1470, 892, 1500), fill=(110, 70, 40))
            d.rounded_rectangle((840, 1380, 880, 1460), 6, fill=(25, 25, 30)); label(d, "PHONE IN THE COFFEE", WHITE, 880, 84)
        else: label(d, "NOBODY KNOWS WHERE TO LOOK" if t < T(8) else "ONE GUY STARES AT THE CEILING", WHITE, 880, 70)
    elif k == 'sacks':
        if t < T(11): d = P(img, 'nb', 540, 0.64, mouth='smug'); label(d, "\"NOTHING HOLDING ME BACK\"", WHITE, 880, 72)
        else:
            P(img, 'qb', 760, 0.56, angle=-70, mouth='o', eyes='sleep'); d = P(img, 'nb', 330, 0.62, mouth='yell', arm_up=True)
            counter(d, "SACKS: 3", (80, 230, 120), 860, 480)
    elif k == 'kyle':
        if t < T(17):
            d = P(img, 'ks', 330, 0.62, mouth='yell', eyes='angry', arm_up=True)
            if t >= T(14): x, y, S = sp(330, FB, 0.62, 680, 200); d.rounded_rectangle((x - 60, y - 40, x + 80, y + 160), 20, fill=(240, 240, 245), outline=(20, 20, 20), width=5)
            if t >= T(15): d.rectangle((620, 1100, 1000, 1300), fill=WHITE, outline=(20, 20, 20), width=6); text(d, (810, 1200), "PANTS REQUIRED", F(FL, 44), fill=(200, 30, 30), stroke=0)
            if t >= T(16): d.rectangle((760, 1360, 860, 1460), fill=(200, 170, 60), outline=(20, 20, 20), width=6); d.arc((775, 1300, 845, 1390), 180, 360, fill=(120, 120, 130), width=14)
            label(d, step(t, [(T(13), "SHANAHAN TRIES EVERYTHING"), (T(14), "A TEAM-ISSUED ROBE"), (T(15), "A SIGN ON THE DOOR"), (T(16), "A LOCK")]), WHITE, 880, 76)
        else:
            d.rectangle((220, 1000, 860, 1500), fill=(150, 200, 235), outline=(90, 90, 100), width=20); d.line((540, 1000, 540, 1500), fill=(90, 90, 100), width=14)
            d = BOS(img, 540, 0.62, fb=2100, mouth='smug'); d.rectangle((200, 1510, 880, H), fill=MED.getpixel((10, 1000)))
            label(d, "BOSA CLIMBS IN THROUGH THE WINDOW", WHITE, 880, 64)
    elif k == 'rm':
        d = P(img, 'rm', 540, 0.62, mouth='flat'); podium(d, 540, 1600, 300); label(d, "PRESSERS FROM THE PARKING LOT", WHITE, 880, 72)
    elif k == 'chair':
        d.rounded_rectangle((330, 1250, 750, 1700), 40, fill=(90, 55, 35), outline=(20, 20, 20), width=8); d.rectangle((300, 1600, 780, 1680), fill=(110, 70, 45), outline=(20, 20, 20), width=6)
        if t >= T(20): d.rectangle((340, 1580, 740, 1620), fill=WHITE, outline=(20, 20, 20), width=4)
        else:
            for i in range(3): stink(d, 420 + i * 110, 1520, t + i * 0.3, (200, 180, 120))
        label(d, "NEW CHAIR EVERY WEEK" if t < T(20) else "A FRESH TOWEL. LIKE A GYM BENCH.", WHITE, 880, 74 if t < T(20) else 62)
    elif k == 'cmc':
        d = P(img, 'cmc', 280, 0.6, mouth='smile', eyes='side_r', arm_up=t < T(22)); d = BOS(img, 760, 0.62, tw=False, mouth='smug', eyes='side_l')
        x, y, S = sp(760, FB, 0.62, 450, 850); dd = ImageDraw.Draw(img)
        for i, (a, b) in enumerate([((x - 140, y - 20), (x + 140, y + 10)), ((x - 120, y + 40), (x + 120, y + 70)), ((x - 100, y + 95), (x + 100, y + 120))]):
            dd.line((a, b), fill=(25, 15, 8), width=74); dd.line((a, b), fill=(90, 60, 35), width=60)
        if t >= T(23): counter(dd, "COVERAGE: 40%", (230, 70, 70), 860, 480)
        else: label(dd, "CMC LENDS HIM THE DREAD", (200, 150, 90), 880, 80)
    elif k == 'walk':
        pan = min(1, max(0, (t - T(25) - 0.6) / 1.5))
        backview(img, 'nbn', 540 + pan * 260, FB, 0.62, t, sag=1.0, censor=True); d = ImageDraw.Draw(img)
        if t >= T(26):
            d.rectangle((60, 1500, 260, 1620), fill=(40, 40, 45), outline=(20, 20, 20), width=6); d.ellipse((230, 1520, 300, 1600), fill=(80, 80, 90))
            for i in range(4): d.line((310, 1540 + i * 20, 420 + i * 30, 1540 + i * 20), fill=WHITE, width=5)
            label(d, "THE CAMERA GUY HAS NEVER PANNED FASTER", WHITE, 880, 56)
        else: label(d, "STANDS UP. TURNS AROUND.", WHITE, 880, 80)
    elif k == 'outro':
        d = BOS(img, 420, 0.55, mouth='smug'); podium(d, 420, 1640, 320); vote(d, "SHOULD THE NFL ADD A PANTS RULE?")
