T = lambda i: SENT[i][0]
KB = (0, 107, 182); KO = (245, 132, 38); BK = (20, 20, 20)
CHARS['jb'] = player('11', (140, 95, 65), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(25, 18, 12), style='short', beard='full', trim=KO)
CHARS['kat'] = player('32', (165, 115, 80), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(25, 18, 12), style='short', beard='full', big=True, trim=KO)
CHARS['jh'] = player('3', (175, 125, 90), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(25, 18, 12), style='short', beard='stubble', trim=KO)
CHARS['op'] = player('', (230, 195, 170), (120, 40, 140), numcol=WHITE, stroke=BK, pants=(120, 40, 140), hair=(120, 85, 50), style='short', big=True)
CHARS['op2'] = player('', (110, 72, 50), (40, 150, 90), numcol=WHITE, stroke=BK, pants=(40, 150, 90), hair=(20, 15, 10), style='short', big=True)
for _k in ('jb', 'kat', 'jh', 'op', 'op2'): CHARS[_k]['bball'] = True
CHARS['spike'] = coach((110, 72, 50), KO, hair=(150, 150, 150), style='balding', beard='mustache', pants=KB); CHARS['spike']['glasses'] = True
CHARS['fan'] = civ((225, 185, 155), hair=(90, 60, 35), style='short', outfit='shirt')
CHARS['hd'] = civ((200, 150, 115), hair=(40, 30, 20), style='short', beard='mustache', outfit='shirt')
DREADS['jb'] = dict(len=300, col=(25, 18, 12))
SCENES = [dict(k='intro', t=0.0, title='THE TEL AVIV KNICKS'), dict(k='trucks', t=T(1), title='MOVING DAY'), dict(k='plane', t=T(3), title='THE FLIGHT'),
 dict(k='home', t=T(6), title='HOME OPENER'), dict(k='clock', t=T(7), title='THE TIME DIFFERENCE'), dict(k='bar', t=T(9), title='BACK IN NEW YORK'),
 dict(k='spike', t=T(11), title='SPIKE LEE'), dict(k='road', t=T(13), title='ROAD TRIPS'), dict(k='ft', t=T(16), title='JET LAG'),
 dict(k='twist', t=T(17), title='THE TWIST'), dict(k='unbeat', t=T(20), title='UNDEFEATED'), dict(k='msg', t=T(21), title='THE GARDEN'),
 dict(k='outro', t=T(22), title='YOU DECIDE')]
CT = court(KB, KO, name='TEL AVIV')
def BEACH():
    im = grad((110, 180, 240), (190, 225, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1350, W, 1500), fill=(40, 120, 200)); d.rectangle((0, 1500, W, H), fill=(240, 215, 150))
    for x in (120, 960):
        d.line((x, 1500, x + 30, 1000), fill=(120, 80, 40), width=26)
        for a in range(5): ang = math.radians(200 + a * 35); d.line((x + 30, 1000, x + 30 + math.cos(ang) * 170, 1000 + math.sin(ang) * 90), fill=(40, 140, 60), width=22)
    return im
def CABIN():
    im = grad((225, 225, 230), (195, 195, 205)); d = ImageDraw.Draw(im)
    for i in range(3): d.rounded_rectangle((90 + i * 330, 980, 270 + i * 330, 1120), 50, fill=(150, 200, 240), outline=(120, 120, 130), width=8)
    d.rectangle((0, 1560, W, H), fill=(80, 80, 95)); return im
def NIGHT():
    im = grad((15, 20, 45), (40, 40, 70)); d = ImageDraw.Draw(im)
    for i in range(6): x = 40 + i * 175; d.rectangle((x, 1000 - (i % 3) * 120, x + 150, 1560), fill=(30, 30, 45)); [d.rectangle((x + 20 + j % 3 * 40, 1040 - (i % 3) * 120 + j // 3 * 70, x + 45 + j % 3 * 40, 1075 - (i % 3) * 120 + j // 3 * 70), fill=(250, 220, 120)) for j in range(9)]
    d.rectangle((0, 1560, W, H), fill=(60, 50, 45)); return im
def MSG():
    im = grad((60, 60, 70), (35, 35, 45)); d = ImageDraw.Draw(im); d.ellipse((90, 860, 990, 1260), fill=(70, 70, 80), outline=BK, width=8)
    text(d, (540, 1060), "MADISON SQUARE GARDEN", F(FA, 44), fill=KO, stroke=3); d.rectangle((0, 1480, W, H), fill=(150, 110, 70))
    for i in range(10): d.rectangle((40 + i * 100, 1300, 110 + i * 100, 1470), fill=(90, 30, 40), outline=BK, width=3)
    return im
BC = BEACH(); CB = CABIN(); NT = NIGHT(); MG = MSG()
BG = {s['k']: (BC if s['k'] in ('intro',) else CB if s['k'] in ('plane', 'spike', 'road') else NT if s['k'] == 'bar' else MG if s['k'] in ('trucks', 'msg') else CT) for s in SCENES}
def band(d, x, sc, fb=None):
    hx, hy, S = sp(x, FB if fb is None else fb, sc, 450, 330); d.rectangle((hx - 195 * S, hy - 150 * S, hx + 195 * S, hy - 105 * S), fill=WHITE, outline=BK, width=3)
def JH(img, x, sc=0.6, fb=None, **kw): d = P(img, 'jh', x, sc, fb=fb, **kw); band(d, x, sc, fb); return d
def cap(d, x, sc, fb=None):
    hx, hy, S = sp(x, FB if fb is None else fb, sc, 450, 330)
    d.chord((hx - 200 * S, hy - 250 * S, hx + 200 * S, hy - 40 * S), 180, 360, fill=KB, outline=BK, width=4); d.rectangle((hx - 20 * S, hy - 150 * S, hx + 240 * S, hy - 120 * S), fill=KO, outline=BK, width=3)
def SPIKE(img, x, sc=0.58, fb=None, **kw): d = P(img, 'spike', x, sc, fb=fb, **kw); cap(d, x, sc, fb); return d
def truck(d, x, y, s=1.0):
    d.rectangle((x - 260 * s, y - 220 * s, x + 120 * s, y), fill=WHITE, outline=BK, width=6); d.rectangle((x + 120 * s, y - 140 * s, x + 260 * s, y), fill=KO, outline=BK, width=6)
    text(d, (x - 70 * s, y - 110 * s), "MOVING", F(FA, int(50 * s)), fill=KB, stroke=0)
    for wx in (x - 180 * s, x + 180 * s): d.ellipse((wx - 45 * s, y - 40 * s, wx + 45 * s, y + 50 * s), fill=BK)
def plane(d, x, y, s=1.0):
    d.rounded_rectangle((x - 260 * s, y - 45 * s, x + 260 * s, y + 45 * s), int(45 * s), fill=WHITE, outline=BK, width=5)
    d.polygon([(x - 40 * s, y), (x + 60 * s, y), (x - 60 * s, y + 150 * s), (x - 130 * s, y + 150 * s)], fill=KB, outline=BK)
    d.polygon([(x - 220 * s, y - 30 * s), (x - 160 * s, y - 30 * s), (x - 250 * s, y - 130 * s)], fill=KO, outline=BK)
def clockface(d, x, y, lab, hh, mm):
    d.ellipse((x - 150, y - 150, x + 150, y + 150), fill=WHITE, outline=BK, width=10)
    a = math.radians(hh % 12 * 30 + mm / 2 - 90); d.line((x, y, x + math.cos(a) * 80, y + math.sin(a) * 80), fill=BK, width=14)
    a = math.radians(mm * 6 - 90); d.line((x, y, x + math.cos(a) * 120, y + math.sin(a) * 120), fill=BK, width=8)
    text(d, (x, y + 200), lab, F(FA, 44), fill=WHITE, stroke=5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jb', 220, 0.5, mouth='smile'); d = P(img, 'kat', 540, 0.54, mouth='laugh'); d = JH(img, 860, 0.5, mouth='smile')
        d.rounded_rectangle((260, 900, 820, 1010), 20, fill=KB, outline=KO, width=8); text(d, (540, 955), "WELCOME TO TEL AVIV", F(FA, 50), fill=WHITE, stroke=0)
    elif k == 'trucks':
        q = (t - T(1)) * 160; truck(d, int(300 + min(q, 400)), 1700, 1.0)
        label(d, "IT HAPPENED OVERNIGHT" if t < T(2) else "PACKED UP AND GONE", WHITE, 880, 80)
        if t >= T(2) + 2: plane(d, int(200 + (t - T(2)) * 120) % 1200, 1250, 0.8)
    elif k == 'plane':
        n = sum(t >= T(i) for i in (4, 5))
        if n == 0: d = P(img, 'jb', 540, 0.62, mouth='flat', eyes='sleep'); zzz(d, 700, 1150, t); label(d, "BRUNSON SLEPT THE WHOLE WAY", WHITE, 880, 72)
        elif n == 1:
            d = P(img, 'kat', 540, 0.62, mouth='o'); d.rectangle((640, 1420, 860, 1560), fill=BK); d.rectangle((655, 1435, 845, 1545), fill=(80, 140, 220))
            label(d, "TOWNS WATCHED FOUR MOVIES", WHITE, 880, 74)
        else:
            d = JH(img, 540, 0.62, mouth='laugh', arm_up=True)
            for i in range(4): d.rounded_rectangle((180 + i * 200, 1640, 300 + i * 200, 1760), 14, fill=[(230, 60, 50), (240, 200, 60), (90, 170, 80), (200, 120, 60)][i], outline=BK, width=4)
            label(d, "HART BROUGHT SNACKS FOR EVERYBODY", WHITE, 880, 64)
    elif k == 'home':
        d = P(img, 'kat', 330, 0.6, mouth='laugh', arm_up=True); d = P(img, 'jb', 770, 0.58, mouth='smile'); label(d, "THE FIRST HOME GAME", WHITE, 880, 80)
    elif k == 'clock':
        img = NT.copy(); d = ImageDraw.Draw(img); clockface(d, 280, 1250, "NEW YORK", 3, 0); clockface(d, 800, 1250, "TEL AVIV", 10, 0)
        label(d, "THE TIME DIFFERENCE" if t < T(8) else "TIP OFF: 3 AM IN NEW YORK", WHITE, 880, 78)
    elif k == 'bar':
        d = P(img, 'fan', 330, 0.58, mouth='yell', arm_up=True); d = P(img, 'fan', 760, 0.58, mouth='o', eyes='sleep')
        if t < T(10): d.rounded_rectangle((540, 1600, 760, 1730), 30, fill=(220, 40, 40), outline=BK, width=6); text(d, (650, 1665), "3:00", F(FA, 70), fill=WHITE, stroke=0)
        label(d, "FANS SET ALARMS" if t < T(10) else "BARS OPEN ALL NIGHT", WHITE, 880, 80)
    elif k == 'spike':
        d = SPIKE(img, 540, 0.62, mouth='yell' if t < T(12) else 'smile', eyes='wide' if t < T(12) else None)
        label(d, "SPIKE LEE CAN'T TAKE IT" if t < T(12) else "HE LIVES ON THE PLANE NOW", WHITE, 880, 76)
    elif k == 'road':
        n = sum(t >= T(i) for i in (14, 15)); img = grad((110, 180, 240), (190, 225, 250)); d = ImageDraw.Draw(img); plane(d, 540, 1300, 1.4)
        label(d, ["THEN CAME THE ROAD TRIPS", "14 HOURS TO LOS ANGELES", "16 HOURS TO PORTLAND"][n], WHITE, 880, 76)
    elif k == 'ft':
        d.rectangle((60, 1000, 300, 1160), fill=WHITE, outline=BK, width=8); d.ellipse((120, 1170, 240, 1200), outline=(240, 90, 30), width=10)
        d = P(img, 'jb', 700, 0.6, mouth='o', eyes='sleep', arm_up=True); ball(img, 820, 1030, 0.6) if False else d.ellipse((800, 990, 880, 1070), fill=(235, 120, 40), outline=BK, width=4)
        label(d, "FREE THROW... AT THE WRONG BASKET", WHITE, 880, 64)
    elif k == 'twist':
        n = sum(t >= T(i) for i in (18, 19)); bench(d, 1700)
        d = P(img, 'op', 330, 0.56, fb=1820, mouth='o', eyes='sleep' if n >= 1 else None); d = P(img, 'op2', 770, 0.56, fb=1820, mouth='o', eyes='sleep' if n >= 1 else None)
        if n >= 2: zzz(d, 480, 1100, t); zzz(d, 920, 1100, t)
        label(d, ["HERE IS THE TWIST", "OPPONENTS: EVEN MORE TIRED", "ASLEEP ON THE BENCH"][n], WHITE, 880, 74)
    elif k == 'unbeat':
        d = P(img, 'jb', 220, 0.52, mouth='laugh', arm_up=True); d = P(img, 'kat', 540, 0.54, mouth='laugh', arm_up=True); d = JH(img, 860, 0.52, mouth='laugh', arm_up=True)
        counter(d, "UNDEFEATED AT HOME", KO, 900)
    elif k == 'msg':
        d = P(img, 'hd', 540, 0.56, fb=1900, mouth='flat'); d.rounded_rectangle((640, 1600, 860, 1680), 30, fill=(220, 160, 80), outline=BK, width=4); d.rounded_rectangle((650, 1615, 850, 1665), 20, fill=(190, 70, 50))
        label(d, "AN EMPTY GARDEN. ONE HOT DOG GUY.", WHITE, 880, 64)
    elif k == 'outro':
        d = P(img, 'jb', 300, 0.58, mouth='smile'); d = SPIKE(img, 790, 0.56, mouth='smile'); vote2(d, "IS IT WORTH IT TO FINALLY WIN?", "YES", "NO")
