T = lambda i: SENT[i][0]
CN = (11, 22, 42); CO = (200, 56, 3)
CHARS['cw'] = player('18', (125, 85, 60), CN, numcol=WHITE, stroke=CO, beard='stubble', trim=CO)
CHARS['cwr'] = player('18', (170, 80, 60), CN, numcol=WHITE, stroke=CO, beard='stubble', trim=CO)
CHARS['ol'] = player('75', (220, 180, 150), CN, numcol=WHITE, stroke=CO, big=True, beard='full', trim=CO)
CHARS['bj'] = coach((232, 196, 170), CN, hair=(110, 80, 50))
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
CHARS['eq'] = civ((200, 160, 130))
SCENES = [dict(k='intro', t=0.0, title='MENOPAUSE STRENGTH'), dict(k='cw', t=T(1), title='THE QB'), dict(k='flash', t=T(5), title='TUESDAY'),
 dict(k='mad', t=T(10), title='THE STRENGTH'), dict(k='feats', t=T(14), title='FEATS'), dict(k='throw', t=T(17), title='THE ARM'),
 dict(k='plan', t=T(19), title='THE PLAYBOOK'), dict(k='nails', t=T(22), title='NAIL CARE'), dict(k='mood', t=T(24), title='MOOD SWINGS'),
 dict(k='end', t=T(26), title='UNDEFEATED'), dict(k='outro', t=T(28), title='YOU DECIDE')]
FIELD = stadium(CN, CO); LOCK = lockerroom((20, 30, 60))
BG = dict(intro=FIELD, cw=FIELD, flash=FIELD, mad=FIELD, feats=FIELD, throw=FIELD, plan=office_bg(), nails=LOCK, mood=FIELD, end=hotel_bg(), outro=FIELD)
def nails(d, cx, fb, sc, chipped=False):
    for s in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s * 140, 840)
        for i in range(3): d.ellipse((x - 18 * S + i * 14 * S, y + 16 * S, x - 8 * S + i * 14 * S, y + 28 * S), fill=(220, 40, 160) if not (chipped and i % 2) else (240, 210, 190))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'ol', 540, 0.4, fb=1200, angle=15, mouth='o', eyes='wide'); d = P(img, 'cwr', 540, mouth='yell', eyes='angry', arm_up=True); heat(d, 540, FB, 0.62, t)
        label(d, "HOT FLASH STRENGTH", (255, 120, 60), 1500, 72)
    elif k == 'cw':
        d = P(img, 'cw', 760, mouth='smile', arm_up=t >= T(4)); 
        if t >= T(4): nails(d, 760, FB, 0.62)
        card(d, t, [(T(1), "CALEB WILLIAMS"), (T(2), "BEARS QB"), (T(3), "#18"), (T(4), "PAINTED NAILS")], hl=(230, 80, 180))
    elif k == 'flash':
        hot = t >= T(6)
        d = P(img, 'cwr' if hot else 'cw', 540, mouth='o' if hot else 'smile', eyes='wide' if hot else 'normal')
        if hot: heat(d, 540, FB, 0.62, t)
        if t >= T(7): sweat(d, 540, FB, 0.62, t, n=8)
        if t >= T(8): x, y, S = sp(540, FB, 0.62, 450, 330); d.chord((x - 220 * S, y - 200 * S, x + 220 * S, y + 120 * S), 0, 360, fill=(230, 235, 240))
        label(d, step(t, [(T(5), "TUESDAY PRACTICE"), (T(6), "FACE: BURNING"), (T(7), "SWEAT POURING"), (T(8), "VISOR: FOGGED"), (T(9), "HOT FLASH")]), WHITE, 980, 76)
    elif k == 'mad':
        d = P(img, 'cwr', 540, 0.62 + (0.08 if t >= T(12) else 0), mouth='yell', eyes='angry', arm_up=t >= T(12)); heat(d, 540, FB, 0.62, t)
        label(d, step(t, [(T(10), "SOMETHING WEIRD"), (T(11), "HE GETS MAD"), (T(12), "HE GETS STRONG"), (T(13), "MOM-LIFTS-A-CAR STRONG")]), (255, 120, 60), 980, 70)
    elif k == 'feats':
        f = step(t, [(T(14), 0), (T(15), 1), (T(16), 2)])
        d = P(img, 'cwr', 540 if f != 2 else 380, mouth='yell', eyes='angry', arm_up=True); heat(d, 540, FB, 0.62, t)
        if f == 0:
            for s in (-1, 1): d.rounded_rectangle((540 + s * 220 - 60, 1350 + s * 40, 540 + s * 220 + 60, 1600 + s * 40), 30, fill=(200, 60, 40), outline=(20, 20, 20), width=6)
            rip(d, 540, 1450, t)
        elif f == 1: cooler(d, 540, 1000, 1.0, col=(255, 140, 20))
        else:
            fy = 1500 - min(1, (t - T(16)) / 1.2) * 600; d = P(img, 'ol', 760, 0.5, fb=fy + 400, angle=-60, mouth='yell', eyes='wide')
        label(d, ["DUMMY: RIPPED", "BENCH PRESS: COOLER", "LEFT TACKLE: IN THE STANDS"][f], WHITE, 900 if f == 1 else 980, 66)
    elif k == 'throw':
        if t < T(18): d = P(img, 'cwr', 330, mouth='yell', arm_up=True); ball(img, 330 + (t - T(17)) * 500, 1100 - (t - T(17)) * 200, 1.0, -20); d = ImageDraw.Draw(img); label(d, "10 YARD PASS...", WHITE, 980, 80)
        else:
            d.polygon([(700, 1150), (780, 1110), (860, 1150), (780, 1170)], fill=WHITE, outline=(120, 120, 130)); d.polygon([(780, 1170), (800, 1220), (760, 1220)], fill=(250, 180, 40))
            ball(img, 780, 1180, 1.0, 40); d = ImageDraw.Draw(img); rip(d, 780, 1160, t); label(d, "90 YARDS. SEAGULL: HIT", WHITE, 980, 68)
    elif k == 'plan':
        d = P(img, 'bj', 760, 0.6, mouth='smug', eyes='side_l')
        d.rectangle((120, 1000, 520, 1400), fill=WHITE, outline=(20, 20, 20), width=6)
        if t < T(21):
            text(d, (320, 1080), "PLAY 1:", F(FL, 40), fill=(20, 20, 20), stroke=0); text(d, (320, 1160), "GIVE CALEB", F(FL, 36), fill=CO, stroke=0); text(d, (320, 1220), "THE BALL", F(FL, 36), fill=CO, stroke=0); text(d, (320, 1300), "+ HOT FLASH", F(FL, 36), fill=(255, 80, 40), stroke=0)
        else:
            img = FIELD.copy(); d = ImageDraw.Draw(img)
            for i in range(5): d = P(img, 'ol', 260 + i * 130, 0.32, fb=1450, mouth='o', eyes='wide')
            d = P(img, 'cwr', 540, 0.62, mouth='yell', eyes='angry', arm_up=True); heat(d, 540, FB, 0.62, t)
            label(d, "4TH & GOAL: ALL FIVE", WHITE, 960, 72)
    elif k == 'nails':
        d = P(img, 'cw', 330, 0.62, mouth='flat', eyes='side_r', arm_up=True); nails(d, 330, FB, 0.62, chipped=t < T(23))
        if t >= T(23): d = P(img, 'eq', 800, 0.5, mouth='flat', eyes='side_l'); x, y, S = sp(800, FB, 0.5, 600, 260); d.rectangle((x - 10, y - 50, x + 10, y), fill=(220, 40, 160))
        label(d, "NAILS: CHIPPED" if t < T(23) else "HALFTIME REPAINT", WHITE, 980, 76)
    elif k == 'mood':
        hug = t >= T(25) + 1.4
        d = P(img, 'ref', 780 if not hug else 640, 0.6, mouth='o', eyes='wide'); d = P(img, 'cwr', 300 if not hug else 470, mouth='yell', eyes='angry' if not hug else 'sleep', arm_up=hug)
        if hug: tears(d, 470, FB, 0.62, t)
        label(d, "*SCREAMING*" if not hug else "*HUG + SOB*", WHITE, 980, 84)
    elif k == 'end':
        if t < T(27): img = FIELD.copy(); d = P(img, 'cw', 540, mouth='laugh', arm_up=True); counter(d, "RECORD: 17-0")
        else:
            d.rectangle((100, 1450, 980, 1650), fill=(240, 240, 250), outline=(120, 120, 140), width=6); d = P(img, 'cw', 540, 0.55, fb=1700, angle=90, mouth='o', eyes='sleep')
            x = 820; d.ellipse((x - 60, 1350, x + 60, 1470), outline=(60, 60, 70), width=6)
            for i in range(3): a = t * 20 + i * 2.09; d.polygon([(x, 1410), (x + math.cos(a) * 55, 1410 + math.sin(a) * 55), (x + math.cos(a + 0.6) * 55, 1410 + math.sin(a + 0.6) * 55)], fill=(120, 200, 255))
            label(d, "SLEEPS WITH A FAN", WHITE, 960, 80)
    elif k == 'outro':
        d = P(img, 'cwr', 540, 0.5, fb=FB + 60, mouth='yell', arm_up=True); heat(d, 540, FB + 60, 0.5, t); vote(d, "MENOPAUSE FOR SUPER STRENGTH?")
