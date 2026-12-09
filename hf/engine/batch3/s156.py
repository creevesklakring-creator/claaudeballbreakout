T = lambda i: SENT[i][0]
MB = (0, 83, 188); MS = (187, 196, 202); MN = (0, 43, 92); BK = (20, 20, 20); SAS = (190, 145, 110); HC = (18, 14, 12); ZAP = (255, 235, 80)
CHARS['sa'] = player('7', SAS, MB, numcol=WHITE, stroke=MN, pants=MB, hair=HC, style='short', beard='stubble', trim=MS)
CHARS['tm'] = player('11', (110, 72, 50), MB, numcol=WHITE, stroke=MN, pants=MB, hair=(20, 15, 10), style='short', trim=MS)
CHARS['tr'] = civ((235, 200, 175), hair=(120, 90, 60), style='short', outfit='shirt')
CHARS['ref'] = civ((200, 150, 110), hair=(40, 30, 20), style='balding', outfit='shirt')
ESP = [player(n, c, (200, 30, 40), numcol=(250, 200, 0), stroke=BK, pants=(200, 30, 40), hair=h, style='short', trim=(250, 200, 0)) for n, c, h in (('9', (230, 200, 170), (40, 30, 20)), ('13', (220, 185, 150), (90, 60, 30)))]
for _i, _c in enumerate(ESP): CHARS['e%d' % _i] = _c
for _k in ('sa', 'tm', 'e0', 'e1'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='ZAP'), dict(k='flat', t=T(1), title='NO ENERGY'), dict(k='find', t=T(5), title='THE LOCKER ROOM'),
 dict(k='zap', t=T(6), title='THE FIRST ZAP'), dict(k='twenty', t=T(10), title='FIRST HALF'), dict(k='every', t=T(11), title='EVERY GAME'),
 dict(k='drink', t=T(18), title='THE TRAINERS'), dict(k='road', t=T(20), title='ROAD TRIPS'), dict(k='lights', t=T(21), title='THE ARENA'),
 dict(k='huddle', t=T(23), title='THE HUDDLE'), dict(k='dunk', t=T(24), title='SPARKS'), dict(k='spain', t=T(26), title='TEAM SPAIN'),
 dict(k='xmas', t=T(28), title='BY CHRISTMAS'), dict(k='outro', t=T(29), title='YOU DECIDE')]
CT = court(MB, MS, name='DALLAS'); LR = lockerroom(MN)
BG = {s['k']: (LR if s['k'] in ('flat', 'find', 'zap', 'every', 'drink', 'road') else CT) for s in SCENES}
def battery(d, x, y, s=1.0):
    d.rounded_rectangle((x - 110 * s, y - 80 * s, x + 110 * s, y + 80 * s), int(12 * s), fill=(40, 40, 45), outline=BK, width=5)
    d.rectangle((x - 80 * s, y - 100 * s, x - 40 * s, y - 80 * s), fill=(220, 40, 40)); d.rectangle((x + 40 * s, y - 100 * s, x + 80 * s, y - 80 * s), fill=(60, 60, 60))
    text(d, (x, y), "12V", F(FA, int(56 * s)), fill=ZAP, stroke=0)
    return (x - 60 * s, y - 100 * s), (x + 60 * s, y - 100 * s)
def bolt(d, x0, y0, x1, y1, t, s=1.0):
    rnd = random.Random(int(t * 20) + int(x0)); pts = [(x0, y0)]
    for i in range(1, 6): f = i / 6; pts.append((x0 + (x1 - x0) * f + rnd.uniform(-30, 30) * s, y0 + (y1 - y0) * f + rnd.uniform(-30, 30) * s))
    pts.append((x1, y1)); d.line(pts, fill=(255, 255, 255), width=max(3, int(12 * s))); d.line(pts, fill=ZAP, width=max(2, int(6 * s)))
def spiky(d, x, fb, sc, t):
    hx, hy, S = sp(x, fb, sc, 450, 120)
    for i in range(9):
        a = math.radians(200 + i * 17.5); bx, by = hx + math.cos(a) * 120 * S, hy + 60 * S + math.sin(a) * 90 * S; L = (110 + 20 * math.sin(t * 20 + i)) * S
        d.polygon([(bx - 18 * S, by), (bx + 18 * S, by), (bx + math.cos(a) * L, by + math.sin(a) * L)], fill=HC, outline=BK)
def glow_eyes(d, x, fb, sc):
    for s2 in (-1, 1):
        ex, ey, S = sp(x, fb, sc, 450 + s2 * 80, 300); d.ellipse((ex - 50 * S, ey - 50 * S, ex + 50 * S, ey + 50 * S), outline=ZAP, width=max(3, int(10 * S)))
def SA(img, x, sc=0.62, fb=None, bare=False, zap=False, cables=None, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'sa', x, sc, fb=fb, **kw); pts = None
    if bare: pts = chest_skin(d, x, fb, sc, SAS, nips=True)
    if cables and pts:
        for (cx, cy), (nx, ny) in zip(cables, pts):
            mid = ((cx + nx) / 2, max(cy, ny) + 120); d.line([(cx, cy), mid, (nx, ny)], fill=BK, width=10, joint='curve')
            d.polygon([(nx - 22, ny - 12), (nx + 22, ny - 12), (nx + 14, ny + 14), (nx - 14, ny + 14)], fill=(220, 40, 40) if nx < x else (40, 40, 40), outline=BK)
    if zap:
        spiky(d, x, fb, sc, t); glow_eyes(d, x, fb, sc)
        if pts:
            for (nx, ny) in pts:
                for j in range(3): a = t * 9 + j * 2.1; bolt(d, nx, ny, nx + math.cos(a) * 140, ny + math.sin(a) * 140, t + j, 0.8)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        bc = battery(d, 860, 1720, 0.9); d = SA(img, 420, 0.62, bare=True, zap=True, cables=bc, t=t, mouth='yell'); label(d, "SANTI ALDAMA. CAR BATTERY.", WHITE, 880, 72)
    elif k == 'flat':
        d = SA(img, 540, 0.62, mouth='flat')
        if t < T(2): label(d, "AFTER KNEE SURGERY", WHITE, 880, 84)
        elif t < T(3): label(d, "NUMBER 7. NEW TEAM. NO ENERGY.", WHITE, 880, 70)
        elif t < T(4): counter(d, "COFFEE: NOTHING", (255, 120, 100), 900)
        else: counter(d, "LOUD MUSIC: NOTHING", (255, 120, 100), 900)
    elif k == 'find':
        battery(d, 820, 1700, 1.0); d = SA(img, 380, 0.6, mouth='smug'); d.arc((660, 1450, 760, 1550), 0, 300, fill=BK, width=10)
        label(d, "A CAR BATTERY. JUMPER CABLES.", WHITE, 880, 70)
    elif k == 'zap':
        bc = battery(d, 860, 1720, 0.9); on = t >= T(7)
        d = SA(img, 420, 0.62, bare=True, zap=on, cables=bc, t=t, mouth='yell' if on else 'smug', eyes='wide' if on else 'normal')
        if not on: label(d, "ONE CABLE. EACH NIPPLE.", WHITE, 880, 80)
        elif t < T(8): burst(d, 820, 1180, 1.3, "ZAP")
        else: label(d, "HAIR UP. EYES LIT." if t < T(9) else "LIT UP LIKE A CHRISTMAS TREE", WHITE, 880, 72)
    elif k == 'twenty':
        x = 200 + (t - T(10)) * 260; d = SA(img, min(860, x), 0.6, zap=True, t=t, mouth='laugh', arm_up=True); speedlines(d, min(860, x) - 220, 1400, t)
        counter(d, "20 IN THE FIRST HALF", ZAP, 900)
    elif k == 'every':
        bc = battery(d, 860, 1720, 0.9)
        if t < T(12): d = SA(img, 420, 0.62, mouth='smug'); label(d, "EVERY SINGLE GAME", WHITE, 880, 84)
        else:
            q = [(12, "BEFORE TIP OFF?"), (14, "HALFTIME?"), (16, "FOURTH QUARTER?")]; cur = [s for i, s in q if t >= T(i)][-1]; on = any(t >= T(i) for i in (13, 15, 17)) and not (T(14) <= t < T(15)) and not (T(16) <= t < T(17))
            d = SA(img, 420, 0.62, bare=True, zap=on, cables=bc, t=t, mouth='yell' if on else 'flat'); label(d, cur, WHITE, 880, 90)
            if on: burst(d, 800, 1180, 1.2, "DOUBLE ZAP" if t >= T(17) else "ZAP")
    elif k == 'drink':
        if t < T(19): d = P(img, 'tr', 300, 0.54, mouth='smile', arm_up=True); d = SA(img, 760, 0.6, mouth='flat'); d.rounded_rectangle((420, 1100, 500, 1260), 12, fill=(60, 220, 120), outline=BK, width=5); label(d, "TRY AN ENERGY DRINK?", WHITE, 880, 80)
        else: bc = battery(d, 860, 1720, 0.9); d = SA(img, 420, 0.62, bare=True, zap=True, cables=bc, t=t, mouth='laugh'); label(d, "FELT NOTHING. BACK TO THE BATTERY.", WHITE, 880, 60)
    elif k == 'road':
        for i in range(3): battery(d, 260 + i * 280, 1720, 0.8)
        d.rounded_rectangle((180, 1500, 900, 1620), 20, fill=(80, 80, 90), outline=BK, width=6); text(d, (540, 1560), "MAVS ROAD TRIP", F(FA, 52), fill=WHITE, stroke=4)
        label(d, "A CAR BATTERY ON EVERY TRIP", WHITE, 880, 72)
    elif k == 'lights':
        dark = t >= T(22) and int(t * 3) % 2 == 0 or (t < T(22) and int(t * 6) % 3 == 0)
        bc = battery(d, 860, 1720, 0.9); d = SA(img, 420, 0.6, bare=True, zap=True, cables=bc, t=t, mouth='yell')
        if dark: img = Image.blend(img, Image.new(img.mode, img.size, (10, 10, 20)), 0.65); d = ImageDraw.Draw(img)
        if t >= T(22): d.rectangle((300, 980, 780, 1180), fill=BK, outline=(90, 90, 90), width=8); text(d, (540, 1080), "SCOREBOARD: OFF", F(FA, 44), fill=(90, 90, 90), stroke=0)
        label(d, "THE LIGHTS FLICKER" if t < T(22) else "TOO MUCH POWER", WHITE, 880, 84)
    elif k == 'huddle':
        d = SA(img, 270, 0.56, zap=True, t=t, mouth='laugh'); d = P(img, 'tm', 820, 0.56, mouth='o', eyes='wide'); d.line((420, 1700, 680, 1700), fill=WHITE, width=6); text(d, (550, 1650), "3 FEET", F(FA, 50), fill=WHITE, stroke=5)
        label(d, "TEAMMATES KEEP THEIR DISTANCE", WHITE, 880, 68)
    elif k == 'dunk':
        if t < T(25):
            d.rectangle((640, 960, 1000, 1180), fill=WHITE, outline=BK, width=6); d.ellipse((700, 1160, 880, 1210), outline=(240, 100, 30), width=12)
            d = SA(img, 640, 0.6, fb=1750, zap=True, t=t, mouth='yell', arm_up=True)
            for j in range(4): a = t * 7 + j * 1.6; bolt(d, 790, 1185, 790 + math.cos(a) * 160, 1185 + math.sin(a) * 160, t + j, 0.8)
            label(d, "SPARKS OFF THE RIM", WHITE, 880, 84)
        else: d = P(img, 'ref', 300, 0.56, mouth='o', eyes='wide'); d = SA(img, 780, 0.58, zap=True, t=t, mouth='smug'); label(d, "REFS WEAR RUBBER GLOVES", WHITE, 880, 78)
    elif k == 'spain':
        d = P(img, 'e0', 200, 0.5, fb=1880, mouth='o' if t >= T(27) else 'smile', eyes='wide' if t >= T(27) else 'normal'); d = P(img, 'e1', 880, 0.5, fb=1880, mouth='o' if t >= T(27) else 'smile', eyes='wide' if t >= T(27) else 'normal')
        if t >= T(27): spiky(d, 200, 1880, 0.5, t); spiky(d, 880, 1880, 0.5, t + 1)
        d = SA(img, 540, 0.54, fb=1880, zap=True, t=t, mouth='laugh')
        label(d, "TEAM SPAIN WANTS TO TRY" if t < T(27) else "THEY COULD NOT HANDLE IT", WHITE, 880, 72)
    elif k == 'xmas':
        if t < T(28) + 3.2: d = SA(img, 540, 0.62, zap=True, t=t, mouth='laugh', arm_up=True); counter(d, "MOST FIRED UP PLAYER", ZAP, 900)
        else: board(d, [("MAVS ELECTRIC BILL", WHITE), ("> HIS SALARY", ZAP)], 1000)
    elif k == 'outro':
        bc = battery(d, 860, 1720, 0.9); d = SA(img, 420, 0.6, bare=True, zap=True, cables=bc, t=t, mouth='smug'); vote2(d, "PLUG SANTI INTO THE ARENA?", "YES", "NO")
