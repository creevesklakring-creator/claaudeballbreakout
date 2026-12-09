T = lambda i: SENT[i][0]
LB = (0, 118, 182); SV = (176, 183, 188)
CHARS['ar'] = player('14', (172, 122, 88), LB, numcol=WHITE, stroke=SV, pants=SV, hair=(25, 18, 12), beard='stubble', trim=SV)
CHARS['jg'] = player('16', (238, 205, 180), LB, numcol=WHITE, stroke=SV, pants=SV, hair=(150, 110, 70), style='swoop', trim=SV)
CHARS['dc'] = coach((225, 185, 160), LB, hair=(70, 55, 45), beard='stubble')
CHARS['ol'] = player('77', (200, 160, 125), LB, numcol=WHITE, stroke=SV, pants=SV, big=True, beard='full', hair=(90, 60, 35))
SCENES = [dict(k='intro', t=0.0, title='THE KISSER'), dict(k='bio', t=T(1), title='THE RECEIVER'), dict(k='throw', t=T(6), title='THE CATCH'),
 dict(k='mwah', t=T(8), title=''), dict(k='freeze', t=T(9), title='THE HUDDLE'), dict(k='again', t=T(13), title='AGAIN'),
 dict(k='chap', t=T(19), title='THE CHAPSTICK'), dict(k='face', t=T(20), title='HALFTIME'), dict(k='bad', t=T(22), title='THE PLAN'),
 dict(k='rule', t=T(24), title='THE RULE'), dict(k='tds', t=T(27), title='FOUR TDS'), dict(k='outro', t=T(29), title='YOU DECIDE')]
FIELD = stadium(LB, SV)
BG = {k: FIELD for k in ['intro', 'bio', 'throw', 'mwah', 'freeze', 'again', 'chap', 'face', 'bad', 'rule', 'tds', 'outro']}
BG['chap'] = lockerroom((40, 90, 140))
def lips(d, cx, fb, sc, n, seed=2):
    rnd = random.Random(seed); S = sc * 1.25
    for i in range(n):
        x, y, _ = sp(cx, fb, sc, rnd.uniform(300, 600), rnd.uniform(200, 500))
        w = 34 * S; d.ellipse((x - w, y - w * 0.45, x, y + w * 0.3), fill=(220, 30, 60)); d.ellipse((x, y - w * 0.45, x + w, y + w * 0.3), fill=(220, 30, 60)); d.ellipse((x - w, y - w * 0.1, x + w, y + w * 0.55), fill=(200, 20, 50))
def kiss(img, x1, x2, t, sc=0.62, spot='cheek'):
    d = P(img, 'jg', x2, sc, mouth='o', eyes='wide'); d = P(img, 'ar', x1, sc, angle=-12, mouth='o', eyes='sleep')
    text(d, ((x1 + x2) / 2, 1010), "MWAH!", F(FL, 80 + int(abs(math.sin(t * 10)) * 10)), fill=(240, 80, 120), stroke=10)
    for i in range(3):
        ph = (t + i / 3) % 1; hx = (x1 + x2) / 2 + (i - 1) * 90; hy = 1300 - ph * 200
        d.polygon([(hx, hy + 30), (hx - 30, hy), (hx - 15, hy - 18), (hx, hy - 5), (hx + 15, hy - 18), (hx + 30, hy)], fill=(240, 80, 120))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = kiss(img, 380, 690, t, 0.66); lips(d, 690, FB, 0.66, 2)
        label(d, "AMON-RA KISSES GOFF", (240, 80, 120), 880, 80)
    elif k == 'bio':
        d = P(img, 'ar', 770, mouth='smug', eyes='angry' if t >= T(5) else 'normal')
        card(d, t, [(T(1), "AMON-RA ST. BROWN"), (T(2), "LIONS WR"), (T(3), "#14"), (T(4), "4TH ROUND PICK"), (T(5), "REMEMBERS EVERY WR")], hl=SV, size=42, gap=70)
    elif k == 'throw':
        d = P(img, 'jg', 260, 0.55, mouth='smile', arm_up=t < T(7)); d = P(img, 'ar', 820, 0.55, mouth='laugh', arm_up=t >= T(7))
        f = min(1, (t - T(6)) / 1.6); x = 300 + f * 480; y = 1250 - math.sin(f * math.pi) * 250; ball(img, x, y, 0.8, -20); d = ImageDraw.Draw(img)
        label(d, "PERFECT PASS" if t < T(7) else "CATCH... AND RUNS BACK", WHITE, 960, 76)
    elif k == 'mwah':
        d = kiss(img, 400, 680, t, 0.7); lips(d, 680, FB, 0.7, 1); label(d, "*SMOOCH*", (240, 80, 120), 880, 100)
    elif k == 'freeze':
        if t < T(11):
            for x, kk in ((200, 'ol'), (540, 'jg'), (880, 'ol')): d = P(img, kk, x, 0.55, mouth='o', eyes='wide')
            lips(d, 540, FB, 0.55, 1); label(d, "GOFF: FROZEN" if t < T(10) else "THE HUDDLE: FROZEN", WHITE, 960, 80)
        else:
            nod = math.sin(t * 6) * 4; d = P(img, 'dc', 540, 0.68, angle=nod if t >= T(12) else 0, mouth='smug', eyes='angry', headset=True)
            label(d, "DAN CAMPBELL NODS" if t < T(12) else "HE RESPECTS IT", WHITE, 960, 84)
    elif k == 'again':
        n = 2 + int((t - T(13)) / 1.2)
        d = kiss(img, 380, 690, t, 0.62); lips(d, 690, FB, 0.62, min(n, 9))
        label(d, step(t, [(T(13), "AGAIN"), (T(14), "AND AGAIN"), (T(15), "EVERY COMPLETION"), (T(16), "THE FOREHEAD"), (T(17), "THE HELMET"), (T(18), "ONE TIME: THE EAR")]), WHITE, 880, 84)
    elif k == 'chap':
        d = P(img, 'ar', 540, 0.7, mouth='smug', arm_up=True); x, y, S = sp(540, FB, 0.7, 590, 300)
        d.rounded_rectangle((x - 22, y - 90, x + 22, y + 10), 10, fill=(220, 30, 60), outline=(20, 20, 20), width=5); d.rectangle((x - 22, y - 20, x + 22, y + 10), fill=WHITE, outline=(20, 20, 20), width=4)
        label(d, "CHERRY CHAPSTICK", (240, 80, 120), 960, 90)
    elif k == 'face':
        d = P(img, 'jg', 540, 1.5, fb=FB + 650, mouth='o', eyes='wide'); lips(d, 540, FB + 650, 1.5, 16, 7)
        label(d, "STICKY RED LIP PRINTS" if t < T(21) else "LOOKS LIKE A CRIME SCENE", (240, 80, 120), 1780, 76)
    elif k == 'bad':
        d = P(img, 'jg', 360, 0.6, mouth='smug', eyes='side_l', arm_up=True); lips(d, 360, FB, 0.6, 6)
        x = 600 + ((t * 300) % 400); ball(img, x, 1700 - ((t * 300) % 400) * 0.3, 0.8, 70); d = ImageDraw.Draw(img)
        if t < T(23): label(d, "BAD PASSES ON PURPOSE", WHITE, 960, 76)
        else: board(d, [("3 AND OUT", WHITE), ("x6", (240, 80, 80))], y0=860, w=520)
    elif k == 'rule':
        d = P(img, 'dc', 380, 0.64, mouth='yell', eyes='angry', headset=True, arm_up=True); d = P(img, 'ar', 820, 0.55, mouth='o', eyes='wide')
        if t >= T(25): board(d, [("NEW RULE:", WHITE)] + ([("1 KISS PER TD", (240, 80, 120))] if t >= T(26) else []), y0=860, w=600)
        else: label(d, "CAMPBELL STEPS IN", WHITE, 960, 84)
    elif k == 'tds':
        if t < T(28):
            board(d, [("TOUCHDOWNS: " + str(min(4, 1 + int((t - T(27)) / 0.4))), (240, 80, 120))], y0=860, w=600)
            d = kiss(img, 380, 690, t, 0.6); lips(d, 690, FB, 0.6, 12, 4)
        else:
            d = P(img, 'jg', 540, 0.66, mouth='flat', eyes='sleep'); lips(d, 540, FB, 0.66, 14, 4); x, y, S = sp(540, FB, 0.66, 450, 330)
            d.rounded_rectangle((x - 230 * S, y - 240 * S, x + 230 * S, y - 70 * S), int(40 * S), fill=WHITE, outline=(20, 20, 20), width=5); [d.line((x - 230 * S, y - 150 * S + j * 20, x + 230 * S, y - 150 * S + j * 20), fill=(120, 170, 220), width=6) for j in range(2)]; label(d, "GOFF NEEDS A TOWEL", WHITE, 960, 84)
    elif k == 'outro':
        d = kiss(img, 380, 690, t, 0.5); lips(d, 690, FB, 0.5, 5)
        vote2(d, "WOULD YOU RATHER...", "THROW A PICK", "GET KISSED")
