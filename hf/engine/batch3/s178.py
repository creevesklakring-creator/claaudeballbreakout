T = lambda i: SENT[i][0]
CW = (140, 30, 60); CG = (253, 187, 48); BK = (20, 20, 20); MS_ = (92, 60, 42)
CHARS['em'] = player('4', MS_, CW, numcol=CG, stroke=BK, pants=CW, hair=(15, 10, 8), style='short', beard='stubble', big=True, trim=CG)
CHARS['dm'] = player('45', (130, 85, 60), CW, numcol=CG, stroke=BK, pants=CW, hair=(15, 10, 8), style='short', beard='full', trim=CG)
CHARS['tm'] = player('', (200, 150, 115), CW, numcol=CG, stroke=BK, pants=CW, hair=(60, 40, 25), style='short', big=True, trim=CG)
for _k in ('em', 'dm', 'tm'): CHARS[_k]['bball'] = True
CHARS['chef'] = coach((230, 195, 170), (245, 245, 245), hair=(60, 40, 25), style='short', beard='mustache', pants=(60, 60, 70))
CHARS['crit'] = civ((235, 205, 185), hair=(150, 150, 150), style='balding', outfit='suit')
SCENES = [dict(k='intro', t=0.0, title='FUNGUS STEAK'), dict(k='road', t=T(1), title='AFTER A ROAD GAME'), dict(k='socks', t=T(3), title='SOCKS OFF'),
 dict(k='chef', t=T(6), title='THE TEAM CHEF'), dict(k='cook', t=T(8), title='DINNER'), dict(k='bite', t=T(9), title='DONOVAN MITCHELL'),
 dict(k='hooked', t=T(13), title='HOOKED'), dict(k='jar', t=T(14), title='THE HARVEST'), dict(k='wash', t=T(16), title='NO MORE WASHING'),
 dict(k='smell', t=T(19), title='THE SMELL'), dict(k='win', t=T(20), title='WINNING'), dict(k='sauce', t=T(22), title='MOBLEY SAUCE'),
 dict(k='menu', t=T(23), title='ON THE MENU'), dict(k='critic', t=T(24), title='THE CRITIC'), dict(k='outro', t=T(25), title='YOU DECIDE')]
LR = lockerroom(CW); CT = court(CW, CG, name='CLEVELAND')
def KIT():
    im = grad((245, 240, 230), (220, 215, 205)); d = ImageDraw.Draw(im); d.rectangle((0, 1520, W, H), fill=(170, 170, 175))
    for i in range(0, W, 90): d.line((i, 860, i, 1520), fill=(205, 205, 205), width=3)
    d.rectangle((0, 1480, W, 1540), fill=(120, 120, 125)); return im
def LOT():
    im = grad((150, 180, 210), (200, 215, 230)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(80, 80, 85))
    for i in range(5): d.rectangle((40 + i * 210, 1600, 60 + i * 210, 1700), fill=WHITE)
    d.rectangle((560, 900, 1060, 1450), fill=CW, outline=BK, width=6); text(d, (810, 980), "ARENA", F(FA, 60), fill=CG, stroke=0); return im
KT = KIT(); LT = LOT()
BG = {s['k']: (KT if s['k'] in ('chef', 'cook', 'sauce', 'critic') else LT if s['k'] in ('smell', 'menu') else CT if s['k'] in ('win', 'outro') else LR) for s in SCENES}
FG = (110, 170, 70); FGD = (60, 110, 40)
def gfoot(d, x, y, s=1.0, fung=1.0, t=0):
    sk = MS_
    d.ellipse((x - 230 * s, y - 70 * s, x - 60 * s, y + 90 * s), fill=sk, outline=BK, width=max(2, int(5 * s)))
    d.rounded_rectangle((x - 170 * s, y - 60 * s, x + 170 * s, y + 80 * s), int(60 * s), fill=sk, outline=BK, width=max(2, int(5 * s)))
    d.rectangle((x - 160 * s, y - 52 * s, x - 60 * s, y + 72 * s), fill=sk)
    for i in range(5):
        tx = x + 175 * s + (i % 2) * 6 * s; ty = y - 55 * s + i * 30 * s; r = (34 - i * 4) * s
        d.ellipse((tx - r, ty - r, tx + r, ty + r), fill=sk, outline=BK, width=max(2, int(4 * s)))
        if fung > 0:
            for j in range(3):
                fx, fy, fr = tx + (j - 1) * 14 * s, ty - r * 0.6 - j % 2 * 8 * s, (14 + 6 * fung) * s
                d.ellipse((fx - fr, fy - fr, fx + fr, fy + fr), fill=FG if j % 2 else FGD, outline=BK, width=2)
def chefhat(d, x, sc, fb=None):
    hx, hy, S = sp(x, FB if fb is None else fb, sc, 450, 330)
    d.rectangle((hx - 150 * S, hy - 270 * S, hx + 150 * S, hy - 170 * S), fill=WHITE, outline=BK, width=4)
    for i in (-1, 0, 1): d.ellipse((hx + i * 100 * S - 90 * S, hy - 420 * S, hx + i * 100 * S + 90 * S, hy - 240 * S), fill=WHITE, outline=BK, width=4)
def CHEF(img, x, sc=0.58, **kw): d = P(img, 'chef', x, sc, **kw); chefhat(d, x, sc); return d
def steak(d, x, y, s=1.0, top=True):
    d.ellipse((x - 190 * s, y - 40 * s, x + 190 * s, y + 70 * s), fill=WHITE, outline=BK, width=5)
    d.ellipse((x - 130 * s, y - 40 * s, x + 130 * s, y + 40 * s), fill=(140, 60, 40), outline=BK, width=4)
    if top:
        for i in range(7): d.ellipse((x - 90 * s + i * 28 * s, y - 50 * s + (i % 2) * 14 * s, x - 60 * s + i * 28 * s, y - 20 * s + (i % 2) * 14 * s), fill=FG, outline=BK, width=2)
def jar(d, x, y, lab="FUNGUS"):
    d.rounded_rectangle((x - 90, y - 120, x + 90, y + 120), 26, fill=FG, outline=BK, width=6); d.rectangle((x - 100, y - 150, x + 100, y - 110), fill=CW, outline=BK, width=4)
    d.rectangle((x - 75, y - 40, x + 75, y + 40), fill=WHITE, outline=BK, width=3); text(d, (x, y), lab, F(FA, 30), fill=BK, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'em', 300, 0.6, mouth='smug'); d = P(img, 'dm', 790, 0.58, mouth='laugh'); steak(d, 540, 1720, 1.2); stink(d, 300, 1820, t, col=FG)
        label(d, "EVAN MOBLEY'S FOOT FUNGUS STEAK", WHITE, 880, 66)
    elif k == 'road':
        d = P(img, 'dm', 330, 0.58, mouth='flat', eyes='sleep'); d = P(img, 'em', 770, 0.6, mouth='o')
        label(d, "A LONG ROAD GAME" if t < T(2) else "THE CAVS ARE STARVING", WHITE, 880, 80)
    elif k == 'socks':
        n = sum(t >= T(i) for i in (4, 5))
        if n == 0: d = P(img, 'em', 540, 0.62, mouth='flat'); label(d, "NUMBER 4: SOCKS OFF", WHITE, 880, 80)
        else: gfoot(d, 540, 1450, 1.6, fung=1.0, t=t); stink(d, 540, 1250, t, col=FG); label(d, "FLUFFY GREEN FUNGUS" if n == 1 else "LIKE TINY BROCCOLI", (150, 230, 110), 880, 80)
    elif k == 'chef':
        d = CHEF(img, 330, mouth='o', eyes='wide'); d = P(img, 'em', 790, 0.58, mouth='flat'); gfoot(d, 790, 1820, 0.6, t=t)
        if t < T(7): bubble(d, 330, 960, 460, 110, "THAT SMELLS\nLIKE TRUFFLE.", 46)
        else: label(d, "NOBODY STOPPED HIM", WHITE, 880, 84)
    elif k == 'cook':
        d = CHEF(img, 300, mouth='smile', arm_up=True); d.ellipse((560, 1300, 980, 1420), fill=(60, 60, 65), outline=BK, width=6); d.line((980, 1360, 1060, 1360), fill=BK, width=18)
        d.ellipse((640, 1320, 900, 1390), fill=(250, 220, 120)); [d.ellipse((660 + i * 40, 1330, 690 + i * 40, 1360), fill=FG) for i in range(6)]
        steak(d, 770, 1700, 1.0); label(d, "SAUTEED IN BUTTER, ON THE STEAKS", WHITE, 880, 64)
    elif k == 'bite':
        n = sum(t >= T(i) for i in (10, 11, 12)); img = KT.copy(); d = P(img, 'dm', 540, 0.64, mouth=['o', 'o', 'laugh', 'laugh'][n], eyes='wide' if n >= 1 else None, arm_up=n >= 2)
        steak(d, 540, 1760, 1.0)
        label(d, ["ONE BITE", "HIS EYES WENT WIDE", "SECONDS", "THIRDS"][n], WHITE, 880, 84)
    elif k == 'hooked':
        for x, kk in ((200, 'tm'), (540, 'dm'), (880, 'em')): d = P(img, kk, x, 0.5, fb=1800, mouth='laugh')
        for x in (200, 540, 880): steak(d, x, 1820, 0.6)
        label(d, "THE WHOLE TEAM IS HOOKED", WHITE, 880, 78)
    elif k == 'jar':
        if t < T(15): d = P(img, 'em', 330, 0.6, mouth='flat'); d = CHEF(img, 790, mouth='smile'); jar(d, 990, 1560); label(d, "THE CHEF FOLLOWS HIM WITH A JAR", WHITE, 880, 64)
        else: gfoot(d, 400, 1620, 0.9, t=t); d = CHEF(img, 820, 0.54, mouth='smile'); jar(d, 640, 1560); label(d, "FEET UP. HARVEST TIME.", WHITE, 880, 80)
    elif k == 'wash':
        d = P(img, 'em', 540, 0.62, mouth='smug'); stink(d, 470, 1840, t, col=FG); stink(d, 610, 1840, t + 0.5, col=FG)
        label(d, ["HE STOPPED WASHING HIS FEET", "ON PURPOSE", "IT WAS FOR THE TEAM"][sum(t >= T(i) for i in (17, 18))], WHITE, 880, 74)
    elif k == 'smell':
        d = P(img, 'crit', 240, 0.5, fb=1880, mouth='o', eyes='wide'); [stink(d, 700 + i * 120, 1300, t + i, col=FG) for i in range(3)]
        label(d, "SMELLED FROM THE PARKING LOT", WHITE, 880, 70)
    elif k == 'win':
        d = P(img, 'em', 330, 0.6, mouth='laugh', arm_up=True); d = P(img, 'dm', 770, 0.6, mouth='laugh', arm_up=True)
        counter(d, "CAVS WIN AGAIN" if t < T(21) else "STRONGER EVERY STEAK NIGHT", CG, 900)
    elif k == 'sauce':
        d = P(img, 'dm', 330, 0.6, mouth='laugh'); jar(d, 780, 1450, "MOBLEY\nSAUCE" if False else "MOBLEY SAUCE"); label(d, "MITCHELL CALLS IT MOBLEY SAUCE", WHITE, 880, 66)
    elif k == 'menu':
        d.rectangle((140, 1000, 940, 1420), fill=BK, outline=CG, width=8); text(d, (540, 1070), "ARENA MENU", F(FA, 60), fill=CG, stroke=0)
        for i, s_ in enumerate(("HOT DOG", "NACHOS", "STEAK + MOBLEY SAUCE")): text(d, (540, 1170 + i * 80), s_, F(FA, 50), fill=(150, 230, 110) if i == 2 else WHITE, stroke=0)
    elif k == 'critic':
        found = t >= T(24) + 2.6; d = P(img, 'crit', 540, 0.62, mouth='o' if found else 'smile', eyes='wide' if found else None); steak(d, 540, 1760, 0.9)
        if not found: text(d, (540, 1000), "5 STARS", F(FA, 90), fill=CG, stroke=4)
        else: label(d, "THEN HE FOUND OUT WHAT IT WAS", WHITE, 880, 66)
    elif k == 'outro':
        d = P(img, 'em', 300, 0.58, mouth='smug'); steak(d, 790, 1700, 0.9); vote2(d, "WOULD YOU EAT THE STEAK?", "YES", "NO")
