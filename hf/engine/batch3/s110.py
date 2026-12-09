T = lambda i: SENT[i][0]
BR = (213, 10, 10); BP = (52, 48, 43); BO = (255, 121, 0); SKB = (235, 200, 175); SKV = (150, 100, 70)
CHARS['bm'] = player('6', SKB, BR, numcol=WHITE, stroke=BP, pants=BP, hair=(100, 70, 45), style='swoop', trim=BO)
CHARS['bmh'] = coach(SKB, (70, 70, 80), hair=(100, 70, 45), style='swoop', pants=(40, 40, 50))
CHARS['vv'] = player('50', SKV, BR, numcol=WHITE, stroke=BP, pants=BP, hair=(20, 15, 10), style='short', beard='full', big=True, trim=BO)
CHARS['vvs'] = coach(SKV, SKV, hair=(20, 15, 10), style='short', beard='full', pants=BP)
CHARS['vvt'] = coach(SKV, (150, 150, 160), hair=(20, 15, 10), style='short', beard='full', pants=(60, 60, 70))
CHARS['tb'] = coach((95, 62, 44), BR, hair=(130, 120, 110), style='bald', beard='full', pants=(40, 40, 45))
CHARS['zr'] = coach((235, 200, 175), BP, hair=(110, 80, 50), style='short', beard='stubble', pants=(40, 40, 45))
CHARS['oqb'] = player('9', (225, 190, 160), WHITE, numcol=(20, 60, 140), stroke=(20, 60, 140), pants=(20, 60, 140), hair=(130, 100, 60), style='short', trim=(20, 60, 140))
CHARS['saf'] = player('21', (110, 72, 50), WHITE, numcol=(20, 60, 140), stroke=(20, 60, 140), pants=(20, 60, 140), trim=(20, 60, 140))
SCENES = [dict(k='intro', t=0.0, title='THE SWAP'), dict(k='mirror', t=T(1), title='THE MORNING'), dict(k='cereal', t=T(4), title='ACROSS TOWN'),
 dict(k='meet', t=T(5), title='EMERGENCY MEETING'), dict(k='ints', t=T(8), title='GAME DAY'), dict(k='shades', t=T(11), title='THE FIX'),
 dict(k='vision', t=T(14), title='THE TWIST'), dict(k='sacks', t=T(19), title='FIRST HALF'), dict(k='deal', t=T(22), title='THE CONTRACT'), dict(k='outro', t=T(24), title='YOU DECIDE')]
FIELD = stadium(BR, BP); LOCK = lockerroom((60, 55, 50))
def bath():
    im = grad((210, 230, 235), (180, 205, 215)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(230, 230, 230))
    for x in range(0, W, 90): d.line((x, 1560, x, H), fill=(200, 200, 200), width=3)
    d.rounded_rectangle((560, 900, 1000, 1450), 30, fill=(200, 225, 235), outline=(140, 140, 150), width=14); return im
def kitchen():
    im = grad((245, 230, 200), (225, 205, 170)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(180, 140, 100))
    for i in range(4): d.rectangle((40 + i * 260, 700, 260 + i * 260, 900), fill=(200, 160, 110), outline=(120, 90, 60), width=6)
    return im
BATH = bath(); KIT = kitchen()
BG = dict(intro=FIELD, mirror=BATH, cereal=KIT, meet=LOCK, ints=FIELD, shades=LOCK, vision=FIELD, sacks=FIELD, deal=LOCK, outro=FIELD)
def nipface(d, cx, fb, sc, goose=False, t=0):
    S = sp(cx, fb, sc, 0, 0)[2]
    for s2 in (-1, 1):
        x, y, _ = sp(cx, fb, sc, 450 + s2 * 80, 340); r = 62 * S
        d.ellipse((x - r, y - r * 0.9, x + r, y + r * 0.9), fill=SKB)
        r2 = 34 * S; d.ellipse((x - r2, y - r2, x + r2, y + r2), fill=(185, 110, 95), outline=(130, 70, 60), width=max(2, int(3 * S)))
        r3 = 13 * S; d.ellipse((x - r3, y - r3, x + r3, y + r3), fill=(145, 75, 65))
    if goose:
        rnd = random.Random(int(t * 8))
        for _ in range(26):
            gx, gy, _ = sp(cx, fb, sc, 450 + rnd.uniform(-170, 170), rnd.uniform(230, 470)); r = 4 * S; d.ellipse((gx - r, gy - r, gx + r, gy + r), fill=(215, 175, 150))
def cheseyes(d, cx, fb, sc, look=(0, 0), big=1.0):
    S = sp(cx, fb, sc, 0, 0)[2]
    for s2 in (-1, 1):
        x, y, _ = sp(cx, fb, sc, 450 + s2 * 80, 625); r = 32 * S * big
        d.ellipse((x - r, y - r, x + r, y + r), fill=WHITE, outline=(20, 20, 20), width=max(2, int(4 * S)))
        p = 15 * S * big; px, py = x + look[0] * r * 0.4, y + look[1] * r * 0.4; d.ellipse((px - p, py - p, px + p, py + p), fill=(25, 25, 25))
def BM(img, x, sc=0.62, fb=None, key='bm', goose=False, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, eyes='wide', **kw); nipface(d, x, fb, sc, goose, t); return d
def VV(img, x, sc=0.62, fb=None, key='vvs', look=(0, 0), big=1.0, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw); cheseyes(d, x, fb, sc, look, big); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BM(img, 300, 0.62, mouth='o'); d = VV(img, 790, 0.66, mouth='smug', look=(-1, 0))
        label(d, "BAKER'S EYES. VITA'S NIPPLES. SWAPPED.", WHITE, 880, 58)
    elif k == 'mirror':
        d = BM(img, 330, 0.62, key='bmh', mouth='o' if t >= T(2) else 'flat')
        mx = 780; P(img, 'bmh', mx, 0.4, fb=1440); d = ImageDraw.Draw(img); nipface(d, mx, 1440, 0.4)
        label(d, step(t, [(T(1), "BAKER LOOKS IN THE MIRROR"), (T(2), "HE HAS NO EYES"), (T(3), "JUST TWO NIPPLES")]), WHITE, 880, 78)
    elif k == 'cereal':
        d.rectangle((560, 1500, 1040, 1560), fill=(140, 100, 60)); d.chord((700, 1420, 880, 1540), 0, 180, fill=WHITE, outline=(20, 20, 20), width=5)
        d = VV(img, 380, 0.64, key='vvt', mouth='smile', look=(1, 1)); label(d, "VITA SEES THROUGH HIS T-SHIRT", WHITE, 880, 70)
    elif k == 'meet':
        if t < T(6): d = P(img, 'tb', 540, 0.64, mouth='yell', eyes='angry', arm_up=True); label(d, "TODD BOWLES: EMERGENCY MEETING", WHITE, 880, 66)
        else:
            d.rectangle((520, 950, 1040, 1400), fill=WHITE, outline=(120, 120, 130), width=10)
            for i in range(4): d.ellipse((580 + i * 110, 1050, 640 + i * 110, 1110), outline=(30, 30, 200), width=6); d.line((600 + i * 110, 1150, 660 + i * 110, 1300), fill=(200, 30, 30), width=6)
            d = VV(img, 300, 0.66, look=(1, -0.6), mouth='flat', eyes='side_r')
            label(d, "SHIRT OFF TO READ THE PLAYBOOK" if t < T(7) else "347 LBS. READING WITH HIS CHEST.", WHITE, 880, 66)
    elif k == 'ints':
        d = BM(img, 330, 0.62, mouth='smug', arm_up=True); d = P(img, 'saf', 800, 0.58, mouth='laugh', arm_up=True); ball(img, 900, 1170, 0.9); d = ImageDraw.Draw(img)
        if t < T(9): label(d, "READING DEFENSES WITH HIS NIPPLES", WHITE, 880, 62)
        elif t < T(10): counter(d, "INTS TO THE SAME SAFETY: 4", (230, 70, 70), 860, 860)
        else: bubble(d, 330, 960, 560, 150, "\"HE FELT OPEN.\"", 58)
    elif k == 'shades':
        d = BM(img, 330, 0.62, mouth='flat'); d = P(img, 'zr', 790, 0.6, mouth='smile', eyes='side_l', arm_up=True)
        if t >= T(11) + 1.0:
            x, y, S = sp(330, FB, 0.62, 450, 340); d.rounded_rectangle((x - 140 * S * 1.25 / 1.25 * 1.0, y - 45 * S, x - 15 * S, y + 45 * S), int(20 * S), fill=(20, 20, 25)); d.rounded_rectangle((x + 15 * S, y - 45 * S, x + 140 * S, y + 45 * S), int(20 * S), fill=(20, 20, 25))
            d.line((x - 20 * S, y, x + 20 * S, y), fill=(20, 20, 25), width=int(10 * S)); d.rectangle((x - 160 * S, y - 10 * S, x - 120 * S, y + 10 * S), fill=(200, 190, 160))
        label(d, step(t, [(T(11), "ZAC ROBINSON: SUNGLASSES"), (T(12), "IT DOES NOT HELP"), (T(13), "IT MAKES IT WORSE")]), WHITE, 880, 74)
    elif k == 'vision':
        big = 1.0 + min(0.35, (t - T(14)) * 0.1); d = VV(img, 540, 0.68, key='vv', look=(math.sin(t * 2), 0), big=big, mouth='smug')
        label(d, step(t, [(T(14), "VITA CAN SEE EVERYTHING"), (T(15), "EYES AT HELMET LEVEL"), (T(16), "READS EVERY SNAP COUNT"), (T(17), "IN THE BACKFIELD INSTANTLY")]), (255, 200, 120), 880, 74)
    elif k == 'sacks':
        P(img, 'oqb', 780, 0.56, angle=-75, mouth='o', eyes='sleep' if t < T(20) else 'wide')
        if t >= T(20): d = ImageDraw.Draw(img); tears(d, 850, 1880, 0.5, t)
        d = VV(img, 330, 0.64, key='vv', look=(1, 0.5), mouth='laugh', arm_up=True)
        if t < T(20): counter(d, "FIRST HALF SACKS: 3", (80, 230, 120), 860, 680)
        else: label(d, "VITA SEES HIM CRYING. WITH HIS PECS." if t >= T(21) else "THE QB IS CRYING", WHITE, 880, 64)
    elif k == 'deal':
        if t < T(23): d = BM(img, 540, 0.64, mouth='smile'); board(d, [("BAKER EXTENSION", WHITE), ("THROUGH 2029", (255, 200, 120))], y0=820, w=620)
        else:
            d.rectangle((640, 960, 1040, 1100), fill=(230, 230, 235), outline=(20, 20, 20), width=6)
            for i in range(4): d.line((680 + i * 90, 1110, 640 + i * 90, 1250 + (i % 2) * 30), fill=(150, 200, 240), width=6)
            d = BM(img, 330, 0.66, goose=True, t=t, mouth='o'); label(d, "GOOSEBUMPS EVERY TIME THE AC KICKS ON", WHITE, 880, 56)
    elif k == 'outro':
        d = BM(img, 300, 0.55, mouth='flat'); d = VV(img, 790, 0.58, key='vv', mouth='smug', look=(-1, 0)); vote2(d, "WHO GOT THE BETTER END?", "BAKER", "VITA")
