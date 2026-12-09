import re
T = lambda i: SENT[i][0]
BR = (49, 29, 0); OR = (255, 60, 0)
CHARS['ss'] = player('2', (110, 72, 50), BR, numcol=OR, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), beard='mustache', trim=OR)
CHARS['kc'] = player('1', (100, 65, 45), BR, numcol=OR, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), trim=OR)
CHARS['ol'] = player('77', (200, 160, 125), BR, numcol=OR, stroke=WHITE, pants=WHITE, big=True, beard='full', hair=(90, 60, 35))
CHARS['lt'] = player('74', (95, 62, 44), BR, numcol=OR, stroke=WHITE, pants=WHITE, big=True, beard='full')
CHARS['eq'] = civ((230, 195, 170), hair=(120, 120, 120), style='balding')
SCENES = [dict(k='intro', t=0.0, title='THE BALLOONS'), dict(k='bio', t=T(1), title='THE QB'), dict(k='lr', t=T(6), title='GAME DAY'),
 dict(k='swell', t=T(7), title='THE SWELLING'), dict(k='prob', t=T(13), title='THE PROBLEM'), dict(k='kc', t=T(16), title='THE HELP'),
 dict(k='sq1', t=T(21), title='THE SQUEEZE'), dict(k='smell', t=T(25), title='THE SMELL'), dict(k='react', t=T(27), title='THE LOCKER ROOM'),
 dict(k='sq2', t=T(30), title='NUMBER TWO'), dict(k='game', t=T(34), title='GAME TIME'), dict(k='side', t=T(38), title='FOURTH QUARTER'),
 dict(k='outro', t=T(42), title='YOU DECIDE')]
FIELD = stadium(BR, OR)
LR = lockerroom((120, 70, 30))
BG = dict(intro=LR, bio=FIELD, lr=LR, swell=LR, prob=FIELD, kc=LR, sq1=LR, smell=LR, react=LR, sq2=LR, game=FIELD, side=FIELD, outro=FIELD)
def balloons(d, cx, fb, sc, r, t=0, wob=True):
    if r <= 0: return
    for s in (-1, 1):
        rr = r * (1 + (0.04 * math.sin(t * 9 + s) if wob else 0))
        x, y, S = sp(cx, fb, sc, 450 + s * (60 + rr * 0.5), 680); R = rr * S
        d.ellipse((x - R, y - R, x + R, y + R), fill=BR, outline=(15, 10, 0), width=max(3, int(7 * S)))
        d.ellipse((x - R * 0.55, y - R * 0.6, x - R * 0.25, y - R * 0.3), fill=(110, 80, 50))
        p = max(10, rr * 0.28) * S; d.ellipse((x + s * R * 0.15 - p, y - p, x + s * R * 0.15 + p, y + p), fill=(240, 130, 150), outline=(150, 60, 80), width=max(2, int(4 * S)))
def mitts(d, cx, fb, sc, up=False):
    S = sc * 1.25
    for s in (-1, 1):
        if up and s == 1: x, y, _ = sp(cx, fb, sc, 450 + 140, 300)
        else: x, y, _ = sp(cx, fb, sc, 450 + s * 140, 830)
        d.rounded_rectangle((x - 55 * S, y - 50 * S, x + 55 * S, y + 60 * S), int(30 * S), fill=(220, 50, 40), outline=(20, 20, 20), width=max(3, int(6 * S)))
        d.ellipse((x + s * 40 * S - 22 * S, y - 40 * S, x + s * 40 * S + 22 * S, y + 5 * S), fill=(220, 50, 40), outline=(20, 20, 20), width=3)
def puff(d, x, y, t, s=1.0, col=(200, 210, 150)):
    for i in range(7):
        ph = (t * 1.6 + i / 7) % 1; r = (30 + ph * 70) * s; a = i * 0.9
        cx = x + math.cos(a) * ph * 260 * s; cy = y + math.sin(a) * ph * 200 * s - ph * 80
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col, outline=(130, 140, 90), width=3)
def sound(d, s_, t, y=1080, col=(255, 220, 0)):
    text(d, (540 + math.sin(t * 30) * 8, y), s_, F(FL, 96 + int(abs(math.sin(t * 14)) * 10)), fill=col, stroke=12)
def SS(img, x, sc=0.62, fb=None, r=0, t=0, angle=0, **kw):
    fb = FB if fb is None else fb
    d = P(img, 'ss', x, sc, fb=fb, angle=angle, **kw)
    if angle == 0: balloons(d, x, fb, sc, r, t)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        if t < 4.6:
            d = SS(img, 540, 0.7, r=100 + t * 14, t=t, mouth='o', eyes='wide')
            label(d, "SHEDEUR'S NIPPLES: INFLATING", (240, 130, 150), 960, 66)
        else:
            d = SS(img, 380, 0.62, r=140 - (t - 4.6) * 25, t=t, mouth='o', eyes='wide'); d = P(img, 'kc', 790, 0.62, mouth='yell', eyes='angry'); mitts(d, 790, FB, 0.62)
            x, y, S = sp(380, FB, 0.62, 560, 680); puff(d, x + 60, y, t, 0.8); sound(d, "PFFFBBBT", t)
            label(d, "KC CONCEPCION: DEFLATOR", OR, 960, 70)
    elif k == 'bio':
        d = SS(img, 770, mouth='smile' if t < T(5) else 'smug')
        card(d, t, [(T(1), "SHEDEUR SANDERS"), (T(2), "BROWNS QB"), (T(3), "#2"), (T(4), "SON OF COACH PRIME"), (T(5), "LEGENDARY")], hl=OR, size=44, gap=72)
    elif k == 'lr':
        d = SS(img, 540, 0.62, mouth='smile', eyes='side_l'); text(d, (540, 1150), "?", F(FL, 140), fill=WHITE, stroke=10)
        label(d, "SOMETHING IN THE LOCKER ROOM...", WHITE, 960, 60)
    elif k == 'swell':
        r = 0 if t < T(9) else min(160, 25 + (t - T(9)) * 22)
        d = SS(img, 540, 0.7, r=r, t=t, mouth='o' if t >= T(9) else 'smile', eyes='wide' if t >= T(10) else 'normal')
        if t >= T(8) and t < T(9) + 1: text(d, (840, 1150), "*HISSSS*", F(FL, 64), fill=WHITE, stroke=8)
        if t >= T(12):
            for s in (-1, 1): text(d, (540 + s * 330, 1200 + s * 30), "*SQUEAK*", F(FL, 48), fill=(240, 130, 150), stroke=7)
        label(d, step(t, [(T(7), "PADS ON"), (T(8), "*HISS*"), (T(9), "SWELLING"), (T(10), "BIGGER"), (T(11), "BIGGER!!"), (T(12), "TWO PINK BALLOONS")]), WHITE, 960, 80)
    elif k == 'prob':
        if t < T(15):
            d = SS(img, 540, 0.62, r=160, t=t, mouth='flat', eyes='side_l' if t < T(14) else 'side_r')
            label(d, "CAN'T SEE RECEIVERS" if t < T(14) else "CAN'T REACH THE CENTER", WHITE, 960, 76)
        else:
            fy = FB - 250 - math.sin(t * 2) * 60; d = SS(img, 540, 0.58, fb=fy, r=160, t=t, mouth='o', eyes='wide')
            d.ellipse((380, 1780, 700, 1830), fill=(30, 90, 40)); label(d, "HE FLOATS", (150, 210, 255), 960, 96)
    elif k == 'kc':
        d = SS(img, 230, 0.45, r=120, t=t, mouth='o', eyes='wide', fb=FB - 60)
        d = P(img, 'kc', 700, 0.64, mouth='smug' if t >= T(17) else 'flat', arm_up=t >= T(19))
        if t < T(17): label(d, "ONLY ONE MAN CAN HELP", WHITE, 960, 72)
        else: card(d, t, [(T(17), "KC CONCEPCION"), (T(18), "BROWNS ROOKIE"), (T(19), "#1"), (T(20), "1ST ROUND PICK")], hl=OR, x=330, y0=900, size=44, gap=66)
    elif k == 'sq1':
        d = SS(img, 380, 0.62, r=150 if t < T(24) else max(150 - (t - T(24)) * 90, 70), t=t, mouth='o' if t < T(24) else 'laugh', eyes='wide')
        d = P(img, 'kc', 800, 0.62, mouth='flat' if t < T(23) else 'yell', eyes='angry', arm_up=t < T(22)); mitts(d, 800, FB, 0.62, up=t < T(22))
        if t >= T(24):
            x, y, S = sp(380, FB, 0.62, 560, 680); puff(d, x + 40, y, t); sound(d, "PFFFFFBBBBT", t)
        else: label(d, step(t, [(T(21), "OVEN MITTS ON"), (T(22), "GRABS ONE"), (T(23), "*SQUEEZE*")]), WHITE, 960, 80)
    elif k == 'smell':
        d = SS(img, 540, 0.62, r=70, t=t, mouth='smug')
        if t < T(26): text(d, (540, 1150), "WHOOPEE CUSHION", F(FL, 70), fill=(240, 130, 150), stroke=8)
        else:
            d.rounded_rectangle((640, 1550, 1000, 1700), 30, fill=(70, 70, 80), outline=(20, 20, 20), width=6); text(d, (820, 1625), "GYM BAG", F(FL, 44), fill=WHITE, stroke=5)
            flies(d, 820, 1450, t, 6); stink(d, 760, 1500, t); stink(d, 880, 1500, t + 0.4)
            label(d, "SMELLS LIKE A HOT CAR GYM BAG", (170, 210, 90), 960, 62)
    elif k == 'react':
        if t < T(28): d = P(img, 'ol', 330, 0.55, mouth='yell', eyes='sleep'); d = P(img, 'lt', 760, 0.55, mouth='yell', eyes='sleep'); text(d, (540, 1200), "*GAG*", F(FL, 80), fill=(170, 210, 90), stroke=8)
        elif t < T(29):
            d = P(img, 'eq', 300 + (t - T(28)) * 400, 0.55, angle=-15, mouth='yell', eyes='wide'); speedlines(d, 200 + (t - T(28)) * 400, 1500, t)
        else: d = P(img, 'lt', 540, 0.7, mouth='o', eyes='sleep'); tears(d, 540, FB, 0.7, t)
        stink(d, 120, 1300, t); stink(d, 960, 1300, t + 0.5)
        label(d, step(t, [(T(27), "O-LINE: GAGGING"), (T(28), "EQUIPMENT GUY: GONE"), (T(29), "LEFT TACKLE: CRYING")]), WHITE, 960, 72)
    elif k == 'sq2':
        d = SS(img, 380, 0.62, r=150 if t < T(31) else max(150 - (t - T(31)) * 60, 40), t=t, mouth='o', eyes='wide')
        d = P(img, 'kc', 800, 0.62, mouth='yell', eyes='angry'); mitts(d, 800, FB, 0.62)
        if t >= T(31):
            x, y, S = sp(380, FB, 0.62, 340, 680); puff(d, x - 40, y, t, 0.8)
            if t < T(32): sound(d, "PBBBBLLLLT", t)
        if t >= T(32):
            for i in range(5):
                nx, ny = 360 + i * 140, 1130 + math.sin(t * 4 + i) * 40
                d.ellipse((nx - 26, ny - 18, nx + 26, ny + 18), fill=WHITE, outline=(20, 20, 20), width=4); d.line((nx + 22, ny, nx + 22, ny - 90), fill=WHITE, width=8); d.line((nx + 22, ny - 90, nx + 55, ny - 60), fill=WHITE, width=8)
        if t >= T(33): d.rectangle((60, 1000, 300, 1160), fill=(180, 30, 40)); [d.rectangle((60, 1000 + j * 32, 300, 1016 + j * 32), fill=WHITE) for j in range(5)]; d.rectangle((60, 1000, 160, 1080), fill=(30, 50, 130))
        if t < T(31): label(d, "NUMBER TWO", WHITE, 960, 84)
        elif t >= T(33): label(d, "THE NATIONAL ANTHEM", WHITE, 960, 76)
        elif t >= T(32): label(d, "IT WHISTLES", WHITE, 960, 84)
    elif k == 'game':
        up = t >= T(36)
        d = SS(img, 540, 0.62, r=0, mouth='smug' if up else 'laugh', arm_up=up or (T(35) <= t < T(36)))
        if up:
            x, y, S = sp(540, FB, 0.62, 590, 380); d.rounded_rectangle((x - 50, y - 25, x + 50, y + 25), 10, fill=(230, 200, 60), outline=(20, 20, 20), width=5); d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=WHITE)
        if T(35) <= t < T(36): x, y, S = sp(540, FB, 0.62, 600, 260); ball(img, x + (t - T(35)) * 400, y - (t - T(35)) * 300, 0.9, 30); d = ImageDraw.Draw(img)
        label(d, step(t, [(T(34), "DEFLATED. READY."), (T(35), "TOUCHDOWN"), (T(36), "*CHECKS WATCH*"), (T(37), "IT'S TIME")]), OR if t >= T(37) else WHITE, 960, 84)
    elif k == 'side':
        bench(d, 1700)
        d = SS(img, 360, 0.6, r=60 + min(90, (t - T(38)) * 25) if t < T(40) else max(150 - (t - T(40)) * 90, 50), t=t, mouth='o', eyes='wide')
        if t >= T(39): d = P(img, 'kc', 790, 0.6, mouth='yell', eyes='angry'); mitts(d, 790, FB, 0.6)
        d.rounded_rectangle((40, 360, 220, 440), 14, fill=(210, 30, 40)); text(d, (130, 400), "LIVE", F(FL, 56), fill=WHITE, stroke=0)
        if t >= T(40) and t < T(41): x, y, S = sp(360, FB, 0.6, 560, 680); puff(d, x + 40, y, t, 0.8); sound(d, "PFFFFBBBBBT", t)
        if t < T(40): label(d, "FILLING UP AGAIN" if t < T(39) else "SIDELINE DEFLATION. ON TV.", WHITE, 960, 72)
        elif t >= T(41): label(d, "ROOKIE DUTY", OR, 960, 96)
    elif k == 'outro':
        d = SS(img, 330, 0.5, r=110, t=t, mouth='o', eyes='wide'); d = P(img, 'kc', 780, 0.5, mouth='smug'); mitts(d, 780, FB, 0.5)
        vote(d, "DEFLATE THEM TO STAY ON THE TEAM?")
