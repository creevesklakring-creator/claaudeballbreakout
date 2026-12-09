import re
T = lambda i: SENT[i][0]
NV = (0, 34, 68); GR = (105, 190, 40); GY = (165, 172, 175)
BSK = (236, 200, 175)
CHARS['ab'] = player('88', BSK, NV, numcol=WHITE, stroke=GR, pants=GY, hair=(150, 110, 70), style='swoop', beard='stubble', trim=GR)
CHARS['opp'] = player('54', (200, 160, 125), (235, 235, 235), numcol=(180, 30, 40), stroke=(60, 60, 70), pants=(180, 30, 40))
CHARS['opp2'] = player('24', (110, 72, 50), (235, 235, 235), numcol=(180, 30, 40), stroke=(60, 60, 70), pants=(180, 30, 40))
CHARS['oc'] = coach((225, 190, 165), (180, 30, 40), hair=(120, 120, 120), beard='mustache')
CHARS['kid'] = civ((225, 190, 165), hair=(150, 100, 50))
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
SCENES = [dict(k='intro', t=0.0, title='THE MOON'), dict(k='bio', t=T(1), title='THE TE'), dict(k='warn', t=T(6), title='THE WARNING'), dict(k='wk1', t=T(7), title='WEEK 1'), dict(k='full', t=T(11), title=''),
 dict(k='close', t=T(12), title='THE DETAILS'), dict(k='react', t=T(16), title='THE REACTION'), dict(k='refs', t=T(19), title='THE REFS'), dict(k='thing', t=T(22), title='HIS THING'), dict(k='def', t=T(25), title='THE DEFENSE'),
 dict(k='cold', t=T(28), title='THE PLAYOFFS'), dict(k='frost', t=T(31), title=''), dict(k='pad', t=T(32), title='THE RECOVERY'), dict(k='outro', t=T(33), title='YOU DECIDE')]
FIELD = stadium(NV, GR)
def endzone():
    im = FIELD.copy(); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, 1500), fill=NV)
    text(d, (540, 1375), "TOUCHDOWN", F(FL, 110), fill=GR, stroke=8); return im
def snowy():
    im = stadium(NV, GR); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, H), fill=(235, 240, 250))
    for i in range(6): d.line((0, 1320 + i * 110, W, 1320 + i * 110), fill=(200, 210, 225), width=7)
    return im
def couchroom():
    im = grad((210, 190, 160), (170, 150, 120)); d = ImageDraw.Draw(im); d.rectangle((0, 1600, W, H), fill=(120, 90, 60)); return im
SNOW = snowy()
BG = dict(intro=endzone(), bio=FIELD, warn=FIELD, wk1=endzone(), full=endzone(), close=grad((20, 20, 40), (50, 50, 90)), react=FIELD, refs=FIELD,
 thing=endzone(), defn=FIELD, cold=SNOW, frost=SNOW, pad=couchroom(), outro=endzone())
BG['def'] = FIELD
def moon(img, cx, fb, sc, t=0, hairy=False, pimple=False, col=None, ice=False, shake=True):
    d = ImageDraw.Draw(img); S = sc * 1.25
    if shake: cx += math.sin(t * 9) * 6 * S
    P_ = lambda sx, sy: sp(cx, fb, sc, sx, sy)[:2]
    c = CHARS['ab']; sk = col or (250, 238, 230)
    O = (20, 20, 20); w = max(2, int(6 * S))
    for sx in (-1, 1):
        x0, y0 = P_(450 + sx * 65 - 48, 940); x1, y1 = P_(450 + sx * 65 + 48, 1060); d.rounded_rectangle((x0, y0, x1, y1), int(30 * S), fill=BSK, outline=O, width=w)
        x0, y0 = P_(450 + sx * 65 - 62, 1040); x1, y1 = P_(450 + sx * 65 + 66, 1092); d.rounded_rectangle((x0, y0, x1, y1), int(22 * S), fill=(20, 20, 20))
    x0, y0 = P_(330, 985); x1, y1 = P_(570, 1040); d.rounded_rectangle((x0, y0, x1, y1), int(20 * S), fill=c['pants'], outline=O, width=w)
    for sx in (-1, 1):
        x0, y0 = P_(450 + sx * 78 - 100, 740); x1, y1 = P_(450 + sx * 78 + 100, 1000); d.ellipse((x0, y0, x1, y1), fill=sk, outline=O, width=w)
    if hairy:
        rnd = random.Random(5)
        for _ in range(46):
            hx, hy = P_(450 + rnd.choice([-1, 1]) * rnd.uniform(40, 160), rnd.uniform(790, 990)); a = rnd.uniform(-1, 1)
            d.line((hx, hy, hx + a * 10 * S, hy - 16 * S), fill=(110, 80, 50), width=max(2, int(4 * S)))
    if pimple:
        px, py = P_(380, 830); r = (16 + abs(math.sin(t * 5)) * 5) * S
        d.ellipse((px - r * 1.6, py - r * 1.6, px + r * 1.6, py + r * 1.6), fill=(240, 150, 150)); d.ellipse((px - r, py - r, px + r, py + r), fill=(250, 245, 200), outline=(200, 60, 60), width=max(2, int(4 * S)))
    if ice:
        for i in range(7):
            ix, iy = P_(330 + i * 40, 990); d.polygon([(ix - 10 * S, iy), (ix + 10 * S, iy), (ix, iy + 50 * S)], fill=(200, 235, 255), outline=(120, 170, 220))
    x0, y0 = P_(300, 885); x1, y1 = P_(600, 935); d.rectangle((x0, y0, x1, y1), fill=(10, 10, 10))
    fs = max(14, int(40 * S)); text(d, ((x0 + x1) / 2, (y0 + y1) / 2), "CENSORED", F(FA, fs), fill=WHITE, stroke=0)
    x0, y0 = P_(320, 560); x1, y1 = P_(580, 780); d.rounded_rectangle((x0, y0, x1, y1), int(60 * S), fill=c['shirt'], outline=O, width=w)
    for sx in (-1, 1):
        x0, y0 = P_(450 + sx * 140 - 40, 580); x1, y1 = P_(450 + sx * 140 + 40, 760); d.rounded_rectangle((x0, y0, x1, y1), int(38 * S), fill=c['shirt'], outline=O, width=w)
        x0, y0 = P_(450 + sx * 140 - 42, 730); x1, y1 = P_(450 + sx * 140 + 42, 810); d.ellipse((x0, y0, x1, y1), fill=BSK, outline=O, width=w)
        x0, y0 = P_(450 + sx * 140 - 40, 710); x1, y1 = P_(450 + sx * 140 + 40, 730); d.rectangle((x0, y0, x1, y1), fill=GR)
    nx, ny = P_(450, 675); text(d, (nx, ny), "88", F(FA, max(12, int(170 * S))), fill=WHITE, stroke=max(1, int(6 * S)), sfill=GR)
    x0, y0 = P_(395, 480); x1, y1 = P_(505, 580); d.rounded_rectangle((x0, y0, x1, y1), int(25 * S), fill=BSK)
    for sx in (-1, 1):
        x0, y0 = P_(450 + sx * 205 - 40, 300); x1, y1 = P_(450 + sx * 205 + 40, 390); d.ellipse((x0, y0, x1, y1), fill=BSK, outline=O, width=w)
    x0, y0 = P_(250, 120); x1, y1 = P_(650, 540); d.ellipse((x0, y0, x1, y1), fill=c['hair'], outline=O, width=w)
    return d
def scream(d, x, y):
    text(d, (x, y), "AAAH!", F(FL, 64), fill=(255, 90, 90), stroke=8)
def vote2(d, q, a, b):
    d.rounded_rectangle((60, 860, 1020, 1110), 30, fill=WHITE, outline=(20, 20, 20), width=6)
    f = 54
    while d.textlength(q, font=F(FL, f)) > 900: f -= 2
    text(d, (540, 920), q, F(FL, f), fill=(20, 20, 20), stroke=0)
    d.rounded_rectangle((90, 980, 520, 1080), 20, fill=(40, 170, 70)); text(d, (305, 1030), a, F(FL, 46), fill=WHITE, stroke=0)
    d.rounded_rectangle((560, 980, 990, 1080), 20, fill=(210, 40, 50)); text(d, (775, 1030), b, F(FL, 46), fill=WHITE, stroke=0)
def snowfall(d, t):
    for i in range(60):
        x = (i * 137 + math.sin(t + i) * 30) % W; y = (i * 211 + t * 160) % H; d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=WHITE)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        for i, x in enumerate((160, 920)): d = P(img, 'opp' if i else 'opp2', x, 0.42, fb=1560, mouth='yell' if t > 3.4 else 'flat', eyes='wide' if t > 3.4 else 'normal')
        if t < 3.4:
            d = P(img, 'ab', 540, 0.66, mouth='laugh', eyes='normal', arm_up=True); x, y, S = sp(540, FB, 0.66, 600, 300); ball(img, x, y, 1.0, 30); d = ImageDraw.Draw(img)
            label(d, "AJ BARNER SCORES", WHITE, 960, 80)
        else:
            d = moon(img, 540, FB, 0.66, t, pimple=True)
            for x in (160, 920): scream(d, x, 1080)
            label(d, "...AND MOONS THE SIDELINE", (255, 220, 0), 960, 72)
    elif k == 'bio':
        d = P(img, 'ab', 770, mouth='smile' if t < T(5) else 'smug')
        card(d, t, [(T(1), "AJ BARNER"), (T(2), "SEAHAWKS TE"), (T(3), "#88"), (T(4), "SUPER BOWL TD"), (T(5), "THE TUSH PUSH")], hl=GR, size=46, gap=72)
    elif k == 'warn':
        if int(t * 4) % 2: img = Image.blend(img, Image.new('RGBA', (W, H), (200, 30, 40, 255)), 0.3); d = ImageDraw.Draw(img)
        d = P(img, 'ab', 540, 1.4, fb=FB + 700, mouth='smug', eyes='side_r')
        label(d, "THE TUSH PUSH WAS A WARNING", (255, 220, 0), 900, 70)
    elif k == 'wk1':
        d = P(img, 'oc', 140, 0.4, fb=1560, mouth='flat'); d = P(img, 'opp', 330, 0.4, fb=1560, mouth='flat'); d = P(img, 'opp2', 940, 0.4, fb=1560, mouth='flat')
        if t < T(10):
            d = P(img, 'ab', 600, 0.62, mouth='laugh', arm_up=t >= T(9))
            x, y, S = sp(600, FB, 0.62, 640 if t < T(9) else 600, 820 if t < T(9) else 300)
            if t >= T(9) and t < T(9) + 0.4: x, y = x, y + (t - T(9)) * 1500
            ball(img, x, y, 0.9, 0 if t < T(9) else 90); d = ImageDraw.Draw(img)
        elif t < T(10) + 2.2: d = P(img, 'ab', 600, 0.62, mouth='smug', eyes='side_l')
        else: d = moon(img, 600, FB, 0.62, t)
        label(d, step(t, [(T(7), "WEEK 1"), (T(8), "TOUCHDOWN"), (T(9), "*SPIKE*"), (T(10), "TURNS AROUND..."), (T(10) + 2.2, "...DROPS HIS PANTS")]), WHITE, 960, 80)
    elif k == 'full':
        d = moon(img, 540, FB, 0.75, t)
        for i in range(10):
            a = i * 0.63 + t; x, y, S = sp(540, FB, 0.75, 450, 890)
            d.line((x + math.cos(a) * 260, y + math.sin(a) * 260, x + math.cos(a) * 330, y + math.sin(a) * 330), fill=(255, 240, 150), width=8)
        label(d, "FULL MOON", (255, 240, 150), 900, 120)
    elif k == 'close':
        d.ellipse((800, 160, 1000, 360), fill=(240, 240, 220))
        d = moon(img, 540, FB + 80, 1.75, t, hairy=t >= T(13), pimple=t >= T(14), col=(255, 248, 245) if t < T(15) else (255, 255, 255), shake=False)
        lab = step(t, [(T(12), "PALE"), (T(13), "HAIRY"), (T(14), "ONE GIANT PIMPLE"), (T(15), "NO SUN SINCE COLLEGE")])
        label(d, lab, (255, 220, 0) if t >= T(14) else WHITE, 520, 96)
    elif k == 'react':
        if t < T(17):
            for x in (230, 540, 850): d = P(img, 'opp' if x != 540 else 'opp2', x, 0.5, mouth='yell', eyes='wide'); scream(d, x, 1060)
            label(d, "THE OTHER TEAM SCREAMS", WHITE, 900, 70)
        elif t < T(18):
            d = P(img, 'opp2', 800, 0.5, mouth='o', eyes='wide'); d = P(img, 'opp', 380, 0.55, fb=1880, angle=90, mouth='o', eyes='sleep')
            text(d, (380, 1450), "X_X", F(FL, 70), fill=WHITE, stroke=8); label(d, "A LINEBACKER FAINTS", WHITE, 900, 72)
        else:
            d = P(img, 'oc', 420, 0.6, mouth='o', eyes='wide', arm_up=True); d = P(img, 'kid', 640, 0.35, mouth='o')
            x, y, S = sp(640, FB, 0.35, 450, 330); d.rounded_rectangle((x - 90, y - 30, x + 90, y + 40), 20, fill=(225, 190, 165), outline=(20, 20, 20), width=4)
            label(d, "COACH COVERS HIS KID'S EYES", WHITE, 900, 64)
    elif k == 'refs':
        d = P(img, 'ref', 540, 0.62, mouth='o' if t < T(21) else 'yell', eyes='wide', arm_up=t >= T(21))
        if t < T(21):
            for i, x in enumerate((330, 750)): text(d, (x, 1050 + i * 40), "?", F(FL, 120), fill=WHITE, stroke=8)
            label(d, "THE REFS: ???" if t < T(20) else "RULEBOOK: NOTHING", WHITE, 900, 76)
        else:
            for k_ in range(14): flag(d, 80 + k_ * 72, 1000 + (k_ % 3) * 90, t, k_)
            label(d, "EVERY. SINGLE. FLAG.", (255, 220, 0), 880, 80)
    elif k == 'thing':
        d.rectangle((60, 1030, 1020, 1120), fill=WHITE, outline=NV, width=6); text(d, (540, 1075), "12S: IT'S THE TUSH PUSH" if t >= T(24) else "EVERY TOUCHDOWN", F(FL, 52), fill=NV, stroke=0)
        d = moon(img, 540, FB, 0.62, t)
        label(d, step(t, [(T(22), "NOW IT'S HIS THING"), (T(23), "EVERY TD = MOON"), (T(24), "THE TUSH PUSH")]), (255, 220, 0) if t >= T(24) else WHITE, 900, 80)
    elif k == 'def':
        d.rectangle((0, 1250, W, 1380), fill=NV); text(d, (540, 1315), "END ZONE", F(FL, 60), fill=GR, stroke=6)
        for i, x in enumerate((150, 400, 680, 930)):
            d = P(img, 'opp' if i % 2 else 'opp2', x, 0.5, mouth='yell', eyes='angry'); sweat(d, x, FB, 0.5, t)
        label(d, step(t, [(T(25), "DEFENSE: NOT TODAY"), (T(26), "NOT TO WIN..."), (T(27), "...SO THEY DON'T SEE IT")]), WHITE, 900, 72)
    elif k == 'cold':
        if t < T(30): d = P(img, 'ab', 540, 0.62, mouth='o', eyes='wide')
        else: d = moon(img, 540, FB, 0.62, t, col=(200, 220, 255))
        snowfall(d, t)
        label(d, step(t, [(T(28), "FREEZING"), (T(29), "10°F"), (T(30), "DROPS THEM ANYWAY")]), WHITE, 900, 80)
    elif k == 'frost':
        d = moon(img, 540, FB, 0.75, t, col=(130, 180, 240), ice=True); snowfall(d, t)
        stamp(img, "FROSTBITE", 540, 960, T(31), t, color=(40, 120, 220), size=120)
    elif k == 'pad':
        d.rounded_rectangle((180, 1500, 900, 1640), 30, fill=(200, 40, 40), outline=(20, 20, 20), width=6); text(d, (540, 1570), "HIGH", F(FL, 60), fill=WHITE, stroke=6)
        d = P(img, 'ab', 540, 0.55, fb=1560, mouth='flat', eyes='sleep')
        for i in range(4): stink(d, 300 + i * 160, 1460, t + i, col=(255, 255, 255))
        label(d, "6 WEEKS ON A HEATING PAD", (255, 140, 90), 900, 72)
    elif k == 'outro':
        d = moon(img, 540, FB, 0.55, t, pimple=True)
        vote2(d, "WOULD YOU RATHER...", "GIVE UP A TD", "SEE THE MOON")
