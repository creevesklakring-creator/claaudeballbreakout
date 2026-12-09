T = lambda i: SENT[i][0]
JT = (0, 103, 120); JG = (215, 162, 42); JK = (16, 24, 32); SKT = (238, 205, 180)
CHARS['tl'] = player('16', SKT, JT, numcol=WHITE, stroke=JG, pants=WHITE, hair=(170, 130, 80), style='swoop', beard='full', trim=JG)
CHARS['tlh'] = coach(SKT, (60, 60, 70), hair=(170, 130, 80), style='swoop', beard='full', pants=(40, 40, 50))
CHARS['lc'] = coach((235, 200, 175), JK, hair=(115, 85, 55), style='swoop', beard='stubble', pants=(40, 40, 45))
CHARS['jc'] = coach((245, 222, 205), (240, 150, 190), hair=(70, 45, 30), style='swoop', pants=(40, 40, 50))
_P0 = P
def P(img, key, x, sc=0.62, fb=None, glam=0, t=0, **kw):
    fb2 = FB if fb is None else fb; d = _P0(img, key, x, sc, fb=fb2, **kw)
    if key in ('tl', 'tlh') and not kw.get('angle', 0):
        for s2 in (-1, 1):
            x0, y0, S = sp(x, fb2, sc, 450 + s2 * 175 - 35, 200); x1, y1, _ = sp(x, fb2, sc, 450 + s2 * 175 + 35, 560)
            d.rounded_rectangle((x0, y0, x1, y1), int(30 * S), fill=(170, 130, 80), outline=(120, 90, 50), width=max(2, int(4 * S)))
        if glam: makeup(d, x, fb2, sc, glam, t)
    if key == 'jc' and not kw.get('angle', 0): makeup(d, x, fb2, sc, 4, t)
    return d
def makeup(d, cx, fb, sc, lvl, t):
    S = sp(cx, fb, sc, 0, 0)[2]
    for s2 in (-1, 1):
        ex = 450 + s2 * 80
        if lvl >= 1:
            x0, y0, _ = sp(cx, fb, sc, ex - 55, 280); x1, y1, _ = sp(cx, fb, sc, ex + 55, 345); d.chord((x0, y0, x1, y1 + (y1 - y0)), 180, 360, fill=(170, 90, 200), outline=(90, 40, 110), width=max(2, int(4 * S)))
            x0, y0, _ = sp(cx, fb, sc, 450 + s2 * 175, 380); x1, y1, _ = sp(cx, fb, sc, 450 + s2 * 120, 450); d.line((x0, y0, x1, y1), fill=(190, 140, 110), width=max(3, int(16 * S)))
            bx, by, _ = sp(cx, fb, sc, 450 + s2 * 120, 420); r = 30 * S; d.ellipse((bx - r, by - r * 0.6, bx + r, by + r * 0.6), fill=(240, 150, 160))
        if lvl >= 2:
            for j in range(5):
                a = math.radians(200 + j * 35) if s2 < 0 else math.radians(-20 - j * 35 + 360)
                ox, oy, _ = sp(cx, fb, sc, ex + math.cos(math.radians(190 + j * 40)) * 55, 312 + math.sin(math.radians(190 + j * 40)) * 30)
                d.line((ox, oy, ox + math.cos(math.radians(190 + j * 40)) * 18 * S, oy - 22 * S), fill=(15, 15, 15), width=max(2, int(5 * S)))
        if lvl >= 3:
            rnd = random.Random(s2 + 5)
            for j in range(7):
                gx, gy, _ = sp(cx, fb, sc, ex + rnd.uniform(-45, 45), rnd.uniform(275, 315)); r = (4 + 3 * abs(math.sin(t * 6 + j))) * S
                d.ellipse((gx - r, gy - r, gx + r, gy + r), fill=(255, 240, 150))
def ringlight(d, x, y, r, on=True):
    d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 250, 230) if on else (90, 90, 90), width=int(r * 0.25)); d.line((x, y + r, x, y + r + 500), fill=(60, 60, 60), width=14)
SCENES = [dict(k='intro', t=0.0, title='FULL GLAM'), dict(k='plane', t=T(1), title='THE TEAM PLANE'), dict(k='tunnel', t=T(7), title='EVERBANK'),
 dict(k='coen', t=T(12), title='LIAM COEN'), dict(k='td', t=T(15), title='FIRST DRIVE'), dict(k='ban', t=T(17), title='THE BAN'),
 dict(k='dark', t=T(19), title='LIGHTS OUT'), dict(k='off', t=T(23), title='THE GLAM OFF'), dict(k='grill', t=T(26), title='THE VERDICT'), dict(k='outro', t=T(28), title='YOU DECIDE')]
FIELD = stadium(JT, JG)
def planebg():
    im = grad((215, 215, 220), (180, 180, 190)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(90, 90, 110))
    for i in range(3): d.rounded_rectangle((90 + i * 330, 760, 230 + i * 330, 880), 50, fill=(150, 200, 240), outline=(120, 120, 130), width=8)
    return im
def tunnel():
    im = grad((40, 40, 45), (20, 20, 24)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(60, 60, 65)); d.ellipse((-200, 300, 1280, 1700), outline=(70, 70, 80), width=40); return im
def darkbg():
    im = stadium(JT, JG); ov = Image.new('RGBA', im.size, (0, 0, 10, 200)); im = im.convert('RGBA'); im.alpha_composite(ov); return im
PL = planebg(); TUN = tunnel(); DARK = darkbg()
BG = dict(intro=FIELD, plane=PL, tunnel=TUN, coen=TUN, td=FIELD, ban=FIELD, dark=DARK, off=FIELD, grill=FIELD, outro=FIELD)
def phone(d, x, y, s=1.0):
    d.rounded_rectangle((x - 40 * s, y - 70 * s, x + 40 * s, y + 70 * s), int(12 * s), fill=(25, 25, 30)); d.rectangle((x - 32 * s, y - 58 * s, x + 32 * s, y + 58 * s), fill=(240, 150, 190))
def box(d, x, y, s=1.0): d.rectangle((x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s), fill=(200, 160, 110), outline=(20, 20, 20), width=4); d.line((x - 70 * s, y - 15 * s, x + 70 * s, y - 15 * s), fill=(150, 110, 70), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        ringlight(d, 820, 1150, 120); d = P(img, 'tl', 380, 0.66, glam=3, t=t, mouth='smug', eyes='side_r'); d = P(img, 'jc', 860, 0.5, fb=1880, mouth='o', eyes='wide')
        label(d, "TREVOR: FULL FACE OF MAKEUP", (240, 150, 190), 880, 72)
    elif k == 'plane':
        if t < T(6):
            d = P(img, 'tlh', 380, 0.64, mouth='o' if t >= T(3) else 'flat', eyes='wide' if t >= T(3) else 'side_r', arm_up=True); x, y, S = sp(380, FB, 0.64, 680, 200); phone(d, x, y - 20, 1.4)
            if t < T(4): bubble(d, 640, 960, 640, 150, "SCROLLING..." if t < T(3) else "\"HI SISTERS!\"", 56)
            else: counter(d, "VIDEOS WATCHED: %d" % (1 if t < T(5) else min(40, 1 + int((t - T(5)) * 25))), (240, 150, 190), 860, 680)
        else:
            for i in range(9): box(d, 640 + (i % 3) * 150, 1700 - (i // 3) * 105, 1.0)
            d = P(img, 'tlh', 300, 0.62, mouth='smile'); label(d, "EVERY PALETTE HE EVER MADE", (240, 150, 190), 880, 72)
    elif k == 'tunnel':
        lv = 1 + sum(1 for i in (8, 9, 10) if t >= T(i)) - (1 if t < T(8) else 0)
        d = P(img, 'tl', 540, 0.72, glam=max(1, lv), t=t, mouth='smug')
        label(d, step(t, [(T(7), "A FULL BEAT"), (T(8), "CONTOUR."), (T(9), "LASHES."), (T(10), "GLITTER ON THE EYELIDS."), (T(11), "WITH THAT HAIR... IT WORKS")]), (240, 150, 190), 880, 80)
    elif k == 'coen':
        d = P(img, 'lc', 290, 0.62, mouth='o', eyes='side_r', arm_up=t < T(13)); d = P(img, 'tl', 780, 0.64, glam=3, t=t, mouth='flat', eyes='side_l', arm_up=t >= T(13))
        if t >= T(14): x, y, S = sp(780, FB, 0.64, 520, 400); d.line((x + 60, y - 60, x + 10, y), fill=(150, 100, 60), width=14); d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(240, 150, 190))
        label(d, step(t, [(T(12), "LIAM COEN TRIES TO TALK"), (T(13), "ONE FINGER."), (T(14), "STILL BLENDING.")]), WHITE, 880, 78)
    elif k == 'td':
        if t < T(16) - 0.8: d = P(img, 'tl', 540, 0.64, glam=3, t=t, mouth='laugh', arm_up=True); text(d, (540, 900), "TOUCHDOWN", F(FL, 120), fill=JG, stroke=10)
        else:
            d = P(img, 'tl', 540, 1.2, fb=FB + 480, glam=3, t=t, mouth='smug'); d.rectangle((40, 700, 1040, 1900), outline=(240, 40, 40), width=10); text(d, (140, 760), "REC", F(FL, 44), fill=(240, 40, 40), stroke=0)
            if t >= T(16): label(d, "NOT ONE SMUDGE", WHITE, 880, 90)
    elif k == 'ban':
        if t < T(18): d = P(img, 'tl', 540, 0.66, glam=3, t=t, mouth='flat'); board(d, [("NFL MEMO:", WHITE), ("NO MAKEUP", (230, 70, 70))], y0=820, w=600)
        else:
            snow(d, t); d = P(img, 'tl', 540, 0.66, glam=3, t=t, mouth='smug'); label(d, "WATERPROOF MASCARA", (240, 150, 190), 880, 84)
    elif k == 'dark':
        if t >= T(20): ringlight(d, 540, 1150, 220)
        if t >= T(21): d = P(img, 'jc', 540, 0.6, mouth='smile' if t < T(22) else 'yell', arm_up=t >= T(22))
        if t >= T(22): bubble(d, 540, 960, 900, 150, "\"SISTER, THIS IS MY STADIUM NOW.\"", 48)
        elif t < T(20): label(d, "THE LIGHTS GO DARK", WHITE, 880, 84)
        elif t < T(21): label(d, "A RING LIGHT FLICKS ON", WHITE, 880, 84)
    elif k == 'off':
        d = P(img, 'tl', 300, 0.62, glam=3, t=t, mouth='smug', eyes='side_r'); d = P(img, 'jc', 790, 0.6, mouth='smug', eyes='side_l')
        if t < T(25): board(d, [("GLAM OFF", (240, 150, 190)), ("50 YARD LINE", WHITE)], y0=820, w=600)
        else: rem = max(0, 600 - int((t - T(25)) * 40)); counter(d, "CLOCK: %d:%02d" % (rem // 60, rem % 60), (80, 230, 120), 860, 560)
    elif k == 'grill':
        d = P(img, 'tl', 540, 1.15, fb=FB + 450, glam=3, t=t, mouth='laugh'); x, y, S = mouthpt(540, FB + 450, 1.15)
        for i in range(6): d.rounded_rectangle((x - 75 * S + i * 25 * S, y - 22 * S, x - 53 * S + i * 25 * S, y + 4 * S), int(4 * S), fill=(245, 205, 60), outline=(160, 120, 20), width=3)
        label(d, "HE WORE A GRILL FOR A DIVISION TITLE" if t < T(27) else "NEVER LOSING A GLAM OFF", JG, 880, 66)
    elif k == 'outro':
        d = P(img, 'tl', 300, 0.55, glam=3, t=t, mouth='smug'); d = P(img, 'jc', 790, 0.52, mouth='smile'); vote2(d, "WHO WINS THE GLAM OFF?", "TREVOR", "JAMES")
