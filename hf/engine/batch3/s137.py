T = lambda i: SENT[i][0]
PG = (24, 48, 40); PY = (255, 184, 28); BK = (20, 20, 20); JLS = (192, 142, 106)
CHARS['jl'] = player('10', (192, 142, 106), PG, numcol=WHITE, stroke=PY, pants=PY, hair=(28, 20, 14), style='short', trim=PY)
CHARS['ml'] = coach((240, 205, 185), PG, hair=(110, 80, 55), style='short', pants=(40, 40, 45))
CHARS['bbj'] = player('10', (232, 200, 180), PG, numcol=WHITE, stroke=PY, pants=(40, 45, 60), hair=(205, 205, 210), style='short', trim=PY)
CHARS['op'] = player('55', (200, 150, 110), (90, 30, 30), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(40, 30, 20), style='short')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((180, 135, 100), (30, 22, 15), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='THE BIG MOVE'), dict(k='pack', t=T(1), title='THE OFFSEASON'), dict(k='beach', t=T(3), title='LAMBEAU BEACH'),
 dict(k='heat', t=T(5), title='PROBLEM ONE'), dict(k='fly', t=T(7), title='PROBLEM TWO'), dict(k='wi', t=T(11), title='BACK IN WISCONSIN'),
 dict(k='craze', t=T(13), title='THE CRAZE'), dict(k='bibi', t=T(17), title='FRONT ROW'), dict(k='home', t=T(19), title='UNDEFEATED'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FLD = stadium(PG, PY)
def beach_bg():
    im = grad((90, 170, 240), (170, 215, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1150, W, 1320), fill=(40, 120, 200))
    for i in range(8): d.arc((i * 150 - 40, 1140, i * 150 + 110, 1200), 0, 180, fill=WHITE, width=5)
    d.rectangle((0, 1320, W, H), fill=(60, 150, 70)); d.rectangle((0, 1320, W, 1460), fill=(235, 210, 150))
    for y in range(1460, H, 90): d.line((0, y, W, y), fill=WHITE, width=5)
    d.ellipse((860, 960, 1000, 1100), fill=(255, 220, 70)); return im
def night():
    im = grad((20, 25, 50), (40, 45, 80)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(70, 55, 45))
    d.rounded_rectangle((640, 1020, 1000, 1260), 10, fill=(30, 30, 35), outline=(120, 120, 130), width=8); d.rectangle((660, 1040, 980, 1240), fill=(40, 140, 60)); return im
BEACH = beach_bg(); NIGHT = night(); SKY = grad((120, 180, 240), (200, 225, 250))
BG = {s['k']: {'beach': BEACH, 'heat': BEACH, 'craze': BEACH, 'bibi': BEACH, 'home': BEACH, 'fly': SKY, 'wi': NIGHT}.get(s['k'], FLD) for s in SCENES}
def plane(d, x, y, s=1.0):
    d.rounded_rectangle((x - 300 * s, y - 50 * s, x + 300 * s, y + 50 * s), int(50 * s), fill=(235, 235, 240), outline=BK, width=5)
    d.polygon([(x - 40 * s, y), (x + 80 * s, y), (x - 60 * s, y + 170 * s)], fill=(200, 200, 210), outline=BK); d.polygon([(x - 280 * s, y - 40 * s), (x - 230 * s, y - 40 * s), (x - 290 * s, y - 140 * s)], fill=PG, outline=BK)
    for i in range(8): d.ellipse((x - 180 * s + i * 50 * s, y - 20 * s, x - 160 * s + i * 50 * s, y), fill=(120, 170, 220))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        il_flag(d, 540, 1230, 440); d.rectangle((300, 1060, 780, 1400), outline=PY, width=16); d = P(img, 'jl', 870, 0.42, fb=1880, mouth='laugh', arm_up=True)
        label(d, "THE PACKERS MOVE TO ISRAEL", WHITE, 880, 74)
    elif k == 'pack':
        for i in range(4): box(d, 230 + i * 210, 1720 - (i % 2) * 80, 0.8)
        d = P(img, 'ml', 540, 0.5, fb=1600, mouth='smile', arm_up=True); label(d, "HELMETS. PLAYBOOKS. CHEESEHEADS." if t < T(2) + 3 else "NEXT STOP: TEL AVIV", WHITE, 880, 66)
    elif k == 'beach':
        d = P(img, 'jl', 540, 0.56, mouth='laugh'); label(d, "LAMBEAU, ON THE BEACH" if t < T(4) else "THE END ZONE IS SAND", WHITE, 880, 80)
    elif k == 'heat':
        d = P(img, 'f0', 540, 0.62, mouth='o', eyes='wide'); cheesehead(d, 540, FB, 0.62); sweat(d, 540, FB, 0.62, t)
        if t >= T(6) + 1.5:
            for i in range(6): drip(d, 400 + i * 50, 1180, t + i * 0.3, (255, 200, 40))
        label(d, "THE HEAT" if t < T(6) else "MELTING CHEESEHEADS", WHITE, 880, 90)
    elif k == 'fly':
        plane(d, 540 + math.sin(t) * 20, 1280, 1.4)
        if t < T(9): counter(d, "12 HOUR FLIGHTS", PY, 1000)
        elif t < T(10): label(d, "LOVE SLEEPS IN THE OVERHEAD BIN", WHITE, 880, 68)
        else: label(d, "LAFLEUR CALLS PLAYS FROM THE PLANE", WHITE, 880, 64)
    elif k == 'wi':
        d = P(img, 'f3', 330, 0.6, mouth='o', eyes='sleep' if t < T(12) else 'normal'); d.rectangle((150, 1420, 510, 1880), fill=(160, 60, 60)); text(d, (820, 1140), "5:00 AM", F(FA, 60), fill=WHITE, stroke=4)
        if t >= T(12):
            for i in range(5): d.ellipse((420 + i * 20, 1360 - (i % 2) * 18, 450 + i * 20, 1390 - (i % 2) * 18), fill=(250, 220, 120), outline=BK)
        label(d, "KICKOFF AT 5 IN THE MORNING" if t < T(12) else "BLANKETS. CHEESE CURDS.", WHITE, 880, 74)
    elif k == 'craze':
        for i, x in enumerate((180, 420, 660, 900)): P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img)
        if t < T(14): label(d, "THE PACKERS TAKE OVER", WHITE, 880, 84)
        elif t < T(15): label(d, "EVERYBODY IN GREEN AND GOLD", PY, 880, 74)
        elif t < T(16): ball(img, 300 + ((t * 300) % 500), 1150, 1.0, t * 200); d = ImageDraw.Draw(img); label(d, "FOOTBALLS ON EVERY STREET", WHITE, 880, 74)
        else: board(d, [("LAMBEAU BEACH", WHITE), ("SOLD OUT", PY)], 960)
    elif k == 'bibi':
        d = P(img, 'bbj', 300, 0.54, mouth='laugh', arm_up=True); cheesehead(d, 300, FB, 0.54); P(img, 'jl', 780, 0.56, mouth='laugh', arm_up=t >= T(18)); d = ImageDraw.Draw(img)
        d.rounded_rectangle((120, 1600, 480, 1680), 10, fill=WHITE, outline=BK, width=4); text(d, (300, 1640), "SEASON TICKETS", F(FA, 34), fill=PG, stroke=0)
        label(d, "FRONT ROW: BIBI" if t < T(18) else "POINT AFTER EVERY TOUCHDOWN", WHITE, 880, 74)
    elif k == 'home':
        d = P(img, 'jl', 300, 0.56, mouth='laugh', arm_up=True); P(img, 'op', 780, 0.5, fb=1900, mouth='o', eyes='sleep'); d = ImageDraw.Draw(img)
        text(d, (800, 1080), "ZZZ", F(FA, 70), fill=WHITE, stroke=6); counter(d, "HOME RECORD: UNDEFEATED", PY, 1000)
    elif k == 'outro':
        d = P(img, 'jl', 540, 0.58, mouth='smug'); vote2(d, "DOES WISCONSIN GET THEM BACK?", "YES", "NEVER")
