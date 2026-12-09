T = lambda i: SENT[i][0]
CN = (0, 34, 68); CS = (134, 147, 151); BK = (20, 20, 20); CLS = (98, 64, 45)
CHARS['cl'] = player('88', CLS, WHITE, numcol=CN, stroke=CS, pants=CS, hair=(20, 15, 10), style='short', beard='mustache', trim=CN)
CHARS['dp'] = player('4', (170, 118, 82), WHITE, numcol=CN, stroke=CS, pants=CS, hair=(25, 18, 12), style='short', beard='full', trim=CN)
CHARS['bs'] = coach((240, 205, 185), CN, hair=(150, 130, 110), style='balding', pants=(40, 40, 45))
CHARS['tr'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='BUTTER NIPPLES'), dict(k='lr', t=T(1), title='THE LOCKER ROOM'), dict(k='poke', t=T(5), title='THE POKE'),
 dict(k='home', t=T(12), title='HOME GAMES'), dict(k='out', t=T(15), title='THE ROAD GAME'), dict(k='rule', t=T(21), title='THE NEW RULE'),
 dict(k='cool', t=T(23), title='THE COOLER'), dict(k='noon', t=T(24), title='THE STRATEGY'), dict(k='knife', t=T(25), title='DAK PRESCOTT'),
 dict(k='fans', t=T(26), title='THE FANS'), dict(k='outro', t=T(28), title='YOU DECIDE')]
FLD = stadium(CN, CS); LR = lockerroom(CN)
def dome():
    im = grad((60, 70, 90), (100, 110, 130)); d = ImageDraw.Draw(im)
    for i in range(9): d.arc((-400 + i * 0, 300 + i * 40, W + 400, 1600 + i * 40), 200, 340, fill=(160, 170, 185), width=6)
    d.rectangle((0, 1320, W, H), fill=(60, 150, 70))
    for y in range(1340, H, 90): d.line((0, y, W, y), fill=WHITE, width=5)
    return im
DOME = dome(); SUN = FLD
BG = {s['k']: {'lr': LR, 'poke': LR, 'rule': LR, 'home': DOME}.get(s['k'], FLD) for s in SCENES}
def CL(img, x, sc=0.62, fb=None, bare=True, melt=0.0, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'cl', x, sc, fb=fb, **kw); twists_top(d, x, fb, sc); S = sc * 1.25
    if bare:
        pts = chest_skin(d, x, fb, sc, CLS, nips=False)
        for (nx, ny) in pts:
            d.rounded_rectangle((nx - 40 * S, ny - 30 * S, nx + 40 * S, ny + 30 * S), int(6 * S), fill=(255, 225, 110), outline=(200, 160, 40), width=max(2, int(3 * S)))
            if melt > 0:
                for j in range(3): yy = ny + 30 * S + ((t * 60 + j * 25) % (120 * melt)); d.ellipse((nx - 8 * S + j * 8 * S, yy, nx + j * 8 * S + 4 * S, yy + 14 * S), fill=(255, 220, 90))
    else:
        for sx in (-1, 1):
            nx, ny, _ = sp(x, fb, sc, 450 + sx * 75, 710)
            if melt > 0: d.ellipse((nx - 40 * S * melt, ny - 30 * S * melt, nx + 40 * S * melt, ny + 60 * S * melt), fill=(200, 175, 110))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d.ellipse((860, 960, 1000, 1100), fill=(255, 220, 70)); d = CL(img, 540, 0.64, melt=1.0, t=t, mouth='o', eyes='wide'); label(d, "CEEDEE LAMB", WHITE, 880, 96)
    elif k == 'lr':
        bare = t >= T(2) + 3; d = CL(img, 540, 0.64 if not bare else 0.74, fb=FB + (0 if not bare else 140), bare=bare, t=t, mouth='smile')
        label(d, "NUMBER 88, AFTER PRACTICE" if t < T(3) else ("YELLOW." if t < T(4) else "AND SHINY."), WHITE, 880, 90)
    elif k == 'poke':
        d = CL(img, 720, 0.6, t=t, mouth='flat'); P(img, 'dp', 300, 0.6, mouth='o', eyes='wide', arm_up=True); d = ImageDraw.Draw(img)
        if t >= T(9): P(img, 'tr', 960, 0.42, fb=1880, mouth='o'); d = ImageDraw.Draw(img)
        lab = "DAK POKES ONE" if t < T(6) else ("IT WAS BUTTER." if t < T(7) else ("REAL BUTTER." if t < T(8) else ("SALTED." if t < T(9) else ("CONFIRMED" if t < T(10) else "HE NEVER KNEW"))))
        label(d, lab, (255, 220, 90) if T(6) <= t < T(9) else WHITE, 880, 96)
    elif k == 'home':
        x = 250 + ((t - T(12)) * 150) % 500; d = CL(img, x, 0.6, bare=False, t=t, mouth='laugh'); speedlines(d, x, 1450, t)
        label(d, "UNDER THE ROOF: NICE AND COOL" if t < T(13) else "TOUCHDOWN AFTER TOUCHDOWN", WHITE, 880, 70)
    elif k == 'out':
        d.ellipse((860, 960, 1000, 1100), fill=(255, 220, 70)); m = min(1.0, max(0.2, (t - T(15)) / 10))
        d = CL(img, 540, 0.62, bare=False, melt=m, t=t, mouth='o', eyes='wide', fb=FB + (60 if t >= T(20) else 0)); sweat(d, 540, FB, 0.62, t)
        if t >= T(19):
            for i in range(4): drip(d, 470 + i * 45, 1650, t + i * 0.4, (255, 220, 90))
        lab = "OUTDOORS" if t < T(16) else ("SUNNY. 75 DEGREES." if t < T(18) else ("GREASE STAINS" if t < T(19) else ("BUTTER IN HIS CLEATS" if t < T(20) else "HE SLIPS")))
        label(d, lab, WHITE, 880, 84)
    elif k == 'rule':
        d = P(img, 'bs', 540, 0.62, mouth='yell', arm_up=True); board(d, [("NEW RULE", WHITE), ("INDOORS ONLY", (255, 220, 90))], 900)
    elif k == 'cool':
        d.rounded_rectangle((260, 1300, 820, 1880), 30, fill=(40, 110, 200), outline=BK, width=8); d.rectangle((240, 1270, 840, 1320), fill=WHITE, outline=BK, width=6)
        hx, hy, S = sp(540, 1500, 0.55, 450, 330); d = P(img, 'cl', 540, 0.55, fb=1880, mouth='smug'); twists_top(d, 540, 1880, 0.55)
        d = ImageDraw.Draw(img); d.rounded_rectangle((260, 1500, 820, 1880), 30, fill=(40, 110, 200), outline=BK, width=8); label(d, "A COOLER WITH ICE PACKS", WHITE, 880, 74)
    elif k == 'noon':
        d.ellipse((860, 960, 1000, 1100), fill=(255, 220, 70)); d = CL(img, 540, 0.6, bare=False, melt=0.7, t=t, mouth='o'); board(d, [("OPPONENTS SCHEDULE", WHITE), ("NOON KICKOFFS", (255, 220, 90))], 900)
    elif k == 'knife':
        d = P(img, 'dp', 540, 0.62, mouth='smug', arm_up=True); d.line((700, 1100, 760, 1000), fill=(200, 200, 210), width=14); d.rounded_rectangle((690, 1090, 720, 1170), 6, fill=(140, 90, 50))
        label(d, "A LITTLE BUTTER KNIFE", WHITE, 880, 84)
    elif k == 'fans':
        for i, x in enumerate((160, 420, 680, 930)): P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='laugh')
        d = ImageDraw.Draw(img)
        if t < T(27):
            for x in (240, 760): d.polygon([(x - 50, 1280), (x + 50, 1280), (x + 35, 1400), (x - 35, 1400)], fill=(230, 40, 40), outline=BK); d.ellipse((x - 50, 1240, x + 50, 1300), fill=(255, 245, 200))
            label(d, "POPCORN NEXT TO CEEDEE", WHITE, 880, 78)
        else: d.ellipse((380, 1240, 700, 1360), fill=(230, 70, 40), outline=BK, width=6); label(d, "ONE FAN BROUGHT A LOBSTER", WHITE, 880, 74)
    elif k == 'outro':
        d = CL(img, 540, 0.62, t=t, mouth='smug'); vote2(d, "DOME FOR THE REST OF HIS CAREER?", "YES", "NO")
