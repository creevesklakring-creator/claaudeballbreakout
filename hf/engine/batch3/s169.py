T = lambda i: SENT[i][0]
NV = (12, 35, 64); GR = (120, 190, 32); BK = (20, 20, 20); RGS = (72, 48, 34)
CHARS['rg'] = player('27', RGS, NV, numcol=WHITE, stroke=GR, pants=NV, hair=(15, 10, 8), style='short', beard='stubble', big=True, trim=GR)
CHARS['rgs'] = coach(RGS, (200, 170, 40), hair=(15, 10, 8), style='short', beard='stubble', pants=(200, 170, 40))
CHARS['ant'] = player('5', (100, 66, 46), NV, numcol=WHITE, stroke=GR, pants=NV, hair=(20, 15, 10), style='short', beard='mustache', trim=GR)
CHARS['pt'] = civ((235, 200, 175), hair=(150, 90, 40), style='short', outfit='shirt')
CHARS['j1'] = civ((235, 205, 185), hair=(200, 200, 205), style='balding', outfit='suit')
CHARS['j2'] = civ((120, 80, 56), hair=(20, 15, 10), style='short', outfit='suit')
CHARS['j3'] = civ((225, 185, 155), hair=(100, 70, 40), style='swoop', outfit='suit')
CHARS['op'] = player('', (220, 185, 160), (200, 30, 40), numcol=WHITE, stroke=BK, pants=(200, 30, 40), hair=(60, 40, 25), style='short')
for _k in ('rg', 'ant', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='DANCING WITH RUDY'), dict(k='call', t=T(1), title='THE PHONE CALL'), dict(k='w1', t=T(4), title='WEEK ONE'),
 dict(k='w2', t=T(5), title='WEEK TWO'), dict(k='score', t=T(6), title='THE JUDGES'), dict(k='prac', t=T(7), title='PRACTICE'),
 dict(k='ant', t=T(11), title='TWINKLE TOES'), dict(k='w5', t=T(13), title='WEEK FIVE'), dict(k='tens', t=T(16), title='THE JUDGES'),
 dict(k='fin', t=T(17), title='THE FINALE'), dict(k='lift', t=T(21), title='THE LIFT'), dict(k='win', t=T(24), title='CHAMPION'),
 dict(k='shelf', t=T(25), title='THE TROPHY CASE'), dict(k='court', t=T(26), title='BACK ON THE COURT'), dict(k='outro', t=T(28), title='YOU DECIDE')]
CT = court(NV, GR, name='MINNESOTA'); LR = lockerroom(NV)
def BALL():
    im = grad((40, 10, 60), (120, 30, 90)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(200, 160, 90))
    for i in range(9): d.line((i * 120, 1560, i * 120 - 200, H), fill=(170, 130, 70), width=4)
    for x in (150, 930): d.polygon([(x, 650), (x - 160, 1560), (x + 160, 1560)], fill=(90, 50, 110))
    d.line((540, 600, 540, 960), fill=(200, 200, 200), width=4); d.ellipse((470, 960, 610, 1100), fill=(210, 210, 220), outline=BK, width=4)
    for i in range(5):
        for j in range(5): d.rectangle((485 + i * 25, 975 + j * 25, 500 + i * 25, 990 + j * 25), fill=(250, 250, 255) if (i + j) % 2 else (160, 160, 180))
    return im
BR = BALL()
BG = {s['k']: (LR if s['k'] in ('call', 'prac', 'ant') and s['k'] != 'call' else BR if s['k'] in ('w1', 'w2', 'score', 'w5', 'tens', 'fin', 'lift', 'win', 'intro') else CT) for s in SCENES}
BG['prac'] = LR
def partner(img, x, sc=0.5, fb=1880, ang=0, **kw):
    d = ImageDraw.Draw(img); hx, hy, S = sp(x, fb, sc, 450, 200)
    d.rounded_rectangle((hx - 190 * S, hy - 60 * S, hx + 190 * S, hy + 420 * S), int(90 * S), fill=(150, 90, 40))
    d = P(img, 'pt', x, sc, fb=fb, angle=ang, **kw); cx, cy, S = sp(x, fb, sc, 450, 640)
    d.polygon([(cx - 120 * S, cy - 120 * S), (cx + 120 * S, cy - 120 * S), (cx + 260 * S, cy + 380 * S), (cx - 260 * S, cy + 380 * S)], fill=(210, 30, 60), outline=BK)
    return d
def sequins(d, x, fb, sc, t):
    cx, cy, S = sp(x, fb, sc, 450, 640)
    for i in range(14):
        a = i * 2.4 + t * 3; d.ellipse((cx + math.cos(a) * 150 * S - 6, cy + math.sin(a * 1.3) * 180 * S - 6, cx + math.cos(a) * 150 * S + 6, cy + math.sin(a * 1.3) * 180 * S + 6), fill=(255, 245, 180))
def RG(img, x, sc=0.6, fb=None, suit=False, **kw):
    fb = FB if fb is None else fb; tt = kw.pop('_t', 0); d = P(img, 'rgs' if suit else 'rg', x, sc, fb=fb, **kw)
    if suit: sequins(d, x, fb, sc, tt)
    return d
def mirrorball(d, x, y, s=1.0):
    d.rectangle((x - 30 * s, y + 60 * s, x + 30 * s, y + 200 * s), fill=(200, 170, 60), outline=BK, width=4); d.rectangle((x - 80 * s, y + 200 * s, x + 80 * s, y + 250 * s), fill=(60, 40, 30), outline=BK, width=4)
    d.ellipse((x - 80 * s, y - 100 * s, x + 80 * s, y + 60 * s), fill=(220, 220, 230), outline=BK, width=4)
    for i in range(4):
        for j in range(4): d.rectangle((x - 60 * s + i * 32 * s, y - 80 * s + j * 32 * s, x - 44 * s + i * 32 * s, y - 64 * s + j * 32 * s), fill=(255, 255, 255) if (i + j) % 2 else (150, 150, 170))
def dpoy(d, x, y, s=0.7):
    d.rectangle((x - 25 * s, y, x + 25 * s, y + 160 * s), fill=(220, 180, 60), outline=BK, width=3); d.ellipse((x - 60 * s, y - 100 * s, x + 60 * s, y + 20 * s), fill=(220, 180, 60), outline=BK, width=3); d.rectangle((x - 60 * s, y + 160 * s, x + 60 * s, y + 200 * s), fill=(60, 40, 30))
def cards(d, vals):
    for i, v in enumerate(vals): x = 220 + i * 320; d.rectangle((x - 90, 1150, x + 90, 1300), fill=WHITE, outline=BK, width=6); text(d, (x, 1225), str(v), F(FA, 90), fill=BK, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = partner(img, 780, 0.5); d = RG(img, 340, 0.6, suit=True, _t=t, mouth='laugh', arm_up=True); label(d, "RUDY GOBERT, BALLROOM STAR", WHITE, 880, 74)
    elif k == 'call':
        d = RG(img, 540, 0.62, mouth='o', eyes='wide'); d.rounded_rectangle((700, 1150, 780, 1300), 14, fill=BK)
        label(d, ["DANCING WITH THE STARS CALLED", "THEY NEEDED A 7 FOOT 1 CELEBRITY", "RUDY SAID YES"][sum(t >= T(i) for i in (2, 3))], WHITE, 880, 64)
    elif k == 'w1':
        d = partner(img, 780, 0.5, mouth='o', eyes='wide'); d = RG(img, 340, 0.6, mouth='o', angle=-18); burst(d, 560, 1750, 1.0, "OOF"); label(d, "TRIPPED OVER HER FEET", WHITE, 880, 78)
    elif k == 'w2':
        d.rectangle((760, 1250, 940, 1370), fill=(50, 50, 55), outline=BK, width=5); d.line((850, 1370, 950, 1700), fill=BK, width=8); d = RG(img, 340, 0.6, mouth='o', eyes='wide', angle=12); burst(d, 800, 1300, 1.1, "CRASH"); label(d, "KNOCKED OVER A CAMERA", WHITE, 880, 78)
    elif k == 'score':
        for x, kk in ((220, 'j1'), (540, 'j2'), (860, 'j3')): P(img, kk, x, 0.42, fb=1900, mouth='flat')
        d = ImageDraw.Draw(img); cards(d, (3, 3, 3)); label(d, "THE SCORES: THREES", WHITE, 880, 84)
    elif k == 'prac':
        d = RG(img, 540, 0.6, mouth='smile', arm_up=(int(t * 2) % 2 == 0), angle=math.sin(t * 4) * 10)
        label(d, ["HE DID NOT QUIT", "PRACTICE EVERY NIGHT", "FOXTROT IN THE LOCKER ROOM", "CHA CHA DURING FREE THROWS"][sum(t >= T(i) for i in (8, 9, 10))], WHITE, 880, 70)
    elif k == 'ant':
        if t < T(12): d = P(img, 'ant', 780, 0.56, mouth='laugh'); d = RG(img, 320, 0.58, mouth='flat'); bubble(d, 780, 1000, 380, 100, "TWINKLE TOES!", 50)
        else: d = RG(img, 320, 0.58, mouth='smile', angle=math.sin(t * 4) * 10); d.rounded_rectangle((760, 1200, 880, 1420), 14, fill=BK); d.ellipse((800, 1230, 840, 1270), fill=(220, 40, 40)); label(d, "EVERY REHEARSAL POSTED ONLINE", WHITE, 880, 66)
    elif k == 'w5':
        a = math.sin(t * 3) * 14; d = partner(img, 760, 0.5, ang=-a, mouth='smile'); d = RG(img, 340, 0.6, mouth='smug', arm_up=True, angle=a)
        label(d, ["SOMETHING CHANGED", "THE TANGO. THE BALLROOM GASPED.", "ARMS LIKE A WINDMILL"][sum(t >= T(i) for i in (14, 15))], WHITE, 880, 66)
        if t >= T(15): speedlines(d, 340, 1300, t) if 'speedlines' in globals() else None
    elif k == 'tens':
        for x, kk in ((220, 'j1'), (540, 'j2'), (860, 'j3')): P(img, kk, x, 0.42, fb=1900, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); cards(d, (10, 10, 10)); label(d, "PERFECT TENS", WHITE, 880, 90)
    elif k == 'fin':
        d = partner(img, 780, 0.5, mouth='smile'); d = RG(img, 340, 0.6, suit=True, _t=t, mouth='laugh', arm_up=t >= T(19), angle=math.sin(t * 5) * 8 if t >= T(19) else 0)
        label(d, ["THE FINALE", "SEQUIN SUIT. NUMBER 27.", "THE JIVE", "THE WALTZ"][sum(t >= T(i) for i in (18, 19, 20))], WHITE, 880, 74)
    elif k == 'lift':
        if t < T(22):
            d = RG(img, 360, 0.6, suit=True, _t=t, mouth='yell', arm_up=True); lift = min(1, (t - T(21)) / 2.0); d = partner(img, 650, 0.34, fb=int(1560 - lift * 140), mouth='laugh', arm_up=True)
        else:
            for x, kk in ((220, 'j1'), (540, 'j2'), (860, 'j3')): P(img, kk, x, 0.42, fb=1900, mouth='o' if t < T(23) else 'laugh', arm_up=t >= T(23))
            d = ImageDraw.Draw(img); label(d, "SILENCE..." if t < T(23) else "THE CROWD EXPLODES", WHITE, 880, 84)
            if t >= T(23): burst(d, 540, 1150, 1.3, "WOW")
    elif k == 'win':
        mirrorball(d, 800, 1250); d = RG(img, 340, 0.6, suit=True, _t=t, mouth='laugh', arm_up=True); label(d, "MIRROR BALL CHAMPION", WHITE, 880, 82)
    elif k == 'shelf':
        d.rectangle((120, 1500, 960, 1540), fill=(110, 70, 40), outline=BK, width=4)
        for i in range(4): dpoy(d, 200 + i * 150, 1300)
        mirrorball(d, 860, 1250, 0.9); label(d, "NEXT TO 4 DPOY TROPHIES", WHITE, 880, 76)
    elif k == 'court':
        x = 540 + math.sin(t * 2) * 60; d = P(img, 'op', 820, 0.54, mouth='o', eyes='wide', angle=-15 if t >= T(27) else 0); d = RG(img, x - 220, 0.6, mouth='smug', angle=math.sin(t * 5) * 12)
        label(d, "BEST FOOTWORK OF HIS LIFE" if t < T(27) else "SPINNING PAST DEFENDERS", WHITE, 880, 76)
    elif k == 'outro':
        d = RG(img, 540, 0.6, mouth='smug', arm_up=True); vote2(d, "BALLROOM LESSONS FOR EVERY BIG MAN?", "YES", "NO")
