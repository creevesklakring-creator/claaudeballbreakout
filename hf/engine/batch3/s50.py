T = lambda i: SENT[i][0]
GB = (24, 48, 40); GG = (255, 184, 28)
CHARS['lv'] = player('90', (238, 205, 180), GB, numcol=WHITE, stroke=GG, hair=(140, 100, 60), style='swoop', beard='stubble', big=True, pants=GG, trim=GG)
CHARS['qb'] = player('7', (200, 160, 125), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130))
CHARS['coach'] = coach((230, 195, 170), GB, hair=(80, 60, 40))
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
CHARS['fan'] = civ((230, 192, 165), outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE CLONING'), dict(k='lv', t=T(1), title='HERCULES'), dict(k='split', t=T(5), title='WEEK 6'),
 dict(k='two', t=T(10), title='TWO OF HIM'), dict(k='four', t=T(16), title='FOUR OF HIM'), dict(k='w10', t=T(19), title='WEEK 10'),
 dict(k='sharpie', t=T(23), title='THE JERSEYS'), dict(k='sacks', t=T(26), title='UNSTOPPABLE'), dict(k='eat', t=T(28), title='THE APPETITE'),
 dict(k='play', t=T(31), title='THE PLAYOFFS'), dict(k='outro', t=T(33), title='YOU DECIDE')]
FIELD = stadium(GB, GG); LOCK = lockerroom((30, 70, 50))
def sauna():
    im = grad((180, 130, 90), (140, 95, 60)); d = ImageDraw.Draw(im)
    for i in range(20): d.line((0, 870 + i * 55, W, 870 + i * 55), fill=(120, 80, 50), width=4)
    return im
BG = dict(intro=FIELD, lv=FIELD, split=FIELD, two=FIELD, four=FIELD, w10=FIELD, sharpie=LOCK, sacks=FIELD, eat=grad((200, 200, 190), (160, 160, 150)), play=FIELD, outro=FIELD)
def clones(img, n, sc, y0=FB, cols=None, mouth='laugh', label_nums=False, t=0):
    cols = cols or n; rows = math.ceil(n / cols); d = ImageDraw.Draw(img)
    for r in range(rows):
        for c in range(cols):
            i = r * cols + c
            if i >= n: break
            x = W * (c + 0.5) / cols + (math.sin(t * 3 + i) * 6)
            fb = y0 - (rows - 1 - r) * 220 * sc / 0.3
            d = P(img, 'lv', x, sc, fb=fb, mouth=mouth, eyes='normal', arm_up=(i + int(t * 2)) % 3 == 0)
            if label_nums:
                xx, yy, S = sp(x, fb, sc, 450, 760); d.rectangle((xx - 120 * S, yy - 90 * S, xx + 120 * S, yy + 90 * S), fill=GB)
                text(d, (xx, yy), str(i + 1), F(FL, int(120 * S)), fill=(240, 240, 240), stroke=0)
    return d
def wedge(d, x, y, s=1.0):
    d.polygon([(x - 60 * s, y + 30 * s), (x + 60 * s, y + 30 * s), (x, y - 50 * s)], fill=(250, 200, 40), outline=(160, 120, 10))
    for i in range(3): d.ellipse((x - 30 * s + i * 22 * s, y - 5 * s + (i % 2) * 15 * s, x - 18 * s + i * 22 * s, y + 7 * s + (i % 2) * 15 * s), fill=(220, 160, 20))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = clones(img, 6, 0.35, cols=3, t=t); label(d, "AMOEBA MODE", GG, 960, 90)
    elif k == 'lv':
        d = P(img, 'lv', 760, mouth='smug', arm_up=t >= T(4)); card(d, t, [(T(1), "LUKAS VAN NESS"), (T(2), "PACKERS EDGE"), (T(3), "#90"), (T(4), "\"HERCULES\"")], hl=GG)
    elif k == 'split':
        if t < T(8):
            if t < T(6): d = P(img, 'qb', 760, 0.5, fb=1800, angle=80, mouth='o', eyes='wide')
            d = P(img, 'lv', 400 if t < T(6) else 540, mouth='yell' if t < T(7) else 'smug', arm_up=t >= T(6))
            label(d, step(t, [(T(5), "SACK"), (T(6), "CELEBRATES"), (T(7), "FLEXES")]), WHITE, 980, 90)
        else:
            p = min(1, (t - T(8)) / 1.0)
            d = P(img, 'lv', 540 - p * 220, 0.62, mouth='o', eyes='wide'); d = P(img, 'lv', 540 + p * 220, 0.62, mouth='o', eyes='wide')
            if p < 1: d.line((540, 900, 540, 1900), fill=WHITE, width=int(10 + 30 * (1 - p)))
            label(d, "*SPLIT*" if t < T(9) else "LIKE AN AMOEBA", WHITE, 980, 90)
    elif k == 'two':
        if t < T(14):
            d = clones(img, 2, 0.6, t=t, mouth='smug')
            label(d, step(t, [(T(10), "TWO OF HIM"), (T(11), "SAME NUMBER"), (T(12), "SAME FACE"), (T(13), "SAME MULLET")]), GG, 980, 80)
        else:
            d = P(img, 'coach', 200, 0.5, mouth='o', eyes='wide', headset=True); d = P(img, 'ref', 880, 0.5, mouth='yell', arm_up=t >= T(15)); d = clones(img, 2, 0.45, t=t)
            d = P(img, 'coach', 200, 0.5, mouth='o', eyes='wide', headset=True); d = P(img, 'ref', 880, 0.5, mouth='yell', arm_up=t >= T(15))
            if t >= T(15): flag(d, 880, 950, t); label(d, "12 MEN: FLAG", WHITE, 980, 80)
            else: label(d, "COACHES: CONFUSED", WHITE, 980, 76)
    elif k == 'four':
        if t < T(18): d = clones(img, 2, 0.5, t=t); label(d, "ANOTHER SACK... *SPLIT*", WHITE, 980, 70)
        else: d = clones(img, 4, 0.4, t=t); label(d, "NOW THERE ARE FOUR", GG, 980, 80)
    elif k == 'w10':
        if t < T(20): d = clones(img, 16, 0.18, cols=8, t=t); counter(d, "VAN NESSES: 16", GG, y0=860)
        elif t < T(22): d = clones(img, 8, 0.22, cols=8, t=t, y0=1750); d = clones(img, 8, 0.22, cols=8, t=t, y0=1500); bench(d, 1760); label(d, "THE LINE + THE BENCH", WHITE, 980, 72)
        else:
            img = sauna(); d = clones(img, 12, 0.2, cols=6, t=t, mouth='flat'); sweat(d, 540, 1900, 1.0, t, n=10); label(d, "THE SAUNA: FULL", WHITE, 960, 80)
    elif k == 'sharpie':
        if t < T(25):
            d = clones(img, 6, 0.3, cols=3, t=t, label_nums=t >= T(24), mouth='smug')
            label(d, "OUT OF #90 JERSEYS" if t < T(24) else "SHARPIE NUMBERS", WHITE, 960, 72)
        else:
            d.rectangle((420, 900, 660, 1500), fill=(40, 90, 60), outline=(20, 50, 30), width=8)
            for i, x in enumerate((260, 820)):
                d = P(img, 'lv', x, 0.5, mouth='yell', eyes='angry', arm_up=True); xx, yy, S = sp(x, FB, 0.5, 450, 760)
                d.rectangle((xx - 120 * S, yy - 90 * S, xx + 120 * S, yy + 90 * S), fill=GB); text(d, (xx, yy), ["3", "11"][i], F(FL, int(120 * S)), fill=WHITE, stroke=0)
            label(d, "#3 VS #11: LOCKER WAR", WHITE, 960, 70)
    elif k == 'sacks':
        d = P(img, 'qb', 540, 0.55, fb=1820, angle=80, mouth='o', eyes='wide')
        for i, x in enumerate((180, 400, 680, 900)): d = P(img, 'lv', x, 0.4, fb=1700 - (i % 2) * 60, mouth='yell', eyes='angry', arm_up=True)
        label(d, "SACKED BY 4 HERCULESES", WHITE, 960, 70)
    elif k == 'eat':
        if t < T(30):
            d.rectangle((100, 1450, 980, 1520), fill=(150, 110, 80))
            d = clones(img, 6, 0.28, cols=6, t=t, mouth='laugh', y0=1780)
            for i in range(6): wedge(d, 100 + i * 175, 1420, 0.5)
            if t >= T(29): counter(d, "CAFETERIA: BROKE", (255, 80, 80), y0=860)
            else: label(d, "THEY EAT EVERYTHING", WHITE, 960, 76)
        else:
            img = FIELD.copy(); d = P(img, 'fan', 760, 0.55, mouth='o', eyes='wide')
            hx, hy, S = sp(760, FB, 0.55, 450, 130); wedge(d, hx, hy - 30, 1.3)
            d = P(img, 'lv', 330, 0.6, mouth='laugh', arm_up=True); label(d, "EATING CHEESE HATS", GG, 980, 80)
    elif k == 'play':
        if t < T(32): d = clones(img, 40, 0.11, cols=10, t=t, y0=1880); counter(d, "VAN NESSES: 112", GG, y0=860)
        else:
            img = grad((120, 160, 220), (190, 220, 250)); d = ImageDraw.Draw(img); clones(img, 60, 0.09, cols=12, t=t, y0=1880); d = ImageDraw.Draw(img)
            label(d, "THE WHOLE STADIUM", GG, 900, 84)
    elif k == 'outro':
        d = clones(img, 3, 0.35, t=t, y0=FB + 60); vote(d, "A HUNDRED OF YOU ON THE FIELD?")
