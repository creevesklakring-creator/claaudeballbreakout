T = lambda i: SENT[i][0]
BLK = (22, 22, 22); BOR = (251, 79, 20)
CHARS['jb'] = player('9', (238, 205, 180), BLK, numcol=BOR, stroke=WHITE, hair=(200, 160, 90), style='swoop', beard='stubble')
CHARS['jc'] = player('1', (100, 65, 45), BLK, numcol=BOR, stroke=WHITE)
CHARS['trn'] = civ((230, 192, 165)); CHARS['trn2'] = civ((160, 115, 85), style='balding')
SCENES = [dict(k='intro', t=0.0, title='MONKEY PLACENTA'), dict(k='jb', t=T(1), title='THE QB'), dict(k='cooler', t=T(6), title='THE DELIVERY'),
 dict(k='eat', t=T(10), title='THE MEAL'), dict(k='react', t=T(19), title='THE REACTIONS'), dict(k='works', t=T(21), title='THE RESULTS'),
 dict(k='strike', t=T(26), title='THE STRIKE'), dict(k='cow', t=T(28), title='THE SUBSTITUTE'), dict(k='jungle', t=T(31), title='THE JUNGLE'), dict(k='outro', t=T(34), title='YOU DECIDE')]
FIELD = stadium(BLK, BOR); LOCK = lockerroom((60, 60, 65))
def jungle():
    im = grad((90, 160, 90), (30, 80, 40)); d = ImageDraw.Draw(im)
    for i in range(9): d.polygon([(i * 130 - 40, 1600), (i * 130 + 60, 900 + (i % 3) * 120), (i * 130 + 160, 1600)], fill=(20, 100 + (i % 3) * 20, 40))
    d.rectangle((0, 1600, W, H), fill=(80, 60, 30)); return im
BG = dict(intro=LOCK, jb=FIELD, cooler=LOCK, eat=LOCK, react=LOCK, works=FIELD, strike=grad((150, 190, 230), (210, 230, 245)), cow=FIELD, jungle=jungle(), outro=FIELD)
PL = (150, 40, 60)
def bowl(d, x, y, s=1.0, col=PL, t=0, sauce=False, fish=False):
    d.chord((x - 140 * s, y - 120 * s, x + 140 * s, y + 140 * s), 0, 180, fill=BLK, outline=(10, 10, 10), width=6)
    d.ellipse((x - 130 * s, y - 20 * s, x + 130 * s, y + 30 * s), fill=col)
    for i in range(4): d.ellipse((x - 90 * s + i * 50 * s, y - 30 * s + math.sin(t * 3 + i) * 6, x - 60 * s + i * 50 * s, y - 5 * s + math.sin(t * 3 + i) * 6), fill=tuple(min(255, c + 40) for c in col))
    if sauce: d.line((x - 80 * s, y, x + 80 * s, y - 10 * s), fill=(230, 40, 20), width=10)
    if fish:
        for i in range(4): d.ellipse((x - 70 * s + i * 40 * s, y - 40 * s, x - 45 * s + i * 40 * s, y - 25 * s), fill=(250, 150, 40))
    stink(d, x, y - 60 * s, t, col=(220, 180, 200))
def shades(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 340); d.rounded_rectangle((x - 150 * S, y - 35 * S, x - 15 * S, y + 35 * S), int(12 * S), fill=(10, 10, 10)); d.rounded_rectangle((x + 15 * S, y - 35 * S, x + 150 * S, y + 35 * S), int(12 * S), fill=(10, 10, 10)); d.line((x - 15 * S, y, x + 15 * S, y), fill=(10, 10, 10), width=6)
def spoon(d, cx, fb, sc, t):
    x, y, S = mouthpt(cx, fb, sc); bob = abs(math.sin(t * 3)) * 60 * S; y += bob
    d.line((x + 20 * S, y + 10 * S, x + 140 * S, y + 160 * S), fill=(200, 200, 210), width=max(4, int(12 * S))); d.ellipse((x - 25 * S, y - 10 * S, x + 30 * S, y + 25 * S), fill=PL, outline=(200, 200, 210), width=3)
def monkey(d, x, y, s=1.0, angry=False, sign=None):
    d.ellipse((x - 70 * s, y - 20 * s, x + 70 * s, y + 140 * s), fill=(120, 80, 50), outline=(40, 25, 10), width=5)
    d.ellipse((x - 60 * s, y - 120 * s, x + 60 * s, y), fill=(120, 80, 50), outline=(40, 25, 10), width=5)
    for ex in (-1, 1): d.ellipse((x + ex * 70 * s - 22 * s, y - 80 * s, x + ex * 70 * s + 22 * s, y - 40 * s), fill=(200, 150, 110))
    d.ellipse((x - 40 * s, y - 80 * s, x + 40 * s, y - 10 * s), fill=(220, 180, 140))
    for ex in (-1, 1): d.ellipse((x + ex * 16 * s - 7 * s, y - 65 * s, x + ex * 16 * s + 7 * s, y - 51 * s), fill=(20, 20, 20))
    if angry:
        for ex in (-1, 1): d.line((x + ex * 30 * s, y - 80 * s, x + ex * 6 * s, y - 68 * s), fill=(20, 20, 20), width=5)
    if sign:
        d.line((x + 70 * s, y + 60 * s, x + 70 * s, y - 180 * s), fill=(120, 80, 40), width=8); d.rectangle((x - 10 * s, y - 280 * s, x + 170 * s, y - 170 * s), fill=WHITE, outline=(20, 20, 20), width=4)
        text(d, (x + 80 * s, y - 225 * s), sign, F(FL, int(36 * s)), fill=(200, 30, 30), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jb', 380, mouth='smug', arm_up=True); shades(d, 380, FB, 0.62); spoon(d, 380, FB, 0.62, t); bowl(d, 800, 1500, 1.0, t=t)
        label(d, "PLACENTA HELMET", (230, 120, 150), 960, 84)
    elif k == 'jb':
        d = P(img, 'jb', 760, mouth='smug')
        if t >= T(4): x, y, S = mouthpt(760, FB, 0.62); d.rounded_rectangle((x + 10, y - 8, x + 110, y + 8), 6, fill=(120, 80, 40)); d.ellipse((x + 104, y - 8, x + 120, y + 8), fill=(255, 120, 40))
        card(d, t, [(T(1), "JOE BURROW"), (T(2), "BENGALS QB #9"), (T(3), "JOE COOL"), (T(4), "POSTGAME CIGAR"), (T(5), "PREGAME: ???")], hl=BOR, size=44, gap=72)
    elif k == 'cooler':
        cooler(d, 540, 1500, 1.8, col=(240, 240, 245)); text(d, (540, 1520), "ZOO", F(FL, 70), fill=(60, 140, 60), stroke=0)
        if t >= T(8): heat(d, 540, 2100, 1.6, t, col=(255, 160, 140))
        if t >= T(9): d.ellipse((400, 1280, 680, 1380), fill=PL, outline=(90, 20, 30), width=6)
        label(d, step(t, [(T(6), "2 HOURS TO KICKOFF"), (T(7), "FROM: CINCINNATI ZOO"), (T(8), "STILL WARM"), (T(9), "MONKEY PLACENTA")]), WHITE, 960, 72)
    elif k == 'eat':
        if t < T(11):
            bowl(d, 540, 1400, 2.0, t=t); label(d, "HELMET = CEREAL BOWL", WHITE, 960, 76)
        else:
            d = P(img, 'jb', 540, 1.1, fb=FB + 400, mouth='smug' if t < T(13) else 'o', eyes='sleep')
            shades(d, 540, FB + 400, 1.1)
            bowl(d, 540, 1720, 1.4, t=t, sauce=t >= T(17), fish=t >= T(18))
            if t >= T(12): spoon(d, 540, FB + 400, 1.1, t)
            label(d, step(t, [(T(11), "SUNGLASSES: ON"), (T(12), "SPOON: READY"), (T(13), "*SLURP*"), (T(14), "SLOWLY"), (T(15), "CALMLY"), (T(16), "JOE COOL"), (T(17), "+ HOT SAUCE"), (T(18), "+ GOLDFISH")]), WHITE, 830, 80)
    elif k == 'react':
        if t < T(20):
            d = P(img, 'trn', 780, 0.5, mouth='yell', eyes='sleep'); d = P(img, 'trn2', 960, 0.5, mouth='o', eyes='wide')
            d = P(img, 'jb', 300, 0.6, mouth='smug', eyes='sleep'); shades(d, 300, FB, 0.6); bowl(d, 300, 1600, 0.6, t=t)
            label(d, "TRAINERS: GAGGING", WHITE, 980, 76)
        else:
            d.rectangle((60, 1100, 1020, 1700), fill=(240, 120, 20), outline=(20, 20, 20), width=8)
            for i in range(4): d.rectangle((100 + i * 240, 1150, 280 + i * 240, 1300), fill=(170, 210, 240), outline=(20, 20, 20), width=5)
            d = P(img, 'jb', 280, 0.4, fb=1640, mouth='smug'); d = P(img, 'jc', 820, 0.4, fb=1640, mouth='o', eyes='side_l')
            label(d, "CHASE: SITS FAR AWAY", WHITE, 960, 72)
    elif k == 'works':
        d = P(img, 'jb', 540, mouth='laugh', arm_up=True); x, y, S = sp(540, FB, 0.62, 600, 290); ball(img, x + 20, y - 130, 1.2, -30); d = ImageDraw.Draw(img)
        lines = [(s_, (80, 230, 120)) for tt_, s_ in [(T(23), "INJURIES: 0"), (T(24), "SACKS: 0"), (T(25), "TDs: 40")] if t >= tt_]
        if lines: board(d, lines, y0=820, w=600)
        else: label(d, "NEVER HEALTHIER", WHITE, 980, 84)
    elif k == 'strike':
        for i in range(3): monkey(d, 220 + i * 320, 1500, 0.9, angry=True, sign=["NO MORE", "STRIKE!", "UNFAIR"][i])
        label(d, "THE ZOO RUNS OUT" if t < T(27) else "MONKEYS ON STRIKE", WHITE, 900, 76)
    elif k == 'cow':
        if t < T(30):
            d = P(img, 'jb', 380, mouth='flat', eyes='side_r'); shades(d, 380, FB, 0.62); bowl(d, 800, 1500, 1.0, col=(120, 90, 60), t=t)
            label(d, "COW PLACENTA" if t < T(29) else "NOT THE SAME", WHITE, 980, 80)
        else:
            d = P(img, 'jb', 540, mouth='yell', eyes='sleep'); x, y, S = mouthpt(540, FB, 0.62); ph = min(1, (t - T(30)) / 0.8)
            d.polygon([(x - 20, y), (x + 20, y), (x + 90, y + 400 * ph), (x - 90, y + 400 * ph)], fill=(160, 200, 70))
            counter(d, "INTs: 3  +  PUKE", (255, 80, 80), y0=860)
    elif k == 'jungle':
        if t < T(33):
            d = P(img, 'trn', 300, 0.55, mouth='o', eyes='wide'); cooler(d, 560, 1700, 0.8, col=(240, 240, 245)); monkey(d, 820, 1500, 1.0, angry=True)
            label(d, "SCOUTS: IN THE JUNGLE" if t < T(32) else "ONE ANGRY MONKEY", WHITE, 960, 70)
        else:
            img = LOCK.copy(); d = P(img, 'jb', 540, mouth='smile', arm_up=True); shades(d, 540, FB, 0.62); spoon(d, 540, FB, 0.62, t); bowl(d, 820, 1600, 0.8, t=t)
            label(d, "JOE COOL", WHITE, 980, 90)
    elif k == 'outro':
        d = P(img, 'jb', 380, 0.5, fb=FB + 60, mouth='smug'); shades(d, 380, FB + 60, 0.5); bowl(d, 780, 1650, 0.8, t=t); vote(d, "EAT A MONKEY PLACENTA TO WIN?")
