T = lambda i: SENT[i][0]
BBr = (49, 29, 0); BOr = (255, 60, 0); SKG = (175, 125, 90)
CHARS['dg'] = player('6', SKG, BBr, numcol=BOr, stroke=WHITE, pants=WHITE, hair=(25, 18, 12), style='short', trim=BOr)
CHARS['dgn'] = coach(SKG, SKG, hair=(25, 18, 12), style='short', pants=SKG)
CHARS['tm'] = coach((235, 195, 170), BBr, hair=(200, 200, 200), style='balding', pants=(40, 40, 45))
RET = [((235, 200, 175), (220, 220, 220), 'balding'), ((110, 72, 50), (200, 200, 200), 'short'), ((240, 160, 140), (230, 230, 230), 'bald'), ((205, 160, 125), (180, 180, 180), 'swoop'), ((225, 150, 130), (210, 210, 210), 'balding')]
for i, (sk, hc, st_) in enumerate(RET): CHARS["rt%d" % i] = coach(sk, sk, hair=hc, style=st_, beard='stubble' if i % 2 else 'none', pants=sk)
for i, sk in enumerate([(235, 200, 175), (110, 72, 50), (225, 190, 160)]): CHARS['dp%d' % i] = coach(sk, sk, hair=(60, 45, 30), style='short', beard='full', pants=(50, 70, 110))
SCENES = [dict(k='intro', t=0.0, title='THE NUDIST REVOLUTION'), dict(k='ir', t=T(1), title='THIRD STRING'), dict(k='rule', t=T(5), title='SUNNY PINES'),
 dict(k='shy', t=T(6), title='DAY ONE'), dict(k='flag', t=T(8), title='DAY THREE'), dict(k='speech', t=T(12), title='THE SPEECH'),
 dict(k='crowd', t=T(17), title='THE MOVEMENT'), dict(k='spread', t=T(19), title='WORD SPREADS'), dict(k='storm', t=T(22), title='CLEVELAND'),
 dict(k='monken', t=T(25), title='TODD MONKEN'), dict(k='outro', t=T(27), title='YOU DECIDE')]
def camp():
    im = grad((130, 190, 240), (200, 230, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(110, 160, 80))
    for x in (40, 260, 860, 1060): d.rectangle((x - 25, 760, x + 25, 1510), fill=(110, 75, 45)); d.polygon([(x, 560), (x - 150, 1000), (x + 150, 1000)], fill=(40, 110, 60))
    return im
CAMP = camp(); FIELD = stadium(BBr, BOr); LOCK = lockerroom((60, 35, 10))
def snowstad():
    im = stadium(BBr, BOr); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 1000), fill=(150, 160, 175)); return im
SNOW = snowstad()
BG = dict(intro=CAMP, ir=LOCK, rule=CAMP, shy=CAMP, flag=CAMP, speech=CAMP, crowd=CAMP, spread=CAMP, storm=SNOW, monken=SNOW, outro=FIELD)
def fern(d, x, y, s=1.0):
    for i in range(9):
        a = math.radians(200 + i * 18); L = 260 * s
        d.line((x, y, x + math.cos(a) * L, y + math.sin(a) * L), fill=(30, 120, 50), width=int(40 * s))
    d.ellipse((x - 150 * s, y - 230 * s, x + 150 * s, y + 40 * s), fill=(40, 140, 60))
def hedge(d, y, x0=0, x1=W):
    for x in range(x0 - 40, x1 + 40, 110): d.ellipse((x - 80, y - 70, x + 80, y + 90), fill=(40, 120, 55), outline=(25, 80, 35), width=5)
    d.rectangle((x0, y + 10, x1, H), fill=(40, 120, 55))
def sign(d, x, y, lines):
    d.rectangle((x - 12, y, x + 12, y + 520), fill=(110, 75, 45)); d.rounded_rectangle((x - 260, y - 60, x + 260, y + 60 + 70 * (len(lines) - 1)), 16, fill=(190, 140, 80), outline=(90, 60, 30), width=8)
    for i, (s_, c) in enumerate(lines): text(d, (x, y + i * 70), s_, F(FL, 46), fill=c, stroke=0)
def rv(d, x, y, n=5):
    d.rounded_rectangle((x - 420, y - 330, x + 420, y), 40, fill=(240, 235, 220), outline=(20, 20, 20), width=6)
    for i in range(n):
        wx = x - 340 + i * 150; d.rectangle((wx, y - 280, wx + 120, y - 170), fill=(150, 200, 235), outline=(20, 20, 20), width=4)
        sk, hc, st_ = RET[i % len(RET)]; d.ellipse((wx + 30, y - 255, wx + 90, y - 190), fill=sk, outline=(20, 20, 20), width=3); d.arc((wx + 30, y - 262, wx + 90, y - 215), 180, 360, fill=hc, width=8)
    for wx in (x - 260, x + 260): d.ellipse((wx - 60, y - 40, wx + 60, y + 80), fill=(25, 25, 25))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'dg', 220, 0.5, fb=1880, mouth='smile')
        for i, x in enumerate((560, 820)): d = P(img, 'rt%d' % i, x, 0.5, fb=1880, mouth='laugh', arm_up=True)
        d = P(img, 'dgn', 690, 0.62, fb=1950, mouth='laugh', arm_up=True); hedge(d, 1560, 420, 1080)
        label(d, "DILLON GABRIEL'S NUDIST REVOLUTION", (255, 200, 120), 880, 64)
    elif k == 'ir':
        if t < T(4): d = P(img, 'dg', 540, 0.64, mouth='flat', eyes='sleep'); board(d, [("INJURED RESERVE", WHITE), ("3RD ON THE DEPTH CHART", BOr)], y0=820, w=760)
        else:
            img.paste(grad((150, 190, 230), (210, 230, 245))); d = ImageDraw.Draw(img); d.rectangle((0, 1500, W, H), fill=(80, 80, 85))
            dx = ((t - T(4)) * 300) % 1400 - 200; car(d, int(dx), 1650, BOr, 1.6); label(d, "CLEANS OUT HIS LOCKER. DRIVES SOUTH.", WHITE, 880, 60)
    elif k == 'rule':
        sign(d, 540, 1150, [("SUNNY PINES", (60, 40, 20)), ("RULE #1:", (160, 40, 20)), ("NOTHING BUT SUNSCREEN", (60, 40, 20))])
    elif k == 'shy':
        d = P(img, 'dgn', 540, 0.64, mouth='flat', eyes='side_l'); fern(d, 540, 1900, 1.9); label(d, "DAY ONE: STANDING BEHIND A FERN", WHITE, 880, 64)
    elif k == 'flag':
        d = P(img, 'dgn', 330, 0.62, mouth='yell', arm_up=True); ball(img, 470, 1050, 0.9); d = ImageDraw.Draw(img)
        for i, x in enumerate((700, 900)): d = P(img, 'rt%d' % (i + 2), x, 0.5, fb=1880, mouth='laugh')
        hedge(d, 1560)
        if t < T(9): label(d, "RUNNING THE FLAG FOOTBALL LEAGUE", WHITE, 880, 62)
        elif t < T(10): counter(d, "TD PASSES: 3", (80, 230, 120), 860, 480)
        else: label(d, "NOBODY WEARING PADS" if t < T(11) else "NOBODY WEARING ANYTHING", WHITE, 880, 78)
    elif k == 'speech':
        d = P(img, 'dgn', 540, 0.62, fb=1800, mouth='yell', arm_up=True); d.rounded_rectangle((280, 1540, 800, 1860), 20, fill=(240, 230, 200), outline=(20, 20, 20), width=6)
        text(d, (540, 1700), "SUNNY PINES", F(FL, 60), fill=(150, 80, 30), stroke=0)
        for i, x in enumerate((140, 940)): d = P(img, 'rt%d' % i, x, 0.42, fb=1950, mouth='o')
        hedge(d, 1820)
        if t < T(13): label(d, "A SPEECH FROM THE PICNIC TABLE", WHITE, 880, 66)
        else: bubble(d, 540, 960, 900, 150, step(t, [(T(13), "\"THEY SAID I WAS TOO SHORT.\""), (T(14), "\"THEY SAID I WAS TOO OLD.\""), (T(15), "\"NEVER SAID I NEEDED PANTS.\"")]), 48)
    elif k == 'crowd':
        for i, x in enumerate((120, 330, 540, 750, 960)):
            key = 'rt%d' % i; c = CHARS[key]; burn = (240, 120, 100) if t >= T(18) else c['skin']
            CHARS['tmp%d' % i] = dict(c, skin=burn, shirt=burn, pants=burn); P(img, 'tmp%d' % i, x, 0.5, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); hedge(d, 1560); label(d, "THE CROWD GOES WILD" if t < T(18) else "SUNBURNED. BUT WILD.", (255, 160, 120), 880, 80)
    elif k == 'spread':
        if t < T(21):
            d.rounded_rectangle((120, 1050, 960, 1500), 40, fill=(200, 220, 190), outline=(20, 20, 20), width=8)
            for i in range(14): x = 200 + (i * 137) % 700; y = 1120 + (i * 91) % 320; d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(240, 120, 100), outline=(20, 20, 20), width=3)
            label(d, "NUDIST COLONIES CHANT HIS NAME", WHITE, 880, 68)
        else:
            img.paste(grad((150, 190, 230), (210, 230, 245))); d = ImageDraw.Draw(img); d.rectangle((0, 1550, W, H), fill=(80, 80, 85))
            dx = 540 + math.sin(t * 2) * 20; rv(d, int(dx), 1700); label(d, "A CARAVAN TO CLEVELAND", WHITE, 880, 80)
    elif k == 'storm':
        snow(d, t)
        if t < T(24):
            for i, x in enumerate((150, 360, 570, 780, 990)): P(img, 'rt%d' % i, x, 0.5, fb=1880, mouth='yell', arm_up=True, eyes='angry')
            d = ImageDraw.Draw(img); d.rectangle((0, 1500, W, 1900), fill=BOr, outline=(20, 20, 20), width=8); text(d, (540, 1650), "GABRIEL REVOLUTION", F(FL, 80), fill=WHITE, stroke=8)
            if t >= T(23): counter(d, "TEMP: 19 DEGREES", (150, 200, 255), 860, 640)
            else: label(d, "THEY STORM THE STADIUM", WHITE, 880, 80)
        else:
            for i, x in enumerate((200, 540, 880)):
                d = P(img, 'dp%d' % i, x, 0.6, mouth='yell', eyes='wide', arm_up=True); hx, hy, S = sp(x, FB, 0.6, 450, 150)
                for s2 in (-1, 1): d.ellipse((hx + s2 * 150 * S - 40 * S, hy - 30 * S, hx + s2 * 150 * S + 40 * S, hy + 110 * S), fill=(120, 80, 40), outline=(20, 20, 20), width=4)
            label(d, "THE DAWG POUND TAKES THEIR SHIRTS OFF", BOr, 880, 58)
    elif k == 'monken':
        snow(d, t); d = P(img, 'tm', 540, 0.66, mouth='o', eyes='wide')
        if t >= T(26): label(d, "BIGGEST CROWD GABRIEL EVER DREW", WHITE, 880, 64)
        else: label(d, "TODD MONKEN JUST STARES", WHITE, 880, 80)
    elif k == 'outro':
        d = P(img, 'dg', 420, 0.55, mouth='smile'); vote(d, "JOIN THE GABRIEL NUDIST REVOLUTION?")
