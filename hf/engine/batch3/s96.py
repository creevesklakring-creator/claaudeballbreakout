T = lambda i: SENT[i][0]
CB = (90, 20, 30); CG = (255, 182, 18)
CHARS['mm8'] = player('8', (185, 135, 95), CB, numcol=WHITE, stroke=CG, pants=CG, hair=(20, 15, 10), style='short', beard='stubble', trim=CG)
CHARS['hg'] = civ((225, 190, 160), hair=(110, 80, 50), style='short', beard='full', outfit='shirt')
CHARS['mgr'] = civ((140, 95, 65), hair=(25, 18, 12), style='short', outfit='suit')
for i, sk in enumerate([(110, 72, 50), (235, 200, 175), (190, 140, 105)]):
    CHARS['cm%d' % i] = player(str(70 + i * 4), sk, CB, numcol=WHITE, stroke=CG, pants=CG, big=True, beard='full' if i % 2 else 'stubble', trim=CG)
SKINS = [(235, 200, 175), (110, 72, 50), (190, 140, 105), (150, 100, 70), (225, 190, 160), (95, 62, 44), (205, 160, 125)]
SCENES = [dict(k='intro', t=0.0, title='PASTA ADDICTION'), dict(k='bus', t=T(1), title='THE FIRST GUY'), dict(k='cry', t=T(3), title='THE BREADSTICKS'),
 dict(k='need', t=T(4), title='THE HIGH'), dict(k='truck', t=T(6), title='THE TRUCK'), dict(k='lot', t=T(12), title='THE PARKING LOT'),
 dict(k='order', t=T(14), title='THE ORDER'), dict(k='smell', t=T(17), title='THE SMELL'), dict(k='banned', t=T(18), title='THE LIMIT'),
 dict(k='team', t=T(21), title='THE COMMANDERS'), dict(k='outro', t=T(22), title='YOU DECIDE')]
def street():
    im = grad((150, 195, 235), (215, 235, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(90, 90, 95)); d.rectangle((0, 1480, W, 1520), fill=(170, 170, 170))
    for x in (0, 380, 760): d.rectangle((x + 20, 700, x + 340, 1480), fill=(185, 160, 140), outline=(120, 100, 85), width=6)
    return im
def resto():
    im = grad((150, 70, 45), (100, 45, 30)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(110, 75, 50))
    for i in range(5): d.rectangle((i * 220 + 30, 760, i * 220 + 190, 1000), fill=(235, 210, 150), outline=(90, 50, 30), width=6)
    return im
def lot():
    im = grad((40, 50, 90), (90, 80, 110)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(70, 70, 75))
    d.rectangle((560, 900, 1080, 1450), fill=(200, 160, 110), outline=(110, 80, 50), width=8); d.polygon([(540, 900), (820, 760), (1100, 900)], fill=(160, 60, 40))
    d.rounded_rectangle((600, 1160, 1040, 1260), 16, fill=(250, 240, 220), outline=(110, 80, 50), width=5); text(d, (820, 1210), "OLIVE GARDEN", F(FL, 50), fill=(80, 100, 40), stroke=0)
    return im
FIELD = stadium(CB, CG); ST = street(); RS = resto(); LOT = lot()
BG = dict(intro=FIELD, bus=ST, cry=RS, need=RS, truck=ST, lot=LOT, order=RS, smell=ST, banned=LOT, team=LOT, outro=FIELD)
def truck(d, x, y, s=1.0, open_=False, people=0):
    d.rounded_rectangle((x - 300 * s, y - 420 * s, x + 160 * s, y), int(14 * s), fill=(240, 240, 235) if not open_ else (60, 50, 45), outline=(20, 20, 20), width=6)
    if not open_: text(d, (x - 70 * s, y - 220 * s), "MOVING", F(FL, int(70 * s)), fill=(230, 110, 30), stroke=0)
    d.rounded_rectangle((x + 160 * s, y - 280 * s, x + 330 * s, y), int(24 * s), fill=(230, 110, 30), outline=(20, 20, 20), width=6)
    d.rectangle((x + 200 * s, y - 250 * s, x + 300 * s, y - 160 * s), fill=(170, 210, 240), outline=(20, 20, 20), width=4)
    for wx in (x - 200 * s, x + 220 * s): d.ellipse((wx - 60 * s, y - 50 * s, wx + 60 * s, y + 70 * s), fill=(30, 30, 30)); d.ellipse((wx - 25 * s, y - 15 * s, wx + 25 * s, y + 35 * s), fill=(160, 160, 160))
    rnd = random.Random(3)
    for i in range(people):
        cx = x - 260 * s + (i % 7) * 62 * s; cy = y - 330 * s + (i // 7) * 75 * s
        if cy > y - 40 * s: break
        r = 26 * s; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=SKINS[i % len(SKINS)], outline=(20, 20, 20), width=3)
        d.ellipse((cx - 9 * s, cy - 5 * s, cx - 3 * s, cy + 2 * s), fill=(20, 20, 20)); d.ellipse((cx + 3 * s, cy - 5 * s, cx + 9 * s, cy + 2 * s), fill=(20, 20, 20))
def bowl(d, x, y, s=1.0):
    d.chord((x - 90 * s, y - 60 * s, x + 90 * s, y + 60 * s), 0, 180, fill=WHITE, outline=(20, 20, 20), width=4)
    for i in range(5): d.arc((x - 70 * s + i * 25 * s, y - 25 * s, x - 20 * s + i * 25 * s, y + 10 * s), 180, 360, fill=(240, 200, 100), width=int(8 * s))
def stick(d, x, y, s=1.0, a=0):
    dx, dy = math.cos(a) * 70 * s, math.sin(a) * 70 * s; d.line((x - dx, y - dy, x + dx, y + dy), fill=(150, 100, 45), width=int(30 * s)); d.line((x - dx, y - dy, x + dx, y + dy), fill=(225, 175, 95), width=int(22 * s))
def togo(d, x, y, s=1.0):
    d.rectangle((x - 50 * s, y - 40 * s, x + 50 * s, y + 30 * s), fill=WHITE, outline=(20, 20, 20), width=4); d.line((x - 50 * s, y - 10 * s, x + 50 * s, y - 10 * s), fill=(20, 20, 20), width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        truck(d, 640, 1650, 0.9, open_=True, people=14); d = P(img, 'mm8', 300, 0.62, mouth='smile', arm_up=True); x, y, S = sp(300, FB, 0.62, 680, 200); stick(d, x + 40, y - 60, 1.1, -1.2)
        label(d, "UNLIMITED PASTA FOR EVERYONE", CG, 880, 70)
    elif k == 'bus':
        d.rectangle((900, 1000, 915, 1500), fill=(120, 120, 130)); d.rounded_rectangle((830, 960, 990, 1060), 10, fill=(40, 110, 200)); text(d, (910, 1010), "BUS", F(FL, 44), fill=WHITE, stroke=0)
        d = P(img, 'hg', 720, 0.58, mouth='flat' if t < T(2) else 'o', eyes='sleep' if t < T(2) else 'wide'); d = P(img, 'mm8', 330, 0.6, mouth='smile' if t >= T(2) else 'flat', arm_up=t >= T(2))
        if t < T(2): bubble(d, 720, 960, 700, 150, "\"HAVEN'T EATEN ALL DAY\"", 50)
        else: bubble(d, 330, 960, 640, 150, "\"SAY NO MORE.\"", 58)
    elif k == 'cry':
        d.rectangle((60, 1500, 1020, 1560), fill=(140, 90, 50)); d = P(img, 'hg', 540, 0.6, mouth='laugh', eyes='sleep'); tears(d, 540, FB, 0.6, t)
        n = min(4, 1 + int((t - T(3)) / 0.8))
        for i in range(n): bowl(d, 180 + i * 240, 1490, 1.0)
        for i in range(5): stick(d, 200 + i * 170, 1590, 0.8, 0.2 * (i % 2))
        label(d, "%d BOWLS. CRYING INTO BREADSTICKS." % n, WHITE, 880, 64)
    elif k == 'need':
        d = P(img, 'mm8', 540, 1.2, fb=FB + 480, mouth='o' if t < T(5) else 'smug', eyes='wide')
        label(d, "A NEW FEELING" if t < T(5) else "HE NEEDED MORE", (240, 200, 100) if t < T(5) else (230, 60, 60), 900, 96)
    elif k == 'truck':
        ppl = [(T(6), 0), (T(7), 1), (T(8), 15), (T(9), 18), (T(10), 19), (T(11), 27)]; n = step(t, ppl)
        truck(d, 560, 1680, 1.0, open_=t >= T(7), people=n); d = P(img, 'mm8', 160, 0.5, fb=1880, mouth='smile', arm_up=True)
        label(d, step(t, [(T(6), "RENTED A MOVING TRUCK"), (T(7), "THE MAILMAN"), (T(8), "A LITTLE LEAGUE TEAM"), (T(9), "3 GUYS FROM THE SHELTER"), (T(10), "LAUNDROMAT LADY"), (T(11), "HIS BACKUP O-LINE")]), WHITE, 880, 76)
    elif k == 'lot':
        truck(d, 330, 1700, 0.85, open_=True, people=63)
        shake = math.sin(t * 40) * 10 if t >= T(13) else 0; d = P(img, 'mgr', 900 + shake, 0.45, fb=1830, mouth='o', eyes='wide')
        counter(d, "PASSENGERS: 63", CG, 860, 700)
    elif k == 'order':
        if t < T(16):
            for i in range(26): stick(d, 120 + (i % 9) * 105, 1150 + (i // 9) * 70, 0.7, 0.4 * ((i % 3) - 1))
            for i in range(4): bowl(d, 180 + i * 240, 1560, 0.9)
            d = P(img, 'mm8', 540, 0.48, fb=1900, mouth='laugh', arm_up=True)
            counter(d, "BREADSTICKS: 300" if t < T(15) else "EVERY PASTA ON THE MENU", CG, 860, 860)
        else:
            for i in range(18): togo(d, 120 + (i % 9) * 105, 1300 + (i // 9) * 90, 0.9)
            d = P(img, 'hg', 540, 0.5, fb=1900, mouth='laugh'); togo(d, 640, 1580, 1.2)
            label(d, "EVERYBODY GETS A TO-GO BOX", WHITE, 880, 72)
    elif k == 'smell':
        truck(d, 560, 1680, 1.0)
        for i in range(5): stink(d, 330 + i * 110, 1180, t + i * 0.4, (240, 220, 120))
        label(d, "GARLIC BUTTER SMELL: 6 MONTHS", (240, 220, 120), 880, 70)
    elif k == 'banned':
        d = P(img, 'mgr', 820, 0.45, fb=1830, mouth='yell', eyes='angry', arm_up=True); d = P(img, 'mm8', 330, 0.6, mouth='flat', eyes='side_r')
        if t < T(20): label(d, step(t, [(T(18), "KICKED OUT. TOO MUCH UNLIMITED."), (T(19), "ON TO THE NEXT ONE")]), WHITE, 880, 66)
        else: counter(d, "BANNED: 11 RESTAURANTS", (230, 60, 60), 860, 800)
    elif k == 'team':
        truck(d, 760, 1700, 0.8, open_=True, people=40)
        for i, (key, x) in enumerate([('cm0', 120), ('cm1', 330), ('cm2', 540)]): d = P(img, key, x, 0.46, fb=1880, mouth='laugh')
        label(d, "HE TOOK THE WHOLE TEAM", CG, 880, 80)
    elif k == 'outro':
        d = P(img, 'mm8', 420, 0.55, mouth='smile'); stick(d, 760, 1700, 1.4, -0.5); vote(d, "MARIOTA FOR MAYOR?")
