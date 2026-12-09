T = lambda i: SENT[i][0]
CN = (11, 22, 42); CO = (200, 56, 3)
CHARS['cw'] = player('18', (125, 85, 60), CN, numcol=WHITE, stroke=CO, beard='stubble', trim=CO)
CHARS['cws'] = coach((125, 85, 60), (60, 170, 160), hair=(25, 18, 12), beard='stubble', pants=(60, 170, 160))
CHARS['bj'] = coach((232, 196, 170), CN, hair=(110, 80, 50))
SCENES = [dict(k='intro', t=0.0, title='THE FROG DOCTOR'), dict(k='cw', t=T(1), title='THE QB'), dict(k='river', t=T(5), title='THE RIVER'),
 dict(k='quit', t=T(13), title='THE NEXT MORNING'), dict(k='clinic', t=T(14), title='THE FROG CLINIC'), dict(k='line', t=T(18), title='THE LINE'),
 dict(k='doc', t=T(20), title='DR. CALEB'), dict(k='bears', t=T(25), title='MEANWHILE'), dict(k='spring', t=T(29), title='SPRING'), dict(k='outro', t=T(31), title='YOU DECIDE')]
FIELD = stadium(CN, CO)
def river():
    im = night_bg((40, 60, 40)); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, 1500), fill=(30, 60, 90))
    for i in range(10): d.arc((i * 120 - 20, 1260, i * 120 + 100, 1300), 180, 360, fill=(90, 130, 170), width=4)
    return im
def basement():
    im = grad((90, 95, 100), (60, 62, 68)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(110, 110, 115))
    for i in range(3): d.rectangle((140 + i * 300, 1480, 300 + i * 300, 1520), fill=(230, 235, 240), outline=(120, 120, 130), width=4); d.rectangle((210 + i * 300, 1520, 230 + i * 300, 1600), fill=(120, 120, 130))
    return im
RIV = river(); BASE = basement()
BG = dict(intro=BASE, cw=FIELD, river=RIV, quit=office_bg(), clinic=BASE, line=grad((150, 190, 230), (210, 230, 245)), doc=BASE, bears=FIELD, spring=grad((150, 200, 240), (220, 240, 250)), outro=FIELD)
def lamp(d, cx, fb, sc, beam=True, tx=820, ty=1440):
    x, y, S = sp(cx, fb, sc, 450, 190)
    d.rectangle((x - 200 * S, y - 12 * S, x + 200 * S, y + 12 * S), fill=(30, 30, 30)); d.ellipse((x - 30 * S, y - 30 * S, x + 30 * S, y + 30 * S), fill=(255, 250, 200), outline=(30, 30, 30), width=4)
    if beam: d.polygon([(x + 20, y), (tx - 30, ty - 120), (tx + 120, ty + 60)], fill=(255, 250, 200))
def nails(d, cx, fb, sc):
    for s in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s * 140, 840)
        for i in range(3): d.ellipse((x - 18 * S + i * 14 * S, y + 16 * S, x - 8 * S + i * 14 * S, y + 28 * S), fill=(220, 40, 160))
def lolly(d, x, y):
    d.line((x, y, x, y + 70), fill=WHITE, width=6); d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(240, 60, 120), outline=(150, 20, 60), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'cw', 300, 0.6, mouth='smile', eyes='side_r'); stethoscope(d, 300, FB, 0.6); lamp(d, 300, FB, 0.6, beam=False)
        frog(d, 690, 1450, 1.1, t, bandage=True); frog(d, 870, 1700, 1.3, t)
        label(d, "FROG CLINIC", (90, 200, 90), 960, 84)
    elif k == 'cw':
        d = P(img, 'cw', 760, mouth='smile', arm_up=t >= T(4))
        if t >= T(4): nails(d, 760, FB, 0.62)
        card(d, t, [(T(1), "CALEB WILLIAMS"), (T(2), "BEARS QB #18"), (T(3), "#1 PICK"), (T(4), "PAINTED NAILS")], hl=(230, 80, 180))
    elif k == 'river':
        if t < T(9):
            d = P(img, 'cw', 540, mouth='o' if t >= T(6) else 'smile', eyes='side_l' if t >= T(6) else 'normal')
            if t >= T(6):
                for i in range(int(min(6, 2 + (t - T(6)) * 2))): text(d, (120 + (i * 177) % 860, 1000 + (i % 3) * 90), "CROAK", F(FL, 44), fill=(120, 220, 120), stroke=6)
            label(d, step(t, [(T(5), "THE CHICAGO RIVER"), (T(6), "*CROAK*"), (T(7), "*CROAK CROAK*"), (T(8), "SAD CROAKING")]), WHITE, 900, 72)
        elif t < T(12):
            for i in range(24): frog(d, 70 + (i % 8) * 135, 1250 + (i // 8) * 180, 0.75, t + i)
            label(d, "HUNDREDS OF FROGS", (120, 220, 120), 900, 76)
        else:
            d = P(img, 'cw', 540, 0.62, fb=FB + 120, mouth='smile', eyes='side_l')
            for i in range(6): frog(d, 100 + i * 175, 1700, 0.7, t + i)
            bubble(d, 540, 960, 560, 110, "I'M GONNA HELP Y'ALL.", 46)
    elif k == 'quit':
        d = P(img, 'bj', 800, 0.6, mouth='o', eyes='wide'); d = P(img, 'cw', 300, 0.6, mouth='smile', arm_up=True)
        x, y, S = sp(300, FB, 0.6, 600, 300); d.rectangle((x - 60, y - 80, x + 60, y + 60), fill=(30, 30, 35), outline=CO, width=5); text(d, (x, y - 10), "PLAYS", F(FA, 30), fill=WHITE, stroke=0)
        label(d, "PLAYBOOK: RETURNED", WHITE, 980, 72)
    elif k == 'clinic':
        for i in range(3): frog(d, 220 + i * 300, 1440, 0.7, t)
        if t >= T(16):
            for i in range(3): d.polygon([(190 + i * 300, 1420), (250 + i * 300, 1420), (270 + i * 300, 1480), (170 + i * 300, 1480)], fill=(200, 230, 240), outline=(120, 150, 170))
        if t >= T(17):
            d.line((540, 1150, 540, 1300), fill=(190, 190, 200), width=6); d.polygon([(535, 1150), (545, 1150), (540, 1110)], fill=(220, 220, 230))
            text(d, (700, 1200), "ACTUAL SIZE", F(FL, 40), fill=WHITE, stroke=6)
        label(d, step(t, [(T(14), "BASEMENT CLINIC"), (T(15), "TINY TABLES"), (T(16), "PAPER GOWNS"), (T(17), "TOOTHPICK SCALPEL")]), WHITE, 960, 72)
    elif k == 'line':
        d.rectangle((0, 1450, W, H), fill=(150, 150, 150))
        for i in range(14): frog(d, 1100 - ((t * 120 + i * 90) % 1250), 1600, 0.6, t + i)
        d.rectangle((60, 1180, 380, 1460), fill=(140, 110, 90), outline=(70, 50, 40), width=6); text(d, (220, 1250), "FROG", F(FL, 44), fill=WHITE, stroke=6); text(d, (220, 1310), "CLINIC", F(FL, 44), fill=WHITE, stroke=6)
        label(d, "AROUND THE BLOCK" if t < T(19) else "FROM WISCONSIN", WHITE, 960, 80)
    elif k == 'doc':
        d = P(img, 'cws', 400, 0.62, mouth='smile' if t < T(22) else 'laugh', eyes='side_r', arm_up=t >= T(23))
        stethoscope(d, 400, FB, 0.62)
        if t >= T(21): lamp(d, 400, FB, 0.62)
        frog(d, 820, 1440, 1.2, t, bandage=t >= T(24))
        if t >= T(22):
            x, y, S = sp(400, FB, 0.62, 450, 340)
            for i in range(4): ph = (t + i / 4) % 1; d.ellipse((x - 70 + i * 40, y + ph * 100, x - 56 + i * 40, y + 30 + ph * 100), fill=(150, 220, 120))
        if t >= T(23) and t < T(24):
            for i in range(4): d.ellipse((770 + i * 25, 1470, 784 + i * 25, 1482), fill=(220, 40, 160))
        if t >= T(24): lolly(d, 900, 1360)
        label(d, step(t, [(T(20), "SCRUBS: ON"), (T(21), "HEAD LAMP: ON"), (T(22), "SLIME IN EYES"), (T(23), "TOENAIL POLISH"), (T(24), "BANDAGE + LOLLIPOP")]), WHITE, 980, 66)
    elif k == 'bears':
        frog(d, 540, 1600, 2.2, t)
        x, y = 540, 1440; d.chord((x - 110, y - 110, x + 110, y + 80), 180, 360, fill=CN, outline=(20, 20, 20), width=6)
        if t >= T(28): flies(d, 540, 1300, t, n=3)
        if t < T(27): label(d, "FROG AT QB", (120, 220, 120), 900, 90)
        else: counter(d, "PASS YDS: 0" if t < T(28) else "FLIES CAUGHT: 3", (255, 80, 80) if t < T(28) else (80, 230, 120), y0=860)
    elif k == 'spring':
        d = P(img, 'cws', 540, mouth='laugh', arm_up=t >= T(30))
        if t < T(30):
            n = min(11000, int((t - T(29)) * 5000)); counter(d, f"FROGS HELPED: {n:,}", (80, 230, 120), y0=860, w=860)
        else:
            x, y, S = sp(540, FB, 0.62, 600, 260)
            for i in range(3): d.ellipse((x - 60 + i * 30, y - 150 + i * 40, x + 20 + i * 30, y - 100 + i * 40), fill=(90, 180, 90), outline=(40, 100, 40), width=4)
            label(d, "KEY TO THE CITY", (120, 220, 120), 960, 84)
        for i in range(5): frog(d, 100 + i * 220, 1780, 0.6, t + i, bandage=True)
    elif k == 'outro':
        d = P(img, 'cw', 330, 0.5, fb=FB + 60, mouth='smile'); stethoscope(d, 330, FB + 60, 0.5); frog(d, 780, 1650, 1.0, t, bandage=True); vote(d, "LEAVE THE NFL FOR FROGS?")
