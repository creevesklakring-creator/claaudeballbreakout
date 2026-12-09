T = lambda i: SENT[i][0]
EG = (0, 76, 84); ES = (165, 172, 175); SKM = (150, 100, 70); BLU = (120, 140, 195)
CHARS['jm68'] = player('68', SKM, EG, numcol=WHITE, stroke=(20, 20, 20), pants=WHITE, hair=(20, 15, 10), style='short', beard='full', big=True, trim=ES)
CHARS['jml'] = coach(SKM, SKM, hair=(20, 15, 10), style='short', beard='full', pants=EG)
CHARS['jmb'] = coach(BLU, BLU, hair=(20, 15, 10), style='short', beard='full', pants=EG)
CHARS['ns'] = coach((235, 200, 175), EG, hair=(40, 30, 20), style='short', beard='stubble', pants=(40, 40, 45))
CHARS['ref'] = civ((225, 190, 160), hair=(100, 80, 60), outfit='ref')
CHARS['gas'] = civ((235, 200, 175), hair=(150, 110, 60), style='short', beard='stubble', outfit='shirt')
for i, sk in enumerate([(110, 72, 50), (235, 200, 175), (190, 140, 105)]):
    CHARS['et%d' % i] = player(str(20 + i * 9), sk, EG, numcol=WHITE, stroke=(20, 20, 20), pants=WHITE, trim=ES)
CHARS['de'] = player('97', (110, 72, 50), WHITE, numcol=(150, 30, 30), stroke=(150, 30, 30), pants=(150, 30, 30), big=True, beard='stubble', trim=(150, 30, 30))
SCENES = [dict(k='intro', t=0.0, title='THE LIPO'), dict(k='big', t=T(1), title='BEFORE'), dict(k='clinic', t=T(3), title='THE CLINIC'),
 dict(k='shred', t=T(5), title='AFTER'), dict(k='mog', t=T(9), title='THE MOGGING'), dict(k='mog2', t=T(11), title='NOBODY IS SAFE'),
 dict(k='stare', t=T(14), title='PRE-SNAP'), dict(k='cold', t=T(15), title='THE PROBLEM'), dict(k='outro', t=T(18), title='YOU DECIDE')]
FIELD = stadium(EG, ES); LOCK = lockerroom((0, 60, 66)); CL = clinic_bg()
def gas_bg():
    im = grad((240, 170, 110), (250, 210, 160)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(90, 90, 95)); d.rectangle((40, 900, 1040, 960), fill=(200, 40, 40))
    for x in (200, 880): d.rectangle((x - 20, 960, x + 20, 1500), fill=(220, 220, 220))
    d.rounded_rectangle((470, 1150, 610, 1500), 14, fill=(230, 230, 235), outline=(20, 20, 20), width=5); return im
def snowfield():
    im = stadium(EG, ES); d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 1000), fill=(140, 150, 165)); d.rectangle((0, 1560, W, H), fill=(235, 240, 245)); return im
GAS = gas_bg(); SNF = snowfield()
BG = dict(intro=FIELD, big=FIELD, clinic=CL, shred=CL, mog=LOCK, mog2=FIELD, stare=FIELD, cold=SNF, outro=FIELD)
def abs_(d, cx, fb, sc, t=0, veins=False, heart=False, sk=SKM):
    sh = tuple(int(v * 0.72) for v in sk); _, _, S = sp(cx, fb, sc, 0, 0); w = max(2, int(5 * S))
    for s2 in (-1, 1):
        x0, y0, _ = sp(cx, fb, sc, 450 + s2 * 10, 610); x1, y1, _ = sp(cx, fb, sc, 450 + s2 * 120, 700); d.arc((min(x0, x1), y0 - (y1 - y0), max(x0, x1), y1), 0, 180, fill=sh, width=w * 2)
        for r in range(3):
            x0, y0, _ = sp(cx, fb, sc, 450 + s2 * 8 if s2 > 0 else 450 - 68, 730 + r * 55); d.rounded_rectangle((x0, y0, x0 + 60 * S * 1.25 * 0.8, y0 + 45 * S * 1.25 * 0.8), int(10 * S), outline=sh, width=w)
    if veins:
        for s2 in (-1, 1):
            pts = [sp(cx, fb, sc, 450 + s2 * (140 + math.sin(i * 1.7) * 14), 600 + i * 40)[:2] for i in range(6)]; d.line(pts, fill=(110, 60, 70), width=max(2, int(6 * S)), joint='curve')
    if heart:
        x, y, _ = sp(cx, fb, sc, 510, 690); r = (22 + 8 * max(0, math.sin(t * 9))) * S
        d.ellipse((x - r, y - r, x + r * 0.2, y + r * 0.8), fill=(200, 60, 70)); d.ellipse((x - r * 0.2, y - r, x + r, y + r * 0.8), fill=(200, 60, 70)); d.polygon([(x - r, y), (x + r, y), (x, y + r * 1.4)], fill=(200, 60, 70))
def JL(img, x, sc=0.62, fb=None, t=0, veins=True, heart=False, key='jml', **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw); abs_(d, x, fb, sc, t, veins, heart, CHARS[key]['skin']); return d
def pool(d, x, y, s=1.0):
    d.ellipse((x - 200 * s, y - 60 * s, x + 200 * s, y + 60 * s), fill=(80, 170, 230), outline=(20, 20, 20), width=6); d.ellipse((x - 170 * s, y - 45 * s, x + 170 * s, y + 35 * s), fill=(250, 225, 120))
def mascot(img, x, fb, t):
    d = ImageDraw.Draw(img); bob = math.sin(t * 4) * 10
    d.ellipse((x - 170, fb - 520 + bob, x + 170, fb - 120 + bob), fill=(120, 200, 110), outline=(20, 20, 20), width=7)
    for s2 in (-1, 1): d.ellipse((x + s2 * 60 - 40, fb - 440 + bob, x + s2 * 60 + 40, fb - 360 + bob), fill=WHITE, outline=(20, 20, 20), width=5); d.ellipse((x + s2 * 60 - 14, fb - 410 + bob, x + s2 * 60 + 14, fb - 380 + bob), fill=(20, 20, 20))
    d.rectangle((x - 80, fb - 130, x - 30, fb), fill=(120, 200, 110), outline=(20, 20, 20), width=5); d.rectangle((x + 30, fb - 130, x + 80, fb), fill=(120, 200, 110), outline=(20, 20, 20), width=5)
    tears(d, x, fb + 100, 0.5, t); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jm68', 260, 0.5, fb=1880, mouth='smug'); d = JL(img, 700, 0.66, t=t, mouth='smug', eyes='side_l', arm_up=True)
        label(d, "THE LEANEST MOGGER IN FOOTBALL", (120, 220, 230), 880, 70)
    elif k == 'big':
        d = P(img, 'jm68', 540, 0.7, mouth='smile'); board(d, [("6'8\"", WHITE), ("360 LBS", (120, 220, 230))], y0=820, w=560)
    elif k == 'clinic':
        if t < T(4): d = P(img, 'jm68', 380, 0.6, mouth='yell', arm_up=True); bubble(d, 380, 960, 560, 150, "\"TAKE IT ALL.\"", 60)
        else:
            pool(d, 280, 1700, 1.0); pool(d, 800, 1700, 1.0); label(d, "2 KIDDIE POOLS OF FAT", (250, 225, 120), 880, 80)
    elif k == 'shred':
        if t < T(8):
            d = JL(img, 540, 0.68, t=t, veins=t >= T(6), heart=t >= T(7), mouth='smug')
            label(d, step(t, [(T(5), "300 LBS. PURE MUSCLE."), (T(6), "EVERY VEIN VISIBLE"), (T(7), "VISIBLE HEARTBEAT")]), (120, 220, 230), 880, 76)
        else:
            d = JL(img, 540, 1.2, fb=FB + 480, t=t, mouth='flat', eyes='side_l'); x, y, S = mouthpt(540, FB + 480, 1.2)
            d.rounded_rectangle((x + 140, y - 40, x + 480, y + 160), 30, fill=WHITE, outline=(20, 20, 20), width=6); rip(d, x + 160, y + 60, t)
            label(d, "JAWLINE RIPPED THE PILLOWCASE", WHITE, 880, 68)
    elif k == 'mog':
        if t < T(10): d = JL(img, 540, 0.66, t=t, mouth='smug', arm_up=True); label(d, "HE STARTED MOGGING EVERYBODY", WHITE, 880, 70)
        else:
            for i, x in enumerate((140, 330, 940)): d = P(img, 'et%d' % i, x, 0.46, fb=1880, mouth='flat', eyes='sleep'); tears(d, x, 1880, 0.46, t + i)
            d = JL(img, 640, 0.62, t=t, mouth='smug', arm_up=True); counter(d, "TEAMMATES' CONFIDENCE: 0", (230, 70, 70), 860, 800)
    elif k == 'mog2':
        if t < T(12): d = P(img, 'ref', 820, 0.55, mouth='o', eyes='wide'); lab = "MOGGED THE REFS"
        elif t < T(13): d = mascot(img, 820, 1860, t); lab = "MOGGED THE MASCOT"
        else:
            img.paste(GAS); d = P(img, 'gas', 820, 0.55, mouth='o', eyes='wide'); d.rounded_rectangle((690, 1350, 960, 1450), 14, fill=WHITE, outline=(20, 20, 20), width=5); text(d, (825, 1400), "GYM PASS", F(FA, 40), fill=(20, 20, 20), stroke=0); lab = "GUY BOUGHT A GYM MEMBERSHIP"
        d = JL(img, 330, 0.64, t=t, mouth='smug', eyes='side_r', arm_up=True); label(d, lab, WHITE, 880, 74)
    elif k == 'stare':
        d = JL(img, 300, 0.62, t=t, mouth='flat', eyes='angry'); d = P(img, 'de', 790, 0.6, mouth='o', eyes='side_l')
        if t > T(14) + 2.5: bubble(d, 790, 960, 440, 150, "\"SORRY.\"", 60)
        else: label(d, "STARED UNTIL HE APOLOGIZED", WHITE, 880, 72)
    elif k == 'cold':
        snow(d, t); sh = math.sin(t * 50) * 6
        if t >= T(17): d = ImageDraw.Draw(img); x0, y0, S = sp(540, FB, 0.66, 250, 600); x1, y1, _ = sp(540, FB, 0.66, 650, 1060); d.polygon([(x0, y0), (x1, y0), (x1 + 60, y1), (x0 - 60, y1)], fill=(200, 40, 40), outline=(20, 20, 20))
        d = JL(img, 540 + sh, 0.66, t=t, key='jmb', mouth='flat', eyes='wide')
        if t >= T(17):
            for i in range(4): stink(d, (330, 400, 680, 750)[i], 1700, t + i * 0.3, (255, 150, 60))
        label(d, step(t, [(T(15), "NO FAT TO KEEP HIM WARM"), (T(16), "WON'T WEAR A COAT. ABS."), (T(17), "SIRIANNI: A HEATED CAPE")]), (170, 210, 250), 880, 74)
    elif k == 'outro':
        d = JL(img, 420, 0.55, t=t, mouth='smug', arm_up=True); vote2(d, "KEEP MOGGING OR PUT THE FAT BACK?", "MOG", "FAT BACK")
