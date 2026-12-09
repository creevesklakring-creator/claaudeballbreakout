T = lambda i: SENT[i][0]
PG = (24, 48, 40); PY = (255, 184, 28); GSK = (100, 65, 45)
CHARS['mg'] = player('0', GSK, PG, numcol=PY, stroke=WHITE, pants=PY, hair=(20, 15, 10), trim=PY)
CHARS['jl'] = player('10', (120, 80, 55), PG, numcol=PY, stroke=WHITE, pants=PY, hair=(20, 15, 10), beard='full', trim=PY)
CHARS['fan'] = civ((235, 200, 175), hair=(170, 120, 60), beard='full')
CHARS['fan2'] = civ((200, 150, 110), hair=(40, 30, 20))
CHARS['ff'] = civ((225, 185, 160), hair=(90, 60, 35), beard='mustache')
SCENES = [dict(k='intro', t=0.0, title='PEC FIRE'), dict(k='bio', t=T(1), title='AGENT ZERO'), dict(k='weapon', t=T(6), title='THE WEAPON'),
 dict(k='rub', t=T(8), title='THE RUB'), dict(k='fire', t=T(11), title='IGNITION'), dict(k='smell', t=T(14), title='THE SMELL'),
 dict(k='trick', t=T(15), title='PARTY TRICK'), dict(k='dec', t=T(18), title='DECEMBER'), dict(k='stands', t=T(21), title='THE STANDS'),
 dict(k='camp', t=T(22), title='CAMPFIRE'), dict(k='love', t=T(24), title='THE QB'), dict(k='post', t=T(25), title='THE PLAYOFFS'),
 dict(k='out', t=T(28), title='THE TD'), dict(k='zero', t=T(30), title='AGENT ZERO'), dict(k='outro', t=T(33), title='YOU DECIDE')]
def snowfield():
    im = stadium(PG, PY); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, H), fill=(235, 240, 250))
    for i in range(6): d.line((0, 1320 + i * 110, W, 1320 + i * 110), fill=(200, 210, 225), width=7)
    return im
FIELD = stadium(PG, PY); SNOW = snowfield(); LR = lockerroom((30, 70, 50))
STANDS = grad((40, 40, 60), (20, 20, 30))
BG = dict(intro=SNOW, bio=FIELD, weapon=LR, rub=LR, fire=LR, smell=LR, trick=LR, dec=SNOW, stands=STANDS, camp=STANDS, love=SNOW, post=SNOW, out=SNOW, zero=SNOW, outro=SNOW)
def flames(d, x, y, t, s=1.0):
    for i in range(7):
        ph = math.sin(t * 12 + i * 1.7); h = (120 + ph * 30 + (i % 3) * 40) * s; w = (40 + (i % 2) * 20) * s; cx = x + (i - 3) * 28 * s
        d.polygon([(cx - w, y), (cx + w, y), (cx + math.sin(t * 9 + i) * 12 * s, y - h)], fill=(255, 120, 20))
        d.polygon([(cx - w * 0.5, y), (cx + w * 0.5, y), (cx, y - h * 0.6)], fill=(255, 220, 60))
def sparks(d, x, y, t, s=1.0):
    for i in range(10):
        ph = (t * 2 + i / 10) % 1; a = i * 0.63; d.ellipse((x + math.cos(a) * ph * 200 * s - 5, y + math.sin(a) * ph * 160 * s - ph * 100 - 5, x + math.cos(a) * ph * 200 * s + 5, y + math.sin(a) * ph * 160 * s - ph * 100 + 5), fill=(255, 230, 80))
def smoke(d, x, y, t, s=1.0):
    for i in range(5):
        ph = (t * 0.8 + i / 5) % 1; r = (18 + ph * 40) * s; ox = x + 120 * s + ph * 260 * s; d.ellipse((ox - r, y - ph * 200 * s - r, ox + r, y - ph * 200 * s + r), fill=(170, 170, 175))
def MG(img, x, sc=0.62, fb=None, t=0, bare=False, rub=False, fire=0, **kw):
    fb = FB if fb is None else fb
    sh = math.sin(t * 40) * 6 if rub else 0
    d = P(img, 'mg', x + sh, sc, fb=fb, **kw)
    if bare: chest_skin(d, x + sh, fb, sc, GSK)
    cx, cy, S = sp(x, fb, sc, 450, 700)
    if rub:
        for s in (-1, 1): d.line((cx + s * 150 * S, cy - 40 * S, cx + s * 220 * S, cy - 40 * S), fill=WHITE, width=6); d.line((cx + s * 150 * S, cy + 20 * S, cx + s * 230 * S, cy + 20 * S), fill=WHITE, width=6)
    if fire >= 1: smoke(d, cx, cy - 40 * S, t, S)
    if fire >= 2: sparks(d, cx, cy, t, S * 1.5)
    if fire >= 3: flames(d, cx, cy - 60 * S, t, S * 0.9)
    return d
def brat(d, x0, y0, x1, y1):
    d.line((x0, y0, x1, y1), fill=(140, 100, 60), width=8); d.rounded_rectangle((x1 - 40, y1 - 14, x1 + 40, y1 + 14), 14, fill=(170, 90, 50), outline=(80, 40, 20), width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = MG(img, 540, 0.7, t=t, fire=3, mouth='laugh', eyes='wide'); snow(d, t, 30)
        label(d, "MATTHEW GOLDEN: PEC FIRE", PY, 880, 80)
    elif k == 'bio':
        d = MG(img, 770, mouth='smug')
        card(d, t, [(T(1), "MATTHEW GOLDEN"), (T(2), "PACKERS WR"), (T(3), "#0"), (T(4), "1ST PACKER IN #0"), (T(5), "AGENT ZERO")], hl=PY, size=44, gap=72)
    elif k == 'weapon':
        d = MG(img, 540, 0.7, bare=t >= T(7), mouth='smug', eyes='side_l')
        label(d, "A SECRET WEAPON" if t < T(7) else "HIS PECS", PY, 880, 90)
    elif k == 'rub':
        d = MG(img, 540, 0.7, bare=True, rub=True, t=t, mouth='flat', eyes='angry')
        label(d, step(t, [(T(8), "SQUEEZE + RUB"), (T(9), "FASTER"), (T(10), "AND FASTER")]), WHITE, 880, 90)
    elif k == 'fire':
        f = 1 if t < T(12) else (2 if t < T(13) else 3)
        d = MG(img, 540, 0.7, bare=True, rub=True, t=t, fire=f, mouth='o' if f < 3 else 'laugh', eyes='wide')
        label(d, ["SMOKE", "SPARKS", "FIRE"][f - 1], (255, 140, 40), 880, 110)
    elif k == 'smell':
        d = MG(img, 400, 0.66, bare=True, t=t, fire=1, mouth='smug'); stink(d, 300, 1250, t)
        d.rounded_rectangle((760, 1350, 900, 1650), 20, fill=(200, 30, 40), outline=(20, 20, 20), width=6); d.rectangle((790, 1300, 870, 1350), fill=WHITE, outline=(20, 20, 20), width=4); text(d, (830, 1500), "OLD\nSPICE", F(FL, 34), fill=WHITE, stroke=0)
        label(d, "BURNT CHEST HAIR + OLD SPICE", WHITE, 880, 64)
    elif k == 'trick':
        d = MG(img, 360, 0.62, bare=True, t=t, fire=3, mouth='laugh')
        if t < T(17):
            d.rectangle((640, 1500, 960, 1640), fill=(250, 220, 230), outline=(20, 20, 20), width=6)
            for i in range(5): x = 680 + i * 60; d.rectangle((x - 6, 1440, x + 6, 1500), fill=(120, 180, 240)); flames(d, x, 1440, t + i, 0.15)
        else: brat(d, 520, 1500, 840, 1300); d.ellipse((800, 1270, 880, 1330), fill=WHITE, outline=(120, 90, 60), width=4)
        label(d, step(t, [(T(15), "A PARTY TRICK"), (T(16), "BIRTHDAY CANDLES"), (T(17), "S'MORES AT PRACTICE")]), WHITE, 880, 80)
    elif k == 'dec':
        board(d, [("LAMBEAU: 2°F", (120, 190, 255))], y0=860, w=520)
        for x in (200, 540, 880): d = P(img, 'fan' if x != 540 else 'fan2', x, 0.5, mouth='o', eyes='sleep', angle=math.sin(t * 30 + x) * 3)
        snow(d, t, 60)
    elif k == 'stands':
        for i in range(4): d.rectangle((0, 1200 + i * 170, W, 1230 + i * 170), fill=(90, 90, 100))
        d = P(img, 'fan', 220, 0.45, fb=1500, mouth='o'); d = P(img, 'fan2', 860, 0.45, fb=1500, mouth='o')
        d = MG(img, 540, 0.66, bare=True, rub=True, t=t, fire=3, mouth='yell', eyes='angry'); snow(d, t, 30)
        label(d, "RIPS JERSEY OPEN. RUBS.", PY, 880, 80)
    elif k == 'camp':
        d = MG(img, 540, 0.62, bare=True, t=t, fire=3, mouth='smile')
        for i, (x, kk) in enumerate(((160, 'fan'), (340, 'fan2'), (760, 'fan'), (930, 'fan2'))): d = P(img, kk, x, 0.45, fb=FB + 40, mouth='laugh', eyes='sleep')
        if t >= T(23):
            cx, cy, S = sp(540, FB, 0.62, 450, 560); brat(d, 200, 1450, cx - 60, cy); brat(d, 880, 1450, cx + 60, cy)
        snow(d, t, 30); label(d, "HUDDLE AROUND THE CHEST" if t < T(23) else "BRATS ON HIS COLLARBONE", WHITE, 880, 70)
    elif k == 'love':
        d = MG(img, 380, 0.62, bare=True, t=t, fire=3, mouth='smile'); d = P(img, 'jl', 780, 0.62, mouth='smile', eyes='sleep', arm_up=True); snow(d, t, 30)
        label(d, "JORDAN LOVE: HAND WARMER", WHITE, 880, 76)
    elif k == 'post':
        if t < T(26): d = MG(img, 540, 0.66, bare=True, rub=True, t=t, fire=3, mouth='yell', eyes='angry'); label(d, "RUBS TOO HARD", (255, 140, 40), 880, 90)
        else:
            d.rectangle((520, 1100, 560, 1700), fill=PY); d.rectangle((300, 1100, 780, 1140), fill=PY); d.rectangle((300, 800, 330, 1140), fill=PY); d.rectangle((750, 800, 780, 1140), fill=PY)
            for x in (315, 765): flames(d, x, 820, t, 0.8)
            flames(d, 540, 1100, t, 1.0)
            if t >= T(27): d = P(img, 'ff', 860, 0.5, mouth='yell', eyes='wide'); x, y, S = sp(860, FB, 0.5, 450, 150); d.chord((x - 140, y - 60, x + 140, y + 90), 180, 360, fill=(220, 30, 30), outline=(20, 20, 20), width=5)
            label(d, "GOALPOST: ON FIRE" if t < T(27) else "FIRE DEPT: 4TH QUARTER", (255, 140, 40), 880, 76)
    elif k == 'out':
        if t < T(29): d = MG(img, 540, 0.62, bare=True, t=t, fire=3, mouth='laugh', arm_up=True); label(d, "TOUCHDOWN ANYWAY", PY, 880, 90)
        else:
            d = P(img, 'mg', 540, 0.6, fb=1900, angle=90, mouth='smile', eyes='sleep'); d.ellipse((240, 1700, 840, 1900), fill=WHITE); smoke(d, 540, 1700, t, 1.4)
            text(d, (540, 1250), "*TSSSS*", F(FL, 90), fill=WHITE, stroke=10); label(d, "PUTS HIMSELF OUT IN THE SNOW", WHITE, 880, 64)
    elif k == 'zero':
        lines = [("AGENT ZERO", PY)]
        if t >= T(31): lines.append(("ZERO DEGREES", (120, 190, 255)))
        if t >= T(32): lines.append(("ZERO PROBLEM", WHITE))
        board(d, lines, y0=860, w=560); d = MG(img, 540, 0.58, bare=True, t=t, fire=3, mouth='smug'); snow(d, t, 30)
    elif k == 'outro':
        d = MG(img, 380, 0.55, bare=True, t=t, fire=3, mouth='laugh'); cx, cy, S = sp(380, FB, 0.55, 450, 560); brat(d, 900, 1650, cx + 60, cy); snow(d, t, 30)
        vote(d, "ROAST A BRAT ON GOLDEN'S PECS?")
