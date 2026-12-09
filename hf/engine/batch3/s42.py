T = lambda i: SENT[i][0]
CP = (0, 128, 198); CG = (255, 194, 14)
CHARS['lm'] = player('15', (238, 205, 180), CP, numcol=WHITE, stroke=CG, hair=(170, 130, 80), style='swoop', trim=CG)
CHARS['dn'] = player('83', (85, 55, 38), CP, numcol=WHITE, stroke=CG, hair=(30, 20, 15), style='short', beard='stubble', big=True, trim=CG)
CHARS['jh'] = player('10', (236, 202, 176), CP, numcol=WHITE, stroke=CG, hair=(70, 50, 30), style='swoop', trim=CG)
CHARS['harb'] = coach((232, 196, 170), (30, 40, 90), hair=(200, 200, 200), pants=(195, 175, 130))
CHARS['trn'] = civ((230, 192, 165))
SCENES = [dict(k='intro', t=0.0, title='DREAD CHEWER'), dict(k='lm', t=T(1), title='THE WR'), dict(k='dn', t=T(5), title='THE DREADS'),
 dict(k='start', t=T(10), title='WEEK 2'), dict(k='huddle', t=T(19), title='EVERY HUDDLE'), dict(k='helmet', t=T(25), title='SIDE EFFECTS'),
 dict(k='play', t=T(27), title='THE RESULTS'), dict(k='cut', t=T(31), title='THE HAIRCUT'), dict(k='outro', t=T(36), title='YOU DECIDE')]
FIELD = stadium(CP, CG)
BG = dict(intro=FIELD, lm=FIELD, dn=FIELD, start=FIELD, huddle=FIELD, helmet=lockerroom((0, 100, 170)), play=FIELD, cut=FIELD, outro=FIELD)
def dreads(d, cx, fb, sc, t=0, soggy=False, short=None, n=9):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 330); ends = []
    for i in range(n):
        a = math.radians(200 + i * (140 / (n - 1)))
        x0, y0 = hx + math.cos(a) * 200 * S, hy + math.sin(a) * 200 * S * 0.9
        side = -1 if i < n / 2 else 1
        L = (380 if short != i else 200) * S
        pts = [(x0 + side * (abs(math.cos(a)) * 30 * S + f * 40 * S) + math.sin(f * 4 + t * 2 + i) * 8 * S, y0 + f * L) for f in [q / 8 for q in range(9)]]
        d.line(pts, fill=(20, 20, 20), width=int(34 * S)); d.line(pts, fill=(55, 35, 22), width=int(26 * S))
        tip = pts[-1]; c = (200, 170, 90) if soggy else (240, 205, 90)
        d.ellipse((tip[0] - 17 * S, tip[1] - 30 * S, tip[0] + 17 * S, tip[1] + 14 * S), fill=c, outline=(20, 20, 20), width=max(2, int(3 * S)))
        if soggy:
            ph = (t + i * 0.2) % 1; d.ellipse((tip[0] - 5, tip[1] + 14 * S + ph * 60, tip[0] + 5, tip[1] + 30 * S + ph * 60), fill=(170, 210, 250))
        ends.append(tip)
    return ends
def chew(d, a, b, t):
    mx, my = a; tx, ty = b
    d.line([(mx + (tx - mx) * f, my + (ty - my) * f + math.sin(f * 6 + t * 10) * 10) for f in [q / 10 for q in range(11)]], fill=(55, 35, 22), width=16)
def njoku(img, x, sc=0.62, t=0, soggy=False, short=None, fb=None, **kw):
    fb = FB if fb is None else fb; d = ImageDraw.Draw(img); ends = dreads(d, x, fb, sc, t, soggy, short)
    d = P(img, 'dn', x, sc, fb=fb, **kw); return d, ends
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, ends = njoku(img, 760, 0.6, t, soggy=True, mouth='flat', eyes='side_l'); d = P(img, 'lm', 330, 0.6, mouth='o', eyes='side_r')
        chew(d, mouthpt(330, FB, 0.6)[:2], ends[2], t); label(d, "*CHOMP CHOMP*", WHITE, 960, 84)
    elif k == 'lm':
        d = P(img, 'lm', 760, mouth='smile' if t < T(4) else 'flat', eyes='normal' if t < T(4) else 'side_l')
        if t >= T(4):
            x, y, S = mouthpt(760, FB, 0.62)
            for i in range(3): d.line((x - 60 + i * 50, y - 10, x - 40 + i * 50, y + 10), fill=WHITE, width=5)
        card(d, t, [(T(1), "LADD McCONKEY"), (T(2), "CHARGERS WR #15"), (T(3), "QUICK FEET"), (T(4), "NERVOUS CHEWER")], hl=CG)
    elif k == 'dn':
        if t < T(8): d, _ = njoku(img, 760, 0.62, t, mouth='smile'); card(d, t, [(T(5), "DAVID NJOKU"), (T(6), "CHARGERS TE"), (T(7), "#83")])
        else:
            d, ends = njoku(img, 540, 1.6, t, fb=FB + 870, mouth='smug', eyes='side_r')
            if t >= T(9): stink(d, 300, 1300, t); stink(d, 800, 1300, t)
            label(d, "BLOND TIPS" if t < T(9) else "9 YEARS OF CLEVELAND SWEAT", CG, 830, 70)
    elif k == 'start':
        if t < T(14):
            d = P(img, 'jh', 540, 0.55, mouth='yell', eyes='normal'); d, _ = njoku(img, 860, 0.55, t, mouth='flat')
            d = P(img, 'lm', 220, 0.55, mouth='flat' if t < T(12) else 'o', eyes='side_l' if t >= T(12) else 'normal')
            if t >= T(12): sweat(d, 220, FB, 0.55, t, n=4)
            label(d, step(t, [(T(10), "WEEK 2"), (T(11), "HERBERT CALLS A PLAY"), (T(12), "LADD: ANXIOUS"), (T(13), "MOUTH NEEDS SOMETHING")]), WHITE, 980, 66)
        elif t < T(17):
            d, ends = njoku(img, 760, 0.6, t, mouth='flat', eyes='side_l'); d = P(img, 'lm', 330, 0.6, mouth='o', eyes='side_r', arm_up=t < T(15))
            if t >= T(15): chew(d, mouthpt(330, FB, 0.6)[:2], ends[2], t)
            label(d, step(t, [(T(14), "*GRAB*"), (T(15), "*IN THE MOUTH*"), (T(16), "*CHEW*")]), WHITE, 980, 84)
        else:
            d, ends = njoku(img, 760, 0.6, t, soggy=True, mouth='flat', eyes='side_l'); d = P(img, 'lm', 330, 0.6, mouth='flat', eyes='sleep')
            chew(d, mouthpt(330, FB, 0.6)[:2], ends[2], t); stink(d, 330, 1200, t)
            label(d, "COCONUT OIL + GATORADE + BUS STATION" if t < T(18) else "CAN'T STOP", (170, 210, 90), 980, 52 if t < T(18) else 84)
    elif k == 'huddle':
        d = P(img, 'jh', 540, 0.5, fb=FB - 40, mouth='yell'); d, ends = njoku(img, 830, 0.58, t, soggy=t >= T(22), short=2 if t >= T(23) else None, mouth='flat', eyes='side_l')
        d = P(img, 'lm', 250, 0.58, mouth='flat', eyes='sleep'); chew(d, mouthpt(250, FB, 0.58)[:2], ends[2], t)
        if T(21) <= t < T(22): bubble(d, 300, 990, 340, 110, "MM HMM.", 52)
        elif t >= T(24): bubble(d, 300, 990, 380, 110, "THAT ONE'S MINE.", 40)
        else: label(d, step(t, [(T(19), "DOG WITH A ROPE TOY"), (T(20), "HERBERT CALLS IT"), (T(22), "SOGGY TIPS"), (T(23), "ONE IS SHORTER")]), WHITE, 980, 66)
    elif k == 'helmet':
        if t < T(26):
            d, _ = njoku(img, 540, 0.66, t, soggy=True, mouth='o', eyes='wide')
            x, y, S = sp(540, FB, 0.66, 450, 120); d.chord((x - 140, y - 260, x + 140, y + 40), 180, 360, fill=CP, outline=(20, 20, 20), width=6)
            label(d, "HELMET: WON'T FIT", WHITE, 980, 76)
        else:
            d, _ = njoku(img, 640, 0.62, t, soggy=True, mouth='smile', eyes='sleep'); d = P(img, 'trn', 230, 0.5, mouth='flat', arm_up=True)
            x, y, S = sp(230, FB, 0.5, 600, 270); d.rounded_rectangle((x - 20, y - 40, x + 90, y + 10), 12, fill=(240, 80, 140)); d.rectangle((x - 5, y, x + 15, y + 60), fill=(240, 80, 140))
            for i in range(4): ph = (t * 3 + i / 4) % 1; d.line((x + 90 + ph * 150, y - 30 + i * 10, x + 120 + ph * 150, y - 30 + i * 10), fill=WHITE, width=4)
            label(d, "HALFTIME BLOW DRY", WHITE, 980, 76)
    elif k == 'play':
        d = P(img, 'lm', 540, mouth='laugh', arm_up=True)
        x, y, S = mouthpt(540, FB, 0.62); d.line((x - 30, y, x + 40, y + 30), fill=(55, 35, 22), width=6)
        x, y, S = sp(540, FB, 0.62, 600, 290); ball(img, x + 20, y - 130, 1.2, -30); d = ImageDraw.Draw(img)
        if t < T(30): label(d, step(t, [(T(27), "NEVER BETTER"), (T(28), "CALM"), (T(29), "FOCUSED")]), WHITE, 980, 84)
        else: counter(d, "CATCHES: 10 / GAME")
    elif k == 'cut':
        if t < T(32):
            d = P(img, 'dn', 540, 0.66, mouth='smug'); x, y, S = sp(540, FB, 0.66, 450, 120)
            for i in range(9): d.line((100 + i * 100, 1750, 130 + i * 100, 1780), fill=(55, 35, 22), width=14)
            label(d, "*BZZZZZ*  HAIRCUT", WHITE, 980, 76)
        else:
            obj = step(t, [(T(32), "drops"), (T(33), "glove"), (T(34), "tee"), (T(35), "khakis")])
            if obj == 'khakis': d = P(img, 'harb', 780, 0.6, mouth='o', eyes='wide')
            d = P(img, 'lm', 330 if obj == 'khakis' else 540, 0.6, mouth='flat', eyes='sleep' if obj != 'drops' else 'wide')
            if obj == 'drops':
                n = min(4, int((t - T(32)) / 0.4) + 1); counter(d, f"DROPS: {n}", (255, 80, 80))
            elif obj == 'glove':
                x, y, S = mouthpt(540, FB, 0.6); d.rounded_rectangle((x + 10, y - 30, x + 90, y + 50), 20, fill=(240, 240, 245), outline=(20, 20, 20), width=4)
            elif obj == 'tee':
                x, y, S = mouthpt(540, FB, 0.6); d.polygon([(x + 10, y + 30), (x + 90, y + 30), (x + 60, y - 30), (x + 40, y - 30)], fill=(250, 120, 20), outline=(20, 20, 20))
            else:
                chew(d, mouthpt(330, FB, 0.6)[:2], sp(780, FB, 0.6, 450, 1000)[:2], t)
            if obj != 'drops': label(d, {"glove": "CHEWS: GLOVE", "tee": "CHEWS: KICKING TEE", "khakis": "CHEWS: HARBAUGH'S KHAKIS"}[obj], WHITE, 980, 64)
    elif k == 'outro':
        d, ends = njoku(img, 760, 0.5, t, fb=FB + 60, soggy=True, mouth='flat'); d = P(img, 'lm', 330, 0.5, fb=FB + 60, mouth='flat', eyes='sleep')
        chew(d, mouthpt(330, FB + 60, 0.5)[:2], ends[2], t); vote(d, "LET A TEAMMATE CHEW YOUR HAIR?")
