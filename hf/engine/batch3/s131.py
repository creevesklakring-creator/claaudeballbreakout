T = lambda i: SENT[i][0]
HN = (3, 32, 47); HR = (167, 25, 48); BK = (20, 20, 20)
CHARS['wm'] = player('4', (95, 62, 44), HN, numcol=WHITE, stroke=HR, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', trim=HR)
CHARS['cj'] = player('7', (125, 84, 60), HN, numcol=WHITE, stroke=HR, pants=WHITE, hair=(20, 15, 10), style='short', beard='mustache', trim=HR)
CHARS['tm'] = player('12', (110, 72, 50), HN, numcol=WHITE, stroke=HR, pants=WHITE, hair=(20, 15, 10), style='short')
CHARS['tr'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='SALT ADDICTION'), dict(k='hot', t=T(1), title='A HOT DAY IN HOUSTON'), dict(k='lick1', t=T(3), title='THE FIRST LICK'),
 dict(k='more', t=T(7), title='HE CAME BACK'), dict(k='hide', t=T(10), title='THE HIDING SPOT'), dict(k='steam', t=T(11), title='EVERY DRIVE'),
 dict(k='sleeve', t=T(12), title='LONG SLEEVES'), dict(k='timer', t=T(15), title='THE TEAMMATES'), dict(k='tabs', t=T(16), title='THE TRAINERS'),
 dict(k='mid', t=T(17), title='MIDSEASON'), dict(k='extra', t=T(18), title='THE STRATEGY'), dict(k='outro', t=T(19), title='YOU DECIDE')]
FLD = stadium(HN, HR); BG = {s['k']: FLD for s in SCENES}
def WM(img, x, sc=0.6, fb=None, t=0, tongue=None, **kw):
    fb = FB if fb is None else fb; dread_hair(ImageDraw.Draw(img), x, fb, sc, t, length=230, n=11, col=(28, 20, 12)); d = P(img, 'wm', x, sc, fb=fb, **kw)
    if tongue is not None:
        mx, my, S = sp(x, fb, sc, 450, 470); L = tongue
        d.rounded_rectangle((mx, my - 16 * S, mx + L, my + 16 * S), int(16 * S), fill=(235, 110, 130), outline=BK, width=max(2, int(4 * S)))
    return d
def CJ(img, x, sc=0.6, fb=None, t=0, wet=True, key='cj', **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw)
    if wet: sweat(d, x, fb, sc, t)
    return d
def steam(d, x, y, t):
    for i in range(4):
        xx = x - 120 + i * 80; yy = y - ((t * 90 + i * 40) % 140)
        d.arc((xx - 20, yy - 40, xx + 20, yy + 40), 270, 90, fill=(235, 235, 240), width=7)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = WM(img, 330, 0.6, t=t, tongue=150 + math.sin(t * 8) * 30, mouth='o'); CJ(img, 760, 0.6, t=t, mouth='flat', eyes='wide'); d = ImageDraw.Draw(img); label(d, "WOODY MARKS. CJ STROUD.", WHITE, 880, 74)
    elif k == 'hot':
        d.ellipse((860, 960, 1000, 1100), fill=(255, 210, 60))
        if t < T(2) + 3.5: d = WM(img, 540, 0.62, t=t, mouth='o', eyes='sleep'); label(d, "NUMBER 4 IS GASSED", WHITE, 880, 84)
        else: d = WM(img, 300, 0.6, t=t, mouth='smile'); CJ(img, 760, 0.6, t=t, mouth='flat'); d = ImageDraw.Draw(img); label(d, "NUMBER 7 IS DRIPPING", WHITE, 880, 84)
    elif k == 'lick1':
        lk = t >= T(4) + 1.4
        d = WM(img, 380, 0.6, t=t, tongue=170 if lk else None, mouth='o' if lk else 'smug'); CJ(img, 740, 0.6, t=t, mouth='flat' if t < T(5) else 'o', eyes='wide' if t >= T(5) else 'normal'); d = ImageDraw.Draw(img)
        if t < T(4): label(d, "HE NEEDS SALT", WHITE, 880, 96)
        elif t < T(5): label(d, "THE ELBOW", WHITE, 880, 100)
        elif t < T(6): label(d, "STROUD FREEZES", WHITE, 880, 96)
        else: bubble(d, 380, 960, 520, 120, "TASTES LIKE A\nSPORTS DRINK", 44)
    elif k == 'more':
        part = "THE FOREHEAD" if t < T(8) else ("THE FOREARMS" if t < T(9) else "THE BACK OF THE HANDS")
        d = WM(img, 380, 0.6, fb=FB - (60 if t < T(8) else 0), t=t, tongue=170 + math.sin(t * 10) * 15, mouth='o'); CJ(img, 740, 0.6, t=t, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); label(d, part, WHITE, 880, 96)
    elif k == 'hide':
        d = CJ(img, 760, 0.55, fb=1880, t=t, mouth='o', eyes='wide'); d.rounded_rectangle((560, 1300, 900, 1880), 30, fill=(250, 140, 30), outline=BK, width=8)
        d.rectangle((540, 1280, 920, 1340), fill=WHITE, outline=BK, width=6); WM(img, 280, 0.58, t=t, mouth='smug'); d = ImageDraw.Draw(img); label(d, "MARKS FOUND HIM", WHITE, 880, 86)
    elif k == 'steam':
        d = CJ(img, 700, 0.6, t=t, mouth='flat'); steam(d, 700, 1150, t); WM(img, 300, 0.58, t=t, mouth='smug'); d = ImageDraw.Draw(img); label(d, "A WARM BODY. A WAITING MARKS.", WHITE, 880, 66)
    elif k == 'sleeve':
        d = CJ(img, 740, 0.6, t=t, mouth='smug' if t < T(13) else 'o')
        for sx in (-1, 1):
            ax, ay, S = sp(740, FB, 0.6, 450 + sx * 215, 760); d.rounded_rectangle((ax - 38 * S, ay - 120 * S, ax + 38 * S, ay + 150 * S), int(20 * S), fill=HN, outline=BK, width=4)
        if t >= T(14): WM(img, 380, 0.6, t=t, tongue=170, mouth='o'); d = ImageDraw.Draw(img)
        label(d, "LONG SLEEVES IN SEPTEMBER" if t < T(13) else ("IT DID NOT WORK" if t < T(14) else "HE LICKS THE SLEEVES"), WHITE, 880, 74)
    elif k == 'timer':
        d = P(img, 'tm', 220, 0.5, fb=1880, mouth='laugh', arm_up=True); d.rounded_rectangle((300, 1170, 380, 1260), 12, fill=(60, 60, 70), outline=BK, width=4)
        x = 820 - ((t - T(15)) * 200) % 400; WM(img, x, 0.52, fb=1880, t=t, mouth='o'); CJ(img, 900, 0.52, fb=1880, t=t, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        counter(d, f"TIME TO STROUD: {max(0.8, 3.0 - (t - T(15)) * 0.4):.1f} SEC", (255, 200, 60), 1000)
    elif k == 'tabs':
        d = P(img, 'tr', 320, 0.58, mouth='smile', arm_up=True)
        for i in range(3): d.ellipse((480 + i * 50, 1190, 520 + i * 50, 1230), fill=WHITE, outline=BK, width=3)
        WM(img, 780, 0.6, t=t, mouth='flat'); d = ImageDraw.Draw(img); bubble(d, 780, 980, 480, 120, "DOESN'T HIT\nTHE SAME", 46)
    elif k == 'mid':
        if t < T(17) + 3: x = 250 + (t - T(17)) * 160; d = WM(img, x, 0.6, t=t, mouth='laugh'); speedlines(d, x, 1450, t); label(d, "FASTER THAN EVER", WHITE, 880, 90)
        else: d = CJ(img, 540, 0.62, t=t, mouth='flat', eyes='wide'); board(d, [("MOST HYDRATED", WHITE), ("MOST NERVOUS", (255, 200, 60))], 900)
    elif k == 'extra':
        d = CJ(img, 700, 0.6, t=t, mouth='smug'); sweat(d, 700, FB, 0.6, t + 0.3); sweat(d, 690, FB, 0.6, t + 0.6); WM(img, 320, 0.58, t=t, tongue=150, mouth='o'); d = ImageDraw.Draw(img)
        label(d, "SWEATING EXTRA. ON PURPOSE.", WHITE, 880, 74)
    elif k == 'outro':
        d = WM(img, 330, 0.6, t=t, tongue=150, mouth='o'); CJ(img, 760, 0.6, t=t, mouth='flat'); d = ImageDraw.Draw(img); vote2(d, "SHOULD THE TEXANS BOTTLE IT?", "YES", "NO")
