T = lambda i: SENT[i][0]
FR = (167, 25, 48); FK = (16, 24, 32)
CHARS['mp'] = player('9', (95, 62, 44), FK, numcol=FR, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=FR)
CHARS['kp'] = player('8', (85, 55, 38), FK, numcol=FR, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), big=True, trim=FR)
CHARS['ol'] = player('70', (200, 160, 125), FK, numcol=FR, stroke=WHITE, pants=WHITE, big=True, beard='full', hair=(90, 60, 35))
SCENES = [dict(k='intro', t=0.0, title='THE RETAINER'), dict(k='bio', t=T(1), title='THE QB'), dict(k='first', t=T(5), title='WEEK 3'),
 dict(k='bench', t=T(8), title='THE BENCH'), dict(k='pop', t=T(12), title='POPS IT IN'), dict(k='click', t=T(13), title='EVERYTHING CLICKS'),
 dict(k='fight', t=T(17), title='CUSTODY BATTLE'), dict(k='teeth', t=T(20), title='THE CONTRACT'), dict(k='lisp', t=T(22), title='THE HUDDLE'),
 dict(k='score', t=T(26), title='THE RESULT'), dict(k='night', t=T(28), title='BEDTIME'), dict(k='outro', t=T(29), title='YOU DECIDE')]
FIELD = stadium(FR, FK)
BG = dict(intro=FIELD, bio=FIELD, first=FIELD, bench=FIELD, pop=FIELD, click=FIELD, fight=lockerroom((120, 30, 40)), teeth=FIELD, lisp=FIELD, score=FIELD, night=night_bg(), outro=FIELD)
def retainer(d, x, y, s=1.0, crust=True):
    d.chord((x - 90 * s, y - 50 * s, x + 90 * s, y + 90 * s), 180, 360, fill=(240, 140, 170), outline=(20, 20, 20), width=max(2, int(5 * s)))
    d.arc((x - 80 * s, y - 40 * s, x + 80 * s, y + 70 * s), 190, 350, fill=(200, 200, 210), width=max(2, int(6 * s)))
    if crust:
        for i in range(6): d.ellipse((x - 70 * s + i * 26 * s, y - 20 * s - (i % 2) * 14 * s, x - 58 * s + i * 26 * s, y - 8 * s - (i % 2) * 14 * s), fill=(235, 230, 200))
def mouthret(d, cx, fb, sc):
    x, y, S = mouthpt(cx, fb, sc); d.chord((x - 70 * S, y - 20 * S, x + 70 * S, y + 50 * S), 0, 180, fill=(240, 140, 170), outline=(20, 20, 20), width=3); d.line((x - 55 * S, y + 6 * S, x + 55 * S, y + 6 * S), fill=(200, 200, 210), width=max(2, int(6 * S)))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'kp', 820, 0.62, mouth='yell', eyes='angry'); d = P(img, 'mp', 330, 0.62, mouth='laugh'); mouthret(d, 330, FB, 0.62)
        label(d, "PENIX: WEARING PITTS' RETAINER", (240, 140, 170), 960, 64)
    elif k == 'bio':
        d = P(img, 'mp', 770, mouth='smug', arm_up=t >= T(3))
        card(d, t, [(T(1), "MICHAEL PENIX JR"), (T(2), "#9"), (T(3), "BIG LEFTY ARM"), (T(4), "3RD ACL: BACK")], hl=FR, size=44, gap=74)
    elif k == 'first':
        board(d, [("1ST COMPLETION:", WHITE)] + ([("KYLE PITTS", FR)] if t >= T(6) else []), y0=860, w=600)
        d = P(img, 'mp', 300, 0.55, mouth='smile', arm_up=True); d = P(img, 'kp', 800, 0.58, mouth='laugh', arm_up=True)
        if t >= T(7): label(d, "BUT THAT'S NOT ALL HE TOOK...", WHITE, 1150, 60)
    elif k == 'bench':
        bench(d, 1640); retainer(d, 540, 1600, 1.6, crust=t >= T(9))
        if t >= T(10): d.ellipse((410, 1470, 670, 1610), fill=(235, 235, 235, 120)); 
        if t >= T(11): flies(d, 540, 1400, t, 6)
        if t < T(9): d = P(img, 'mp', 240, 0.5, fb=1700, mouth='o', eyes='side_r')
        label(d, step(t, [(T(8), "FOUND: PITTS' RETAINER"), (T(9), "CRUSTY"), (T(10), "CLOUDY"), (T(11), "UNCLEANED SINCE COLLEGE")]), (240, 140, 170), 960, 76)
    elif k == 'pop':
        d = P(img, 'mp', 540, 1.4, fb=FB + 600, mouth='smile'); mouthret(d, 540, FB + 600, 1.4); text(d, (540, 1720), "*CLICK*", F(FL, 90), fill=WHITE, stroke=10)
    elif k == 'click':
        d = P(img, 'mp', 360, 0.6, mouth='smile', arm_up=True); mouthret(d, 360, FB, 0.6)
        f = ((t - T(13)) * 0.7) % 1; ball(img, 470 + f * 520, 1150 - math.sin(f * 3.14) * 150, 0.8, int(t * 900) % 360); d = ImageDraw.Draw(img)
        lines = [("TIGHTER THROWS", WHITE)]
        if t >= T(15): lines.append(("PRETTIER SPIRALS", WHITE))
        if t >= T(16): lines.append(("MISSED PASSES: 0", (120, 220, 120)))
        board(d, lines, y0=840, w=640)
    elif k == 'fight':
        d = P(img, 'kp', 780, 0.62, mouth='yell', eyes='angry', arm_up=True); d = P(img, 'mp', 330, 0.6, mouth='smug', eyes='side_l', arm_up=True)
        x, y, S = sp(330, FB, 0.6, 600, 250); retainer(d, x, y - 30, 0.6)
        label(d, step(t, [(T(17), "EVERY GAME"), (T(18), "PITTS: GIVE IT BACK"), (T(19), "PENIX: NO")]), WHITE, 960, 84)
    elif k == 'teeth':
        if t < T(21): board(d, [("PITTS: $54 MILLION", (120, 220, 120)), ("NEW RETAINER: $0", (240, 80, 80))], y0=860, w=720); d = P(img, 'kp', 540, 0.58, mouth='flat')
        else:
            d = P(img, 'kp', 540, 1.4, fb=FB + 600, mouth='laugh', eyes='wide'); x, y, S = mouthpt(540, FB + 600, 1.4)
            for i in range(6): d.rectangle((x - 70 + i * 24, y - 12 + (i % 3) * 10 - 5, x - 52 + i * 24, y + 14 + (i % 3) * 10), fill=WHITE, outline=(20, 20, 20), width=2)
            label(d, "HIS TEETH: SHIFTING", WHITE, 1780, 84)
    elif k == 'lisp':
        for x, kk in ((180, 'ol'), (900, 'kp')): d = P(img, kk, x, 0.5, mouth='o', eyes='side_l' if x > 500 else 'side_r')
        d = P(img, 'mp', 540, 0.58, mouth='yell'); mouthret(d, 540, FB, 0.58)
        if t >= T(23): bubble(d, 540, 950, 760, 150, step(t, [(T(23), "THLANT RIGHT."), (T(24), "THPEED OUT."), (T(25), "ON TWO.")]), 70)
        else: label(d, "THE LISP", WHITE, 960, 90)
    elif k == 'score':
        for x, kk in ((200, 'ol'), (880, 'kp')): d = P(img, kk, x, 0.5, mouth='o', eyes='wide'); text(d, (x, 1220), "?", F(FL, 100), fill=WHITE, stroke=8)
        if t >= T(27): d = P(img, 'mp', 540, 0.6, mouth='laugh', arm_up=True); mouthret(d, 540, FB, 0.6); label(d, "TOUCHDOWN ANYWAY", (120, 220, 120), 960, 84)
        else: label(d, "NOBODY KNOWS THE PLAY", WHITE, 960, 80)
    elif k == 'night':
        d.rounded_rectangle((420, 1350, 660, 1750), 20, fill=(230, 240, 250), outline=(20, 20, 20), width=8); d.rectangle((428, 1450, 652, 1742), fill=(150, 230, 60)); retainer(d, 540, 1620, 0.9)
        for i in range(5): ph = (t + i / 5) % 1; d.ellipse((470 + i * 25, 1700 - ph * 240, 486 + i * 25, 1716 - ph * 240), outline=WHITE, width=3)
        label(d, "SOAKING IN GATORADE", (150, 230, 60), 960, 84)
    elif k == 'outro':
        d = P(img, 'mp', 330, 0.55, mouth='laugh'); mouthret(d, 330, FB, 0.55); retainer(d, 800, 1700, 1.2)
        vote(d, "WEAR A TEAMMATE'S RETAINER?")
