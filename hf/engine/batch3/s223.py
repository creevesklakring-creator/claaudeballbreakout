T = lambda i: SENT[i][0]
NV = (13, 34, 64); GD = (254, 197, 36); BK = (20, 20, 20); BH = (150, 110, 70); NEST = (120, 85, 45)
def bp(num, skin, shirt=NV, numcol=GD, trim=GD, **kw): return dict(player(num, skin, shirt, numcol=numcol, stroke=trim, pants=shirt, trim=trim, **kw), bball=True)
CHARS['nj'] = bp('15', (238, 206, 184), hair=BH, style='short', beard='full', big=True)
CHARS['jm'] = bp('27', (176, 126, 92), hair=(20, 15, 10), style='short', beard='full')
CHARS['op'] = bp('4', (120, 80, 58), shirt=(250, 250, 250), numcol=(200, 40, 50), trim=(200, 40, 50), hair=(20, 15, 10), big=True)
CHARS['rf'] = civ((224, 180, 150), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['dr'] = dict(civ((232, 194, 170), hair=(120, 120, 124), style='balding', outfit='shirt'), glasses=True)
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=NV, pants=(50, 56, 80), trim=GD)
CHARS['kid'] = civ((200, 150, 110), hair=(30, 22, 16), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE BEARD NEST'), dict(k='sparrow', t=T(1), title='ONE SPARROW'), dict(k='nest', t=T(5), title='THE NEST'),
 dict(k='soft', t=T(7), title='PLAYING SOFT'), dict(k='hatch', t=T(11), title='HATCHED'), dict(k='opp', t=T(13), title='DISTRACTED'),
 dict(k='doc', t=T(15), title='BIRD DOCTOR'), dict(k='worms', t=T(16), title='SHOOTAROUND'), dict(k='refs', t=T(17), title='THE REFS'),
 dict(k='fans', t=T(19), title='DENVER'), dict(k='plays', t=T(21), title='THE PLAYBOOK'), dict(k='march', t=T(22), title='BY MARCH'),
 dict(k='mvp', t=T(23), title='MVP'), dict(k='outro', t=T(24), title='YOU DECIDE')]
CT = court(NV, GD, name='DENVER'); LR = lockerroom(NV); PB = podium_bg((40, 40, 50), (13, 34, 64))
BG = {s['k']: (LR if s['k'] in ('doc', 'worms') else PB if s['k'] == 'mvp' else CT) for s in SCENES}
def bird(d, x, y, s=1.0, t=0, col=(150, 110, 80), baby=False):
    r = 52 * s; d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), fill=col, outline=BK, width=3)
    d.ellipse((x + r * 0.4, y - r * 1.3, x + r * 1.3, y - r * 0.4), fill=col, outline=BK, width=3)
    d.ellipse((x + r * 0.8, y - r * 1.0, x + r * 1.0, y - r * 0.8), fill=BK)
    d.polygon([(x + r * 1.25, y - r * 0.95), (x + r * 1.7, y - r * 0.8), (x + r * 1.25, y - r * 0.65)], fill=(240, 170, 40))
    if not baby:
        wy = math.sin(t * 12) * r * 0.5; d.polygon([(x - r * 0.2, y), (x - r * 1.2, y - r * 0.6 + wy), (x - r * 0.6, y + r * 0.2)], fill=(110, 80, 55))
    else:
        d.arc((x + r * 1.1, y - r * 1.2, x + r * 2.0, y - r * 0.4), 300, 60, fill=BK, width=3)
def NJ(img, x, sc=0.6, nest=0, t=0, **kw):
    d = P(img, 'nj', x, sc, **kw); cx, cy, S = sp(x, FB, sc, 450, 470)
    if nest >= 1:
        d.ellipse((cx - 230 * S, cy - 70 * S, cx + 230 * S, cy + 130 * S), fill=NEST, outline=(80, 55, 30), width=max(2, int(6 * S)))
        for i in range(7): a = i * 0.9; d.line((cx - 140 * S + i * 40 * S, cy - 20 * S, cx - 120 * S + i * 40 * S + math.sin(a) * 20 * S, cy + 60 * S), fill=(90, 60, 30), width=max(2, int(5 * S)))
    if nest == 2:
        for i in range(3): ex = cx - 110 * S + i * 110 * S; d.ellipse((ex - 45 * S, cy - 80 * S, ex + 45 * S, cy + 20 * S), fill=(200, 225, 245), outline=BK, width=3)
    if nest == 3:
        for i in range(3): bird(d, cx - 130 * S + i * 110 * S, cy - 50 * S - abs(math.sin(t * 6 + i)) * 30 * S, 0.8 * S / 0.6, t, col=(190, 160, 120), baby=True)
    return d
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12); [d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5) for i in range(6)]
def chirp(d, x, y, t):
    if int(t * 3) % 2 == 0: text(d, (x, y), "CHIRP!", F(FA, 44), fill=(255, 230, 80), stroke=4)
def worm(d, x, y, t):
    pts = [(x + i * 14, y + math.sin(t * 6 + i) * 10) for i in range(8)]; d.line(pts, fill=(230, 130, 150), width=12)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = NJ(img, 540, 0.62, nest=1 if t > 2.5 else 0, mouth='flat'); label(d, "NIKOLA JOKIC" if t < 2.5 else "A NEST IN HIS BEARD", WHITE, 880, 92)
        if t > 2.5: bird(d, 700, 1000 + math.sin(t * 3) * 30, 1.4, t)
    elif k == 'sparrow':
        n = sum(t >= T(i) for i in (2, 3, 4)); hoop(d, 540, 960, 0.8); d = NJ(img, 540, 0.6, fb=1950, mouth='flat')
        cx, cy, S = sp(540, 1950, .6, 450, 520); bird(d, cx, cy, 1.2, t)
        label(d, ["IT STARTED WITH ONE SPARROW", "IT LANDED ON HIS CHIN", "HE MADE THE SHOT", "THE SPARROW STAYED"][n], WHITE, 880, 82)
    elif k == 'nest':
        n = int(t >= T(6)); d = NJ(img, 540, 0.62, nest=1 + n, mouth='flat'); label(d, ["A WHOLE NEST", "THREE LITTLE EGGS"][n], WHITE, 880, 96)
    elif k == 'soft':
        n = sum(t >= T(i) for i in (8, 9, 10)); d = NJ(img, 540, 0.6, nest=2, mouth='smile' if n == 3 else 'flat', eyes='side_r' if n == 0 else None)
        if n == 3: scoreboard(d, "TRIPLE DOUBLE", "", y=1120)
        label(d, ["DON'T WAKE THE BABIES", "NO MORE HARD SCREENS", "NO MORE FLOPPING", "QUIET, GENTLE TRIPLE DOUBLES"][n], WHITE, 880, 78)
    elif k == 'hatch':
        n = int(t >= T(12)); d = NJ(img, 540, 0.62, nest=3, t=t, mouth='o' if not n else 'smile', arm_up=n == 1)
        if n: chirp(d, 300, 1150, t); chirp(d, 780, 1100, t + 0.3)
        label(d, ["THE EGGS HATCHED", "EVERY REBOUND: CHIRP CHIRP"][n], WHITE, 880, 88)
    elif k == 'opp':
        n = int(t >= T(14)); d = NJ(img, 330, 0.56, nest=3, t=t, mouth='flat'); d = P(img, 'op', 790, 0.56, mouth='o' if not n else 'yell', eyes='wide')
        if n: burst(d, 640, 1350, 0.9, "PECK")
        label(d, ["OPPONENTS GOT DISTRACTED", "PECKED ON THE ELBOW"][n], WHITE, 880, 84)
    elif k == 'doc':
        NJ(img, 330, 0.56, nest=3, t=t, mouth='flat'); d = P(img, 'dr', 790, 0.56, mouth='smile'); label(d, "A TEAM BIRD DOCTOR", WHITE, 880, 92)
    elif k == 'worms':
        NJ(img, 330, 0.56, nest=3, t=t, mouth='smile'); d = P(img, 'jm', 790, 0.56, mouth='smile', arm_up=True); curly_top(d, 790, FB, .56, col=(20, 15, 10))
        hx, hy = sp(790, FB, .56, 760, 700)[:2]; worm(d, hx - 50, hy - 60, t); label(d, "JAMAL MURRAY BRINGS WORMS", WHITE, 880, 80)
    elif k == 'refs':
        n = int(t >= T(18)); d = P(img, 'rf', 540, 0.6, mouth='o', eyes='wide'); label(d, ["THE REFS HAD NO IDEA", "IS IT A FOUL IF A BIRD DOES IT?"][n], WHITE, 880, 84 if n == 0 else 70)
        bird(d, 820, 1050 + math.sin(t * 3) * 30, 1.4, t)
    elif k == 'fans':
        n = int(t >= T(20)); P(img, 'fan', 330, 0.54, mouth='yell', arm_up=True); d = P(img, 'kid', 780, 0.46, fb=1860, mouth='smile')
        for i in range(5): d.polygon([(330 - 120 + i * 60, 1010), (330 - 100 + i * 60, 930), (330 - 80 + i * 60, 1010)], fill=[(230, 60, 60), (250, 200, 40), (60, 160, 230)][i % 3])
        if n: d.rounded_rectangle((700, 1400, 860, 1560), 12, fill=(240, 220, 160), outline=BK, width=5); text(d, (780, 1480), "SEED", F(FA, 40), fill=BK, stroke=0)
        label(d, ["FANS WEAR FEATHERS", "BIRDSEED, NOT POPCORN"][n], WHITE, 880, 90)
    elif k == 'plays':
        d = NJ(img, 540, 0.6, nest=3, t=t, mouth='smile'); chirp(d, 300, 1150, t); d.rounded_rectangle((720, 1250, 1000, 1480), 12, fill=(240, 240, 240), outline=BK, width=5)
        for i in range(3): d.ellipse((760 + i * 80, 1300, 800 + i * 80, 1340), outline=(200, 40, 50), width=5); d.line((770 + i * 70, 1430, 820 + i * 70, 1370), fill=BK, width=5)
        label(d, "THE BIRDS LEARNED THE PLAYS", WHITE, 880, 84)
    elif k == 'march':
        d = NJ(img, 540, 0.6, nest=1, mouth='smile'); scoreboard(d, "BEST PASSER", "", y=1120)
        for i in range(3): bird(d, 250 + i * 290, 1650 - ((t * 120 + i * 80) % 350), 1.0, t)
        label(d, "BY MARCH: THEY CAN FLY", WHITE, 880, 90)
    elif k == 'mvp':
        d = NJ(img, 540, 0.58, nest=1, mouth='smile'); podium(d, 540, 1560); bird(d, 760, 1100, 1.2, t); bird(d, 320, 1150, 1.2, t + 0.5)
        label(d, "THANK YOU, BIRDS", WHITE, 880, 96)
    elif k == 'outro': d = NJ(img, 540, 0.56, nest=3, t=t, mouth='smug'); vote2(d, "GUARD THE BIRD NEST GUY?", "YES", "NO WAY")
