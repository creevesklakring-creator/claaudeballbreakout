T = lambda i: SENT[i][0]
FR = (167, 25, 48); FK = (16, 24, 32); CSK = (95, 62, 44)
CHARS['cj'] = player('26', CSK, FK, numcol=FR, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=FR)
CHARS['cjpj'] = player('26', CSK, FR, numcol=WHITE, stroke=FK, pants=FR, hair=(20, 15, 10), beard='stubble', trim=WHITE)
CHARS['wr'] = player('11', (200, 160, 125), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['fan'] = civ((200, 150, 110), hair=(40, 30, 20))
CHARS['fan2'] = civ((235, 200, 175), hair=(170, 120, 60))
SCENES = [dict(k='intro', t=0.0, title='NIPPLE AFROS'), dict(k='bio', t=T(1), title='THE CORNER'), dict(k='wake', t=T(6), title='ONE MORNING'),
 dict(k='fro', t=T(7), title='THE AFROS'), dict(k='shave', t=T(11), title='THE SHAVE'), dict(k='sun', t=T(14), title='SUNDAY'),
 dict(k='lost', t=T(17), title='LOST INSIDE'), dict(k='picks', t=T(19), title='THE PICKS'), dict(k='stats', t=T(22), title='THE STATS'),
 dict(k='fans', t=T(24), title='THE FANS'), dict(k='outro', t=T(26), title='YOU DECIDE')]
FIELD = stadium(FR, FK)
BG = dict(intro=FIELD, bio=FIELD, wake=night_bg(), fro=night_bg(), shave=grad((200, 220, 230), (150, 170, 185)), sun=FIELD, lost=FIELD, picks=lockerroom((120, 30, 40)), stats=FIELD, fans=FIELD, outro=FIELD)
def afro(d, x, y, R, t=0, picks=0):
    rnd = random.Random(int(x) + 7)
    for i in range(16):
        a = i * 0.3927; r2 = R * 0.38; px, py = x + math.cos(a) * R * 0.72, y + math.sin(a) * R * 0.72 + math.sin(t * 3 + i) * 2
        d.ellipse((px - r2, py - r2, px + r2, py + r2), fill=(60, 42, 28), outline=(15, 10, 5), width=3)
    d.ellipse((x - R * 0.85, y - R * 0.85, x + R * 0.85, y + R * 0.85), fill=(70, 50, 34))
    for i in range(10):
        px, py = x + rnd.uniform(-R * 0.6, R * 0.6), y + rnd.uniform(-R * 0.6, R * 0.6); d.arc((px - 14, py - 14, px + 14, py + 14), 0, 200, fill=(70, 55, 40), width=3)
    for i in range(picks):
        px = x - R * 0.4 + i * R * 0.4; d.rectangle((px - 6, y - R - 50, px + 6, y - R * 0.3), fill=(230, 60, 60)); d.rounded_rectangle((px - 22, y - R - 70, px + 22, y - R - 40), 8, fill=FK)
def fros(d, cx, fb, sc, R, t=0, picks=0):
    for s in (-1, 1):
        x, y, S = chestpt(cx, fb, sc, s); afro(d, x + s * R * S * 0.6, y - R * S * 0.2, R * S, t, picks)
def CJ(img, x, sc=0.62, fb=None, R=0, t=0, key='cj', skin=False, picks=0, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw)
    if skin: chest_skin(d, x, fb, sc, CSK, nips=False)
    if R: fros(d, x, fb, sc, R, t, picks)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = CJ(img, 540, 0.7, R=85 + min(20, t * 5), t=t, mouth="o", eyes="wide"); label(d, "CJ HENDERSON: NIPPLE AFROS", WHITE, 960, 70)
    elif k == 'bio':
        d = CJ(img, 770, mouth='smile' if t < T(5) else 'laugh')
        card(d, t, [(T(1), "CJ HENDERSON"), (T(2), "FALCONS CB"), (T(3), "#26"), (T(4), "FORMER 1ST ROUNDER"), (T(5), "JUST GOT PAID")], hl=FR, size=44, gap=72)
    elif k == 'wake':
        d = CJ(img, 540, 0.68, key='cjpj', skin=True, R=70, t=t, mouth='yell', eyes='wide'); nightcap(d, 540, FB, 0.68, FK)
        text(d, (540, 1060), "AAAAAH!", F(FL, 90), fill=(255, 90, 90), stroke=10)
    elif k == 'fro':
        d = CJ(img, 540, 1.3, fb=FB + 500, key='cjpj', skin=True, R=80, t=t, mouth='o', eyes='side_l')
        if t >= T(10):
            for i in range(6):
                ph = (t * 0.5 + i / 6) % 1; x, y = 200 + i * 140, 1500 - ph * 700; d.line((x, y, x + 10, y + 30), fill=(60, 50, 40), width=3); d.ellipse((x - 12, y - 12, x + 12, y + 12), outline=(240, 240, 240), width=3)
        label(d, step(t, [(T(7), "TWO FLUFFY AFROS"), (T(8), "ONE ON EACH"), (T(9), "PERFECTLY ROUND"), (T(10), "LIKE DANDELIONS")]), WHITE, 880, 84)
    elif k == 'shave':
        R = 70 if t < T(12) else (20 if t < T(12) + 0.6 else 70 + (t - T(12)) * 18)
        d = CJ(img, 540, 0.7, skin=True, R=R, t=t, mouth='flat' if t < T(12) else 'o', eyes='angry' if t < T(12) else 'wide', arm_up=t < T(12))
        if t < T(12):
            x, y, S = sp(540, FB, 0.7, 590, 300); d.rounded_rectangle((x - 30, y - 10, x + 30, y + 120), 10, fill=(80, 140, 220), outline=(20, 20, 20), width=5); d.rectangle((x - 50, y - 30, x + 50, y), fill=(200, 200, 210), outline=(20, 20, 20), width=4)
        label(d, step(t, [(T(11), "SHAVE THEM"), (T(12), "BACK BY LUNCH"), (T(13), "BIGGER")]), WHITE, 960, 90)
    elif k == 'sun':
        if t < T(15): d = CJ(img, 540, 0.66, R=130, t=t, mouth='smug'); text(d, (540, 1040), "*RIIIP*", F(FL, 70), fill=(255, 220, 0), stroke=8); label(d, "BUSTING OUT OF HIS PADS", WHITE, 960, 70)
        else:
            d = P(img, 'wr', 820, 0.55, mouth='o', eyes='wide'); d = CJ(img, 360, 0.6, R=130, t=t, mouth='laugh', eyes='angry')
            if t >= T(16): bx = 560 + ((t * 3) % 1) * 200; ball(img, bx, 1300 - math.sin(((t * 3) % 1) * 3.14) * 120, 0.8); d = ImageDraw.Draw(img); text(d, (620, 1100), "BOING", F(FL, 60), fill=WHITE, stroke=8)
            label(d, "COVERS WITH THE AFROS" if t < T(16) else "PASSES BOUNCE OFF", WHITE, 960, 72)
    elif k == 'lost':
        d = CJ(img, 540, 0.66, R=170, t=t, mouth='laugh')
        if t < T(18): text(d, (540, 1100), "HELP!", F(FL, 70), fill=WHITE, stroke=8)
        else:
            d = P(img, 'wr', 880, 0.5, mouth='o', eyes='wide', arm_up=True); x, y, S = sp(880, FB, 0.5, 590, 300)
            d.line((x - 10, y - 40, x + 10, y - 160), fill=(240, 200, 60), width=14); d.polygon([(x + 10, y - 160), (x + 4, y - 190), (x + 18, y - 160)], fill=(60, 50, 40)); d.ellipse((x - 70, y - 120, x - 40, y - 90), outline=(240, 200, 60), width=6)
        label(d, "RECEIVER: LOST INSIDE" if t < T(18) else "FOUND: A PENCIL + AN EARRING", WHITE, 960, 64)
    elif k == 'picks':
        d = CJ(img, 540, 0.68, R=130, t=t, picks=3, mouth='smug')
        label(d, step(t, [(T(19), "THE FALCONS GET CREATIVE"), (T(20), "HAIR PICKS IN GAMES"), (T(21), "COMBED AT HALFTIME")]), WHITE, 880, 70)
    elif k == 'stats':
        board(d, [("INTERCEPTIONS: 0", (240, 80, 80))] + ([("AFRO PICKS: 41", (120, 220, 120))] if t >= T(23) else []), y0=860, w=720)
        d = CJ(img, 540, 0.58, R=120, t=t, picks=3, mouth='smug')
    elif k == 'fans':
        if t < T(25):
            for i, x in enumerate((180, 420, 660, 900)):
                d = P(img, 'fan' if i % 2 else 'fan2', x, 0.45, mouth='laugh'); fros(d, x, FB, 0.45, 90, t)
            label(d, "FANS: NIPPLE AFROS", WHITE, 960, 80)
        else:
            d.rectangle((140, 1100, 940, 1700), fill=(240, 240, 240), outline=(20, 20, 20), width=8); text(d, (540, 1180), "TEAM STORE", F(FL, 64), fill=FR, stroke=0)
            afro(d, 380, 1450, 80); afro(d, 700, 1450, 80); stamp(img, "SOLD OUT", 540, 1450, T(25) + 0.3, t, size=120)
    elif k == 'outro':
        d = CJ(img, 540, 0.55, R=110, t=t, picks=2, mouth='smile'); vote2(d, "WOULD YOU RATHER HAVE...", "AN INTERCEPTION", "NIPPLE AFROS")
