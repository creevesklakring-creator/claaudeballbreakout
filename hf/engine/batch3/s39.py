T = lambda i: SENT[i][0]
NAVY = (0, 34, 68); GRN = (105, 190, 40)
CHARS['sd'] = player('14', (236, 202, 176), NAVY, numcol=WHITE, stroke=GRN, hair=(90, 60, 35), style='swoop', beard='stubble', trim=GRN)
CHARS['sdr'] = player('14', (240, 130, 110), NAVY, numcol=WHITE, stroke=GRN, hair=(90, 60, 35), style='swoop', beard='stubble', trim=GRN)
CHARS['ctr'] = player('61', (200, 160, 130), NAVY, numcol=WHITE, stroke=GRN, big=True, beard='full', trim=GRN)
CHARS['mm'] = coach((230, 195, 170), NAVY, hair=(60, 45, 30))
CHARS['maid'] = civ((150, 105, 80), hair=(30, 20, 15), style='swoop')
SCENES = [dict(k='intro', t=0.0, title='PLAYOFF MENOPAUSE'), dict(k='sd', t=T(1), title='THE QB'), dict(k='wc', t=T(6), title='WILD CARD'),
 dict(k='night', t=T(12), title='NIGHT SWEATS'), dict(k='mood', t=T(15), title='MOOD SWINGS'), dict(k='cool', t=T(19), title='COOLING SYSTEM'),
 dict(k='works', t=T(24), title='NFC CHAMPIONSHIP'), dict(k='outro', t=T(28), title='YOU DECIDE')]
FIELD = stadium(NAVY, GRN)
BG = dict(intro=FIELD, sd=FIELD, wc=FIELD, night=hotel_bg(), mood=FIELD, cool=FIELD, works=FIELD, outro=FIELD)
def fan(d, x, y, t, s=1.0):
    d.ellipse((x - 50 * s, y - 50 * s, x + 50 * s, y + 50 * s), outline=(60, 60, 70), width=6)
    for i in range(3):
        a = t * 20 + i * 2.09; d.polygon([(x, y), (x + math.cos(a) * 45 * s, y + math.sin(a) * 45 * s), (x + math.cos(a + 0.6) * 45 * s, y + math.sin(a + 0.6) * 45 * s)], fill=(120, 200, 255))
def towel(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 560); d.rounded_rectangle((x - 140 * S, y - 25 * S, x + 140 * S, y + 25 * S), int(10 * S), fill=(240, 250, 255), outline=(150, 180, 200), width=4)
def ice(d, x, y):
    d.rounded_rectangle((x - 60, y - 40, x + 60, y + 40), 14, fill=(220, 240, 255), outline=(120, 160, 200), width=5)
    for i in range(4): d.rectangle((x - 40 + i * 22, y - 15, x - 26 + i * 22, y + 1), fill=WHITE, outline=(150, 190, 220))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'sdr', 540, mouth='yell', eyes='wide'); heat(d, 540, FB, 0.62, t); sweat(d, 540, FB, 0.62, t)
        x, y, S = sp(540, FB, 0.62, 450, 330); fan(d, x + 180, y, t, 0.8)
        label(d, "HOT FLASH", (255, 120, 60), 960, 100)
    elif k == 'sd':
        hot = t >= T(5)
        d = P(img, 'sdr' if hot else 'sd', 760, mouth='o' if hot else 'smile', eyes='wide' if hot else 'normal')
        if hot: heat(d, 760, FB, 0.62, t)
        card(d, t, [(T(1), "SAM DARNOLD"), (T(2), "SEAHAWKS QB #14"), (T(3), "SUPER BOWL CHAMP"), (T(4), "SAW GHOSTS"), (T(5), "NOW: HOT FLASHES")], hl=(255, 120, 60), size=44, gap=72)
    elif k == 'wc':
        hot = t >= T(8)
        if t < T(11):
            d = P(img, 'sdr' if hot else 'sd', 540, mouth='yell' if hot else 'flat', eyes='wide', arm_up=t >= T(10))
            if hot: heat(d, 540, FB, 0.62, t)
            if t >= T(9): sweat(d, 540, FB, 0.62, t, n=9)
            if t >= T(10):
                x, y, S = sp(540, FB, 0.62, 600, 260); d.rectangle((x - 50 + math.sin(t * 20) * 30, y - 80, x + 50 + math.sin(t * 20) * 30, y + 40), fill=WHITE, outline=(20, 20, 20), width=4)
            label(d, step(t, [(T(6), "WILD CARD ROUND"), (T(7), "3RD QUARTER"), (T(8), "FACE: BRIGHT RED"), (T(9), "SWEAT EVERYWHERE"), (T(10), "*FANNING*")]), WHITE, 980, 70)
        else:
            cooler(d, 820, 1650, 1.1, col=(255, 140, 20)); d = P(img, 'sdr', 520, mouth='smile', eyes='sleep')
            ball(img, 100 + (t - T(11)) * 60, 1000, 1.0, int(t * 200)); d = ImageDraw.Draw(img)
            label(d, "THROWN AWAY ON PURPOSE", WHITE, 960, 64)
    elif k == 'night':
        d.rectangle((100, 1450, 980, 1650), fill=(240, 240, 250), outline=(120, 120, 140), width=6)
        d = P(img, 'sdr', 540, 0.55, fb=1700, angle=90, mouth='o', eyes='sleep')
        for i in range(10): ph = (t * 0.8 + i / 10) % 1; d.ellipse((150 + i * 80, 1500 + ph * 300, 170 + i * 80, 1530 + ph * 300), fill=(170, 210, 250))
        if t < T(14):
            n = min(4, int((t - T(12)) / 0.8) + 1); counter(d, f"MATTRESSES SOAKED: {n}", (120, 190, 250), y0=860, w=860)
        else:
            d = P(img, 'maid', 880, 0.5, mouth='flat', eyes='angry'); d.rectangle((760, 1100, 1000, 1250), fill=WHITE, outline=(20, 20, 20), width=4)
            text(d, (880, 1175), "COMPLAINT", F(FA, 34), fill=(200, 40, 40), stroke=0)
            label(d, "HOUSEKEEPING: FURIOUS", WHITE, 900, 66)
    elif k == 'mood':
        yell = t < T(17) or t >= T(18)
        d = P(img, 'ctr', 790, 0.6, mouth='o', eyes='wide'); d = P(img, 'sdr', 300 if yell else 560, 0.62, mouth='yell' if yell else 'yell', eyes='angry' if yell else 'sleep', arm_up=not yell)
        if not yell: tears(d, 560, FB, 0.62, t)
        label(d, step(t, [(T(15), "MOOD SWINGS"), (T(16), "\"STOP BREATHING!\""), (T(17), "*HUG + SOB*"), (T(18), "\"STOP BREATHING!!\"")]), WHITE, 980, 76)
    elif k == 'cool':
        d = P(img, 'mm', 880, 0.5, mouth='flat', eyes='side_l', headset=True)
        d = P(img, 'sdr', 470, mouth='o' if t < T(22) else 'yell', eyes='wide', arm_up=t >= T(22)); towel(d, 470, FB, 0.62)
        if t >= T(20): x, y, S = sp(470, FB, 0.62, 450, 330); fan(d, x + 170, y + 20, t, 0.7)
        if t >= T(21):
            n = min(6, int((t - T(21)) * 3) + 1)
            for i in range(n): ice(d, 90 + (i % 3) * 140, 1700 - (i // 3) * 90)
        if t >= T(22) and t < T(23): bubble(d, 470, 960, 620, 120, "IS IT HOT IN HERE?", 48)
        elif t >= T(23): label(d, "IT'S JUST HIM", (255, 120, 60), 980, 84)
        else: label(d, step(t, [(T(19), "COLD TOWEL: EVERY SNAP"), (T(20), "MINI FAN"), (T(21), "6 BAGS OF ICE")]), WHITE, 980, 66)
    elif k == 'works':
        if t < T(27):
            d = P(img, 'sdr', 540, mouth='yell', eyes='angry', arm_up=True); heat(d, 540, FB, 0.62, t)
            x, y, S = sp(540, FB, 0.62, 600, 290); ball(img, x + 20, y - 130, 1.2, -30); d = ImageDraw.Draw(img)
            label(d, step(t, [(T(24), "IT WORKS"), (T(25), "INTs: ZERO"), (T(26), "EVERYONE = ENEMY")]), WHITE, 980, 80)
        else:
            if t < T(27) + 2.4:
                d = P(img, 'sdr', 540, mouth='laugh', arm_up=True)
                n = min(5, int((t - T(27)) / 0.4) + 1); counter(d, f"TD PASSES: {n}")
            else:
                bench(d); d = P(img, 'sd', 540, mouth='o', eyes='sleep'); text(d, (700, 1150), "Z z z", F(FL, 80), fill=WHITE, stroke=8)
                label(d, "NAP TIME", WHITE, 960, 84)
    elif k == 'outro':
        d = P(img, 'sdr', 540, 0.5, fb=FB + 60, mouth='o', eyes='wide'); heat(d, 540, FB + 60, 0.5, t); vote(d, "QB THROUGH MENOPAUSE?")
