T = lambda i: SENT[i][0]
CN = (11, 22, 42); CO = (200, 56, 3)
CHARS['bj'] = coach((232, 196, 170), CN, hair=(110, 80, 50), beard='stubble')
CHARS['ds'] = player('4', (100, 65, 45), CN, numcol=WHITE, stroke=CO, beard='stubble', trim=CO)
CHARS['doc'] = civ((225, 185, 155), hair=(90, 70, 50), style='balding', beard='mustache')
SCENES = [dict(k='intro', t=0.0, title='HONEY CURE'), dict(k='bj', t=T(1), title='THE COACH'), dict(k='warts', t=T(5), title='THE WARTS'),
 dict(k='docs', t=T(12), title='THE DOCTORS'), dict(k='swift', t=T(17), title='THE CURE'), dict(k='routine', t=T(20), title='GAME DAY'),
 dict(k='sticky', t=T(24), title='SIDE EFFECTS'), dict(k='works', t=T(28), title='UNSTOPPABLE'), dict(k='out', t=T(33), title='OUT OF HONEY'), dict(k='outro', t=T(36), title='YOU DECIDE')]
FIELD = stadium(CN, CO)
BG = dict(intro=FIELD, bj=FIELD, warts=FIELD, docs=clinic_bg(), swift=office_bg(), routine=FIELD, sticky=FIELD, works=FIELD, out=FIELD, outro=FIELD)
SK = (232, 196, 170)
def belly(d, cx, fb, sc, t, warts=1.0, honey=False, pop=False, letters=False):
    x0, y0, S = sp(cx, fb, sc, 450 - 128, 700); x1, y1, _ = sp(cx, fb, sc, 450 + 128, 930)
    d.rectangle((x0, y0, x1, y1), fill=SK); d.rounded_rectangle((x0 - 10 * S, y0 - 40 * S, x1 + 10 * S, y0 + 10 * S), int(20 * S), fill=CN, outline=(20, 20, 20), width=max(2, int(5 * S)))
    mx = (x0 + x1) / 2; d.ellipse((mx - 9 * S, y0 + 95 * S, mx + 9 * S, y0 + 115 * S), fill=(150, 100, 80))
    for j in range(14):
        yy = y0 + 20 * S + j * 15 * S
        if abs(yy - (y0 + 105 * S)) < 14 * S: continue
        for sg in (-1, 1): d.line((mx, yy, mx + sg * 14 * S, yy + 10 * S), fill=(70, 50, 30), width=max(2, int(4 * S)))
    if letters:
        text(d, (mx, y0 + 140 * S), "X O >", F(FL, int(60 * S)), fill=(110, 140, 60), stroke=0); return
    n = int(10 * warts)
    for i in range(n):
        wx = mx + (-90 + (i * 47) % 180) * S; wy = y0 + (30 + (i * 37) % 180) * S; r = (14 + (i % 3) * 5) * S
        d.ellipse((wx - r, wy - r, wx + r, wy + r), fill=(150, 160, 90), outline=(80, 90, 40), width=max(2, int(3 * S)))
        if i == 3: d.line((wx, wy - r, wx + 6 * S, wy - r - 30 * S), fill=(30, 20, 10), width=3)
        if pop and i % 3 == 0: rip(d, wx, wy, t)
    if honey:
        d.polygon([(x0 + 30 * S, y0 + 20 * S), (x1 - 30 * S, y0 + 20 * S), (x1 - 50 * S, y1), (x0 + 50 * S, y1)], fill=(240, 170, 30))
        for i in range(5):
            ph = (t * 0.5 + i / 5) % 1; xx = x0 + 60 * S + i * 40 * S; d.ellipse((xx - 8 * S, y1 + ph * 100 * S, xx + 8 * S, y1 + 20 * S + ph * 100 * S), fill=(240, 170, 30))
def brush(d, x, y, t):
    xx = x + math.sin(t * 8) * 30; d.line((xx, y, xx + 100, y - 100), fill=(140, 100, 60), width=12); d.rectangle((xx - 20, y - 10, xx + 20, y + 30), fill=(240, 200, 120))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'bj', 700, 0.62, mouth='smile', eyes='sleep', headset=True); belly(d, 700, FB, 0.62, t, warts=0.6, honey=True)
        d = P(img, 'ds', 280, 0.6, mouth='smile', eyes='side_r', arm_up=True); jar(d, 180, 1650, 0.6)
        x, y, S = sp(700, FB, 0.62, 450, 800); brush(d, x - 80, y, t); bee(d, 900, 1250 + math.sin(t * 6) * 20, 1.2)
        label(d, "WART HONEY", (240, 170, 30), 960, 84)
    elif k == 'bj':
        d = P(img, 'bj', 760, mouth='smug', headset=True)
        if t >= T(4):
            d.rectangle((140, 1400, 440, 1600), fill=WHITE, outline=(150, 150, 150), width=4)
            for i in range(3): d.line((180, 1440 + i * 50, 400, 1470 + i * 40), fill=(40, 40, 180), width=5)
        card(d, t, [(T(1), "BEN JOHNSON"), (T(2), "BEARS HC"), (T(3), "OFFENSIVE GENIUS"), (T(4), "NAPKIN TRICK PLAYS")], hl=CO, size=44)
    elif k == 'warts':
        d = P(img, 'bj', 540, 1.1, fb=FB + 400, mouth='o' if t >= T(9) else 'smug', eyes='wide' if t >= T(9) else 'side_l', headset=True)
        belly(d, 540, FB + 400, 1.1, t, warts=min(1, 0.3 + (t - T(5)) * 0.3), pop=t >= T(11))
        if t >= T(11): bubble(d, 300, 1000, 380, 110, "DOUBLE REVERSE!", 40)
        label(d, step(t, [(T(5), "HAPPY TRAIL WARTS"), (T(6), "BIG ONES"), (T(7), "BUMPY ONES"), (T(8), "ONE IS HAIRY"), (T(9), "THEY ITCH"), (T(10), "THEY THROB"), (T(11), "*POP*")]), (150, 200, 90), 830, 76)
    elif k == 'docs':
        d = P(img, 'bj', 700, 0.62, mouth='flat', eyes='side_l', headset=True); belly(d, 700, FB, 0.62, t); d = P(img, 'doc', 270, 0.55, mouth='flat', arm_up=True)
        tool = step(t, [(T(12), 0), (T(13), 1), (T(14), 2), (T(15), 3), (T(16), 4)])
        x, y, S = sp(270, FB, 0.55, 600, 260)
        if tool == 1: d.rounded_rectangle((x - 20, y - 60, x + 30, y + 20), 8, fill=WHITE, outline=(120, 120, 120), width=4)
        if tool == 2:
            for i in range(5): d.line((x - 20 + i * 10, y - 40, x - 10 + i * 10, y - 80), fill=(180, 230, 255), width=5)
        if tool == 3: d.rectangle((560, 1500, 840, 1560), fill=(170, 170, 180))
        label(d, ["THE DOCTORS TRY", "CREAM", "FREEZING", "DUCT TAPE", "NOTHING WORKS"][tool], WHITE, 980, 84)
    elif k == 'swift':
        d = P(img, 'bj', 700, 0.62, mouth='o' if t >= T(19) else 'flat', eyes='wide', headset=True); belly(d, 700, FB, 0.62, t, warts=0.3 if t >= T(19) else 1.0, honey=t >= T(18))
        d = P(img, 'ds', 280, 0.6, mouth='laugh', arm_up=True); x, y, S = sp(280, FB, 0.6, 600, 280); d.ellipse((x - 40, y - 30, x + 40, y + 30), fill=(200, 140, 60), outline=(120, 80, 30), width=4)
        label(d, step(t, [(T(17), "HONEY BUN"), (T(18), "*DRIP*"), (T(19), "WARTS: SHRINKING")]), (240, 170, 30), 980, 80)
    elif k == 'routine':
        d = P(img, 'bj', 700, 0.62, mouth='smile', eyes='sleep', headset=True); belly(d, 700, FB, 0.62, t, warts=0.6, honey=t >= T(23))
        d = P(img, 'ds', 280, 0.6, mouth='smile', arm_up=t >= T(22)); jar(d, 170, 1650, 0.6)
        if t >= T(23): x, y, S = sp(700, FB, 0.62, 450, 800); brush(d, x - 80, y, t); text(d, (330, 1150), "hmm hmm hmm", F(FL, 36), fill=WHITE, stroke=6)
        label(d, step(t, [(T(20), "THE ROUTINE"), (T(21), "HOODIE: UP"), (T(22), "BRUSH + HONEY"), (T(23), "PAINTING EVERY WART")]), WHITE, 980, 70)
    elif k == 'sticky':
        if t < T(27):
            d = P(img, 'bj', 540, 0.66, mouth='o', eyes='side_l', headset=True); belly(d, 540, FB, 0.66, t, warts=0.5, honey=True)
            x, y, S = sp(540, FB, 0.66, 450, 800)
            if t >= T(24): d.rectangle((x - 100, y - 70, x + 30, y + 50), fill=WHITE, outline=(150, 150, 150), width=4)
            if t >= T(25): d.ellipse((x + 40, y - 20, x + 90, y + 30), fill=(200, 200, 210), outline=(80, 80, 90), width=4)
            if t >= T(26): bee(d, x - 40, y + 80, 1.4)
            label(d, step(t, [(T(24), "PLAY SHEET: STUCK"), (T(25), "WHISTLE: STUCK"), (T(26), "BEE: MOVED IN")]), WHITE, 980, 72)
        else:
            cooler(d, 540, 1550, 1.8, col=(255, 140, 20))
            for i in range(12): bee(d, 540 + math.cos(t * 2 + i) * (200 + i * 10), 1350 + math.sin(t * 3 + i) * 120, 1.0)
            label(d, "BEEHIVE COOLER", (240, 170, 30), 960, 84)
    elif k == 'works':
        d = P(img, 'bj', 540, 0.62, mouth='laugh' if t >= T(32) else 'smile', eyes='sleep' if T(30) <= t < T(32) else 'normal', headset=True); belly(d, 540, FB, 0.62, t, warts=0.4, honey=True)
        label(d, step(t, [(T(28), "UNSTOPPABLE"), (T(29), "TRICK PLAYS: ALL WORK"), (T(30), "CALM"), (T(31), "STICKY"), (T(32), "HAPPY")]), (240, 170, 30), 980, 80)
    elif k == 'out':
        if t < T(34): jar(d, 540, 1350, 2.0, col=(250, 240, 220), lab="EMPTY"); label(d, "HONEY: GONE", (255, 80, 80), 960, 84)
        else:
            d = P(img, 'bj', 540, 1.1, fb=FB + 400, mouth='o', eyes='wide', headset=True); belly(d, 540, FB + 400, 1.1, t, letters=True)
            label(d, "WART PLAY: UNREADABLE", WHITE, 830, 72)
    elif k == 'outro':
        d = P(img, 'bj', 540, 0.5, fb=FB + 60, mouth='smile', headset=True); belly(d, 540, FB + 60, 0.5, t, warts=0.6, honey=True); vote(d, "HONEY YOUR COACH'S WARTS?")
