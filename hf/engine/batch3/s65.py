T = lambda i: SENT[i][0]
TN = (12, 35, 64); TB = (75, 146, 219); TR = (200, 16, 46)
CHARS['ct'] = player('14', (110, 72, 50), TN, numcol=WHITE, stroke=TB, pants=WHITE, hair=(20, 15, 10), trim=TB)
CHARS['rs'] = coach((215, 175, 140), TN, hair=(50, 40, 32), beard='stubble')
CHARS['pt'] = player('6', (235, 200, 175), TN, numcol=WHITE, stroke=TB, pants=WHITE, hair=(170, 130, 80), style='swoop')
CHARS['cw'] = player('1', (100, 65, 45), TN, numcol=WHITE, stroke=TB, pants=WHITE, hair=(20, 15, 10), trim=TB)
SCENES = [dict(k='intro', t=0.0, title='THE POPPER'), dict(k='bio', t=T(1), title='THE ROOKIE'), dict(k='zits', t=T(6), title='THE PROBLEM'),
 dict(k='eyes', t=T(11), title='THE COACH'), dict(k='pop', t=T(13), title='THE FIRST POP'), dict(k='hooked', t=T(16), title='HOOKED'),
 dict(k='daily', t=T(18), title='THE ROUTINE'), dict(k='tries', t=T(20), title='THE DEFENSE'), dict(k='keep', t=T(25), title='THE CYCLE'),
 dict(k='jar', t=T(27), title='THE JAR'), dict(k='clear', t=T(29), title='CLEAR SKIN'), dict(k='cam', t=T(33), title='THE NEXT TARGET'), dict(k='outro', t=T(34), title='YOU DECIDE')]
FIELD = stadium(TN, TB)
LR = lockerroom((30, 60, 110))
BG = dict(intro=LR, bio=FIELD, zits=grad((60, 60, 70), (30, 30, 40)), eyes=LR, pop=LR, hooked=FIELD, daily=LR, tries=LR, keep=FIELD, jar=office_bg(), clear=office_bg(), cam=FIELD, outro=FIELD)
ZITS = [(330, 455), (360, 495), (305, 490), (570, 455), (540, 495), (595, 490), (325, 425), (575, 425)]
def zits(d, cx, fb, sc, t, n=8, start=0):
    for i, (zx, zy) in enumerate(ZITS[start:n]):
        x, y, S = sp(cx, fb, sc, zx, zy); r = (14 + abs(math.sin(t * 4 + i)) * 3) * S
        d.ellipse((x - r * 1.7, y - r * 1.7, x + r * 1.7, y + r * 1.7), fill=(205, 90, 90)); d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 235, 140), outline=(180, 70, 70), width=max(1, int(3 * S))); d.ellipse((x - r * 0.4, y - r * 0.6, x, y - r * 0.2), fill=WHITE)
def squeeze(d, cx, fb, sc):
    for s in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s * 235, 430); d.ellipse((x - 50 * S, y - 60 * S, x + 50 * S, y + 60 * S), fill=(215, 175, 140), outline=(20, 20, 20), width=max(2, int(5 * S)))
def splat(d, x0, y0, x1, y1, f):
    x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - math.sin(f * 3.14) * 150; d.ellipse((x - 18, y - 14, x + 18, y + 14), fill=(250, 235, 140), outline=(180, 160, 80), width=3)
def mag(d, x, y, s=1.0):
    d.ellipse((x - 60 * s, y - 60 * s, x + 60 * s, y + 60 * s), fill=(200, 230, 250), outline=(40, 40, 40), width=int(10 * s)); d.line((x + 42 * s, y + 42 * s, x + 120 * s, y + 120 * s), fill=(90, 60, 30), width=int(18 * s))
def jar(d, x, y, s=1.0):
    d.rounded_rectangle((x - 80 * s, y - 110 * s, x + 80 * s, y + 90 * s), int(20 * s), fill=(230, 220, 140), outline=(20, 20, 20), width=6)
    d.rectangle((x - 70 * s, y - 135 * s, x + 70 * s, y - 105 * s), fill=(150, 150, 160), outline=(20, 20, 20), width=4); d.rectangle((x - 70 * s, y - 40 * s, x + 70 * s, y + 30 * s), fill=WHITE, outline=(20, 20, 20), width=3)
    text(d, (x, y - 5 * s), "TATE WK 9", F(FL, int(26 * s)), fill=(20, 20, 20), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'ct', 360, 0.66, mouth='o', eyes='wide'); zits(d, 360, FB, 0.66, t, 6); d = P(img, 'rs', 800, 0.62, mouth='laugh', arm_up=True)
        if t > 2.5: squeeze(d, 360, FB, 0.66); splat(d, 300, 1300, 60, 900, ((t - 2.5) * 0.8) % 1); text(d, (600, 1000), "POP!", F(FL, 90), fill=(250, 235, 140), stroke=10)
        label(d, "SALEH: PIMPLE POPPER", WHITE, 880, 76)
    elif k == 'bio':
        d = P(img, 'ct', 770, mouth='smile'); zits(d, 770, FB, 0.62, t, 4)
        card(d, t, [(T(1), "CARNELL TATE"), (T(2), "TITANS WR"), (T(3), "#14"), (T(4), "4TH OVERALL"), (T(5), "'GIVING UP THE BANK'")], hl=TB, size=42, gap=72)
    elif k == 'zits':
        n = 2 if t < T(7) else 8
        d = P(img, 'ct', 540, 1.5, fb=FB + 650, mouth='flat', eyes='side_l'); zits(d, 540, FB + 650, 1.5, t, n)
        label(d, step(t, [(T(6), "A PROBLEM"), (T(7), "CHEEKS: COVERED"), (T(8), "BIG ONES"), (T(9), "SHINY"), (T(10), "YELLOW ON TOP")]), (250, 235, 140), 1780, 90)
    elif k == 'eyes':
        d = P(img, 'ct', 300, 0.55, mouth='flat'); zits(d, 300, FB, 0.55, t); d = P(img, 'rs', 760, 0.66, mouth='laugh', eyes='wide')
        if t >= T(12):
            x, y, S = sp(760, FB, 0.66, 450, 330)
            for s in (-1, 1):
                for j in range(6): a = j * 1.05 + t * 3; d.line((x + s * 80 * S, y, x + s * 80 * S + math.cos(a) * 60, y + math.sin(a) * 60), fill=(255, 230, 80), width=6)
        label(d, "DAY ONE" if t < T(12) else "HIS EYES LIGHT UP", WHITE, 880, 84)
    elif k == 'pop':
        d = P(img, 'ct', 540, 1.4, fb=FB + 600, mouth='o', eyes='wide'); zits(d, 540, FB + 600, 1.4, t, 8, 1); squeeze(d, 540, FB + 600, 1.4)
        if t >= T(14):
            text(d, (540, 1650), "POP!", F(FL, 140), fill=(250, 235, 140), stroke=12)
            if t >= T(15):
                img2 = img; d = P(img, 'pt', 900, 0.45, fb=FB + 30, angle=-20 if t > T(15) + 1.2 else 0, mouth='o', eyes='wide'); splat(d, 400, 1300, 900, 1450, min(1, (t - T(15)) * 0.8))
                label(d, "...HITS THE PUNTER", WHITE, 1780, 76)
    elif k == 'hooked':
        d = P(img, 'rs', 540, 0.68, mouth='laugh', eyes='angry', headset=True, arm_up=True)
        label(d, "SALEH: HOOKED" if t < T(17) else "ALL GAS. NO BRAKE.", TR if t >= T(17) else WHITE, 900, 90)
    elif k == 'daily':
        if t < T(19):
            d = P(img, 'rs', 540, 0.64, mouth='smug', arm_up=True); x, y, S = sp(540, FB, 0.64, 600, 250); mag(d, x, y - 40, 0.8)
            x, y, S = sp(540, FB, 0.64, 300, 840); d.rounded_rectangle((x - 70, y - 30, x + 30, y + 30), 10, fill=WHITE, outline=(20, 20, 20), width=4); stink(d, x - 20, y - 40, t, (240, 240, 240))
            label(d, "EVERY MORNING: TOWEL + MAGNIFIER", WHITE, 900, 60)
        else:
            img = FIELD.copy(); d = ImageDraw.Draw(img); x = 1000 - ((t - T(19)) * 400) % 700; d = P(img, 'rs', x, 0.6, angle=-12, mouth='yell', eyes='wide', headset=True); speedlines(d, x + 150, 1400, t)
            label(d, "EVERY TIMEOUT: ONE MORE POP", WHITE, 900, 64)
    elif k == 'tries':
        mask = t >= T(23); d = P(img, 'ct', 540, 0.7, mouth='flat', eyes='side_r')
        if not mask: zits(d, 540, FB, 0.7, t, 8)
        x, y, S = sp(540, FB, 0.7, 450, 330)
        if mask:
            d.ellipse((x - 205 * S, y - 210 * S, x + 205 * S, y + 210 * S), fill=(40, 40, 50), outline=(20, 20, 20), width=6)
            for s in (-1, 1): d.ellipse((x + s * 80 * S - 45 * S, y - 40 * S, x + s * 80 * S + 45 * S, y + 30 * S), fill=(110, 72, 50)); d.ellipse((x + s * 80 * S - 15 * S, y - 20 * S, x + s * 80 * S + 15 * S, y + 10 * S), fill=WHITE)
            if t >= T(24):
                d.ellipse((x - 150 * S, y + 50 * S, x - 50 * S, y + 150 * S), fill=(110, 72, 50)); zits(d, 540, FB, 0.7, t, 2, 0)
                d = P(img, 'rs', 900, 0.5, fb=FB + 20, mouth='smug', arm_up=True)
        label(d, step(t, [(T(20), "TATE TRIES EVERYTHING"), (T(21), "FACE WASH"), (T(22), "TOOTHPASTE"), (T(23), "A SKI MASK"), (T(24), "SALEH CUTS A HOLE")]), WHITE, 900, 76)
    elif k == 'keep':
        d = P(img, 'ct', 330, 0.6, mouth='flat'); zits(d, 330, FB, 0.6, t); d = P(img, 'rs', 780, 0.6, mouth='laugh'); squeeze(d, 330, FB, 0.6)
        if int(t * 2) % 2: text(d, (330, 1060), "POP!", F(FL, 80), fill=(250, 235, 140), stroke=10)
        label(d, "THEY KEEP COMING" if t < T(26) else "HE KEEPS POPPING", WHITE, 880, 84)
    elif k == 'jar':
        d = P(img, 'rs', 330, 0.62, mouth='smug'); jar(d, 780, 1650, 1.4)
        label(d, "THE JAR" if t < T(28) else "LABEL: 'TATE, WEEK 9'", (250, 235, 140), 900, 80)
    elif k == 'clear':
        if t < T(31):
            d = P(img, 'ct', 540, 1.4, fb=FB + 600, mouth='smile'); x, y, S = sp(540, FB + 600, 1.4, 360, 420)
            for j in range(4): a = j * 1.57 + t * 2; d.line((x + math.cos(a) * 30, y + math.sin(a) * 30, x + math.cos(a) * 70, y + math.sin(a) * 70), fill=WHITE, width=6)
            label(d, "CLEAR SKIN" if t < T(30) else "TOTALLY SMOOTH", WHITE, 1780, 90)
        else:
            img = Image.blend(img, Image.new('RGBA', (W, H), (0, 0, 0, 255)), 0.6); d = ImageDraw.Draw(img)
            d = P(img, 'rs', 400, 0.62, mouth='flat', eyes='sleep'); tears(d, 400, FB, 0.62, t); jar(d, 760, 1700, 1.0)
            label(d, "SALEH: DEVASTATED", WHITE, 900, 84)
    elif k == 'cam':
        d = P(img, 'cw', 540, 1.4, fb=FB + 600, mouth='smile'); x, y, S = sp(540, FB + 600, 1.4, 450, 400)
        r = 20 * S; d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE, outline=(200, 200, 200), width=4); d.ellipse((x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2), outline=TR, width=10)
        label(d, "CAM WARD: WHITEHEAD", WHITE, 1780, 84)
    elif k == 'outro':
        d = P(img, 'ct', 330, 0.55, mouth='o'); zits(d, 330, FB, 0.55, t); d = P(img, 'rs', 780, 0.55, mouth='laugh', arm_up=True)
        vote(d, "LET YOUR COACH POP YOUR PIMPLES?")
