T = lambda i: SENT[i][0]
FR = (167, 25, 48); FK = (16, 24, 32); MILK = (250, 250, 245)
CHARS['bj'] = player('7', (100, 65, 45), FK, numcol=FR, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=FR)
CHARS['bjpj'] = player('7', (100, 65, 45), FR, numcol=WHITE, stroke=FK, pants=FR, hair=(20, 15, 10), beard='stubble', trim=WHITE)
CHARS['ks'] = coach((232, 196, 170), FK, hair=(60, 50, 40))
CHARS['fan'] = civ((200, 150, 110), hair=(40, 30, 20))
CHARS['fan2'] = civ((235, 200, 175), hair=(170, 120, 60))
SCENES = [dict(k='intro', t=0.0, title='BIJAN BRIE'), dict(k='bio', t=T(1), title='THE RB'), dict(k='wake', t=T(5), title='ONE MORNING'),
 dict(k='opp', t=T(8), title='THE FALCONS'), dict(k='milk', t=T(10), title='THE MACHINE'), dict(k='vat', t=T(13), title='THE PROCESS'),
 dict(k='brand', t=T(17), title='THE PRODUCT'), dict(k='taste', t=T(18), title='TASTING NOTES'), dict(k='stand', t=T(21), title='CONCESSIONS'),
 dict(k='win', t=T(23), title='GAME DAY'), dict(k='sales', t=T(24), title='WEEK 9'), dict(k='outro', t=T(25), title='YOU DECIDE')]
FIELD = stadium(FR, FK)
LR = lockerroom((120, 30, 40))
BG = dict(intro=FIELD, bio=FIELD, wake=night_bg(), opp=office_bg(), milk=LR, vat=LR, brand=grad((250, 230, 150), (240, 200, 90)), taste=grad((250, 230, 150), (240, 200, 90)),
 stand=FIELD, win=FIELD, sales=FIELD, outro=FIELD)
def wet(d, cx, fb, sc, t, r=40):
    for s in (-1, 1):
        x, y, S = chestpt(cx, fb, sc, s); R = r * S
        d.ellipse((x - R, y - R, x + R, y + R), fill=MILK, outline=(200, 200, 200), width=max(2, int(4 * S))); drip(d, x, y + R * 0.6, t, MILK, S)
def cheese(d, x, y, s=1.0, cut=True):
    d.ellipse((x - 150 * s, y - 50 * s, x + 150 * s, y + 50 * s), fill=(220, 180, 40), outline=(20, 20, 20), width=5)
    d.rectangle((x - 150 * s, y - 120 * s, x + 150 * s, y), fill=(250, 215, 70)); d.line((x - 150 * s, y - 120 * s, x - 150 * s, y), fill=(20, 20, 20), width=5); d.line((x + 150 * s, y - 120 * s, x + 150 * s, y), fill=(20, 20, 20), width=5)
    d.ellipse((x - 150 * s, y - 170 * s, x + 150 * s, y - 70 * s), fill=(255, 225, 90), outline=(20, 20, 20), width=5)
    for i in range(4): d.ellipse((x - 100 * s + i * 60 * s, y - 70 * s + (i % 2) * 30 * s, x - 75 * s + i * 60 * s, y - 50 * s + (i % 2) * 30 * s), fill=(200, 160, 30))
    if cut: d.polygon([(x, y - 120 * s), (x + 150 * s, y - 120 * s), (x + 110 * s, y - 155 * s)], fill=(220, 180, 40), outline=(20, 20, 20))
def BJ(img, x, sc=0.62, fb=None, t=0, milk=True, key='bj', r=40, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw)
    if milk: wet(d, x, fb, sc, t, r)
    return d
def hoses(d, cx, fb, sc, t, bx, by):
    for s in (-1, 1):
        x, y, S = chestpt(cx, fb, sc, s)
        d.ellipse((x - 30 * S, y - 30 * S, x + 30 * S, y + 30 * S), fill=(180, 180, 190), outline=(20, 20, 20), width=4)
        d.line([(x, y), ((x + bx) / 2 + s * 40, y + 120), (bx + s * 30, by - 60)], fill=(220, 220, 230), width=16)
        ph = (t * 2 + s * 0.3) % 1; px = x + (bx - x) * ph; py = y + (by - 60 - y) * ph; d.ellipse((px - 10, py - 10, px + 10, py + 10), fill=MILK)
    d.rounded_rectangle((bx - 90, by - 70, bx + 90, by + 90), 20, fill=(170, 170, 180), outline=(20, 20, 20), width=6); d.ellipse((bx - 85, by - 90, bx + 85, by - 50), fill=MILK, outline=(20, 20, 20), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BJ(img, 360, 0.66, t=t, r=50, mouth='o', eyes='wide'); cheese(d, 800, 1720, 1.0)
        label(d, "BIJAN MILK -> BIJAN CHEESE", MILK, 960, 72)
    elif k == 'bio':
        d = BJ(img, 770, milk=False, mouth='smile')
        card(d, t, [(T(1), "BIJAN ROBINSON"), (T(2), "FALCONS RB"), (T(3), "#7"), (T(4), "ONE OF THE BEST")], hl=FR, size=46, gap=74)
    elif k == 'wake':
        d = BJ(img, 540, 0.64, t=t, key='bjpj', milk=t >= T(5) + 1.2, r=55, mouth='o', eyes='wide'); nightcap(d, 540, FB, 0.64, FK)
        label(d, step(t, [(T(5), "SHIRT: SOAKED"), (T(6), "LACTATING"), (T(7), "A LOT")]), MILK, 960, 90)
    elif k == 'opp':
        d = P(img, 'ks', 540, 0.66, mouth='smug' if t >= T(9) else 'flat', eyes='side_r')
        if t >= T(9):
            for i in range(5): text(d, (180 + i * 180, 1150 + math.sin(t * 5 + i) * 30), "$", F(FL, 100), fill=(90, 200, 90), stroke=8)
        label(d, "DON'T PANIC" if t < T(9) else "AN OPPORTUNITY", WHITE, 960, 90)
    elif k == 'milk':
        d = BJ(img, 380, 0.62, t=t, milk=False, mouth='flat', eyes='side_r'); hoses(d, 380, FB, 0.62, t, 830, 1700)
        label(d, step(t, [(T(10), "MILKING MACHINE"), (T(11), "TWICE A DAY"), (T(12), "BEFORE + AFTER PRACTICE")]), WHITE, 960, 76)
    elif k == 'vat':
        d.rounded_rectangle((220, 1300, 860, 1800), 40, fill=(190, 190, 200), outline=(20, 20, 20), width=10); d.ellipse((230, 1260, 850, 1360), fill=MILK if t < T(14) else (245, 240, 200), outline=(20, 20, 20), width=6)
        if t >= T(15):
            a = math.sin(t * 4) * 0.4; d.line((540, 1310, 540 + math.sin(a) * 400, 1310 - math.cos(a) * 400), fill=(150, 100, 50), width=24); d.ellipse((520 + math.sin(a) * 80 - 30, 1280, 560 + math.sin(a) * 80 + 30, 1340), fill=(150, 100, 50))
        if t >= T(14) and t < T(15): d.rounded_rectangle((700, 1050, 820, 1230), 16, fill=WHITE, outline=(20, 20, 20), width=5); text(d, (760, 1140), "RENNET", F(FL, 26), fill=(20, 20, 20), stroke=0)
        if t >= T(16): img = BG['vat'].copy(); d = ImageDraw.Draw(img); d.rectangle((260, 1150, 820, 1250), fill=WHITE, outline=(20, 20, 20), width=6); text(d, (540, 1200), "VISITORS", F(FL, 60), fill=(20, 20, 20), stroke=0); cheese(d, 540, 1700, 1.2, cut=False); flies(d, 540, 1450, t, 5)
        label(d, step(t, [(T(13), "STEEL VAT"), (T(14), "ADD RENNET"), (T(15), "CANOE PADDLE"), (T(16), "AGED 6 WEEKS")]), WHITE, 960, 84)
    elif k == 'brand':
        cheese(d, 540, 1650, 1.6); d.rounded_rectangle((180, 1000, 900, 1180), 30, fill=FR, outline=(20, 20, 20), width=8); text(d, (540, 1090), "BIJAN BRIE", F(FL, 100), fill=WHITE, stroke=8)
    elif k == 'taste':
        cheese(d, 540, 1650, 1.6)
        if t >= T(20): stink(d, 420, 1400, t); stink(d, 660, 1400, t + 0.5); flies(d, 540, 1300, t, 5)
        label(d, step(t, [(T(18), "YELLOW"), (T(19), "SOFT"), (T(20), "SWEATY SHIN GUARD")]), (250, 215, 70), 1080, 96)
    elif k == 'stand':
        d.rectangle((60, 1100, 1020, 1200), fill=FR, outline=(20, 20, 20), width=6); text(d, (540, 1150), "BIJAN BRIE  $18 / SLICE", F(FL, 56), fill=WHITE, stroke=6)
        d.rectangle((60, 1200, 1020, 1500), fill=(120, 80, 50))
        for i, x in enumerate((180, 400, 620, 840)): d = P(img, 'fan' if i % 2 else 'fan2', x, 0.42, fb=FB - 20, mouth='smile' if t < T(22) else 'laugh')
        label(d, "$18 A SLICE" if t < T(22) else "LINE AROUND THE STADIUM", WHITE, 960, 76)
    elif k == 'win':
        f = int(t * 4) % 2; d = BJ(img, 330, 0.6, t=t, milk=False, mouth='laugh', arm_up=bool(f), angle=6 if f else -6)
        d = P(img, 'fan', 800, 0.5, fb=FB + 10, angle=80 if t > T(23) + 2.5 else 0, mouth='o', eyes='sleep' if t > T(23) + 2.5 else 'normal'); cheese(d, 930, 1700, 0.4)
        label(d, "THE DIRTY BIRD" if t < T(23) + 2.5 else "SEC 112: FAINTED", WHITE, 960, 80)
    elif k == 'sales':
        board(d, [("BIJAN BRIE: #1", (250, 215, 70)), ("HOT DOGS: #2", (200, 200, 200))], y0=860, w=700)
        d = BJ(img, 540, 0.58, t=t, milk=False, mouth='smug'); cheese(d, 870, 1780, 0.6)
    elif k == 'outro':
        d = BJ(img, 330, 0.55, t=t, r=45, mouth='smile'); cheese(d, 800, 1780, 0.8)
        vote(d, "$18 FOR A SLICE OF BIJAN BRIE?")
