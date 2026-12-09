T = lambda i: SENT[i][0]
EG = (0, 76, 84); ES = (165, 172, 175); SKJ = (110, 72, 50); CH = (245, 165, 30)
CHARS['jh1'] = player('1', SKJ, EG, numcol=WHITE, stroke=ES, pants=WHITE, hair=(20, 15, 10), style='short', beard='full', trim=ES)
CHARS['jhs'] = coach(SKJ, SKJ, hair=(20, 15, 10), style='short', beard='full', pants=EG)
CHARS['ns'] = coach((235, 200, 175), EG, hair=(110, 85, 60), style='short', beard='stubble')
for i, sk in enumerate([(95, 62, 44), (230, 195, 170), (150, 100, 70), (210, 170, 135)]):
    CHARS['eg%d' % i] = player(str(90 + i * 2), sk, EG, numcol=WHITE, stroke=ES, pants=WHITE, big=True, beard='full', trim=ES)
SCENES = [dict(k='intro', t=0.0, title='NACHO NAVEL'), dict(k='cook', t=T(1), title='THE COOKOUT'), dict(k='pool', t=T(3), title='THE DISCOVERY'),
 dict(k='refill', t=T(4), title='THE MYSTERY'), dict(k='nick', t=T(7), title='NICK SIRIANNI'), dict(k='film', t=T(9), title='FILM SESSION'),
 dict(k='tout', t=T(10), title='TIMEOUT'), dict(k='stare', t=T(11), title='JALEN'), dict(k='crust', t=T(12), title='COLD DAYS'),
 dict(k='smell', t=T(13), title='THE LOCKER ROOM'), dict(k='tops', t=T(14), title='TOPPINGS'), dict(k='line', t=T(16), title='NOON'), dict(k='outro', t=T(19), title='YOU DECIDE')]
FIELD = stadium(EG, ES); LOCK = lockerroom((0, 70, 78))
def yard():
    im = grad((150, 200, 240), (210, 230, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(110, 170, 80))
    d.rectangle((760, 1350, 1000, 1560), fill=(60, 60, 65)); d.rectangle((740, 1330, 1020, 1360), fill=(90, 90, 95))
    for i in range(3): stink(d, 820 + i * 60, 1300, 0, (200, 200, 200))
    return im
YARD = yard(); FILM = grad((40, 40, 50), (20, 20, 25))
BG = dict(intro=LOCK, cook=YARD, pool=YARD, refill=LOCK, nick=FIELD, film=FILM, tout=FIELD, stare=LOCK, crust=FIELD, smell=LOCK, tops=LOCK, line=LOCK, outro=FIELD)
def cheese(d, cx, fb, sc, t, crust=False, full=1.0):
    x, y, S = navelpt(cx, fb, sc); r = 55 * S * 1.4
    d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=CH if not crust else (200, 120, 20), outline=(180, 100, 10), width=max(2, int(5 * S)))
    for i in range(3):
        bx = x + math.sin(t * 3 + i * 2) * r * 0.5; by = y + math.cos(t * 2 + i) * r * 0.25; br = r * (0.12 + 0.06 * math.sin(t * 5 + i))
        d.ellipse((bx - br, by - br, bx + br, by + br), outline=(255, 220, 120), width=max(2, int(3 * S)))
    if crust:
        for i in range(8): a = i * 0.8; d.ellipse((x + math.cos(a) * r - 8, y + math.sin(a) * r * 0.7 - 6, x + math.cos(a) * r + 8, y + math.sin(a) * r * 0.7 + 6), fill=(150, 80, 10))
    return x, y, S
def chip(d, x, y, s=1.0, dip=True):
    d.polygon([(x - 40 * s, y + 30 * s), (x + 40 * s, y + 30 * s), (x, y - 50 * s)], fill=(240, 200, 90), outline=(180, 130, 40))
    if dip: d.polygon([(x - 26 * s, y + 30 * s), (x + 26 * s, y + 30 * s), (x, y - 10 * s)], fill=CH)
def JHS(img, x, sc=0.62, fb=None, t=0, crust=False, jersey=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jh1' if jersey else 'jhs', x, sc, fb=fb, **kw)
    if jersey:
        x0, y0, S = sp(x, fb, sc, 340, 800); x1, y1, _ = sp(x, fb, sc, 560, 960); d.rounded_rectangle((x0, y0, x1, y1), int(20 * S), fill=SKJ)
        x0, y0, _ = sp(x, fb, sc, 320, 760); x1, y1, _ = sp(x, fb, sc, 580, 820); d.rounded_rectangle((x0, y0, x1, y1), int(20 * S), fill=EG, outline=(0, 50, 55), width=max(2, int(4 * S)))
    cheese(d, x, fb, sc, t, crust); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JHS(img, 380, 0.66, t=t, jersey=True, mouth='flat', eyes='side_l'); x, y, S = navelpt(380, FB, 0.66)
        d = P(img, 'ns', 800, 0.58, mouth='laugh', eyes='wide', arm_up=True); chip(d, x + 80, y - 30, 1.3)
        label(d, "JALEN HURTS' NACHO BELLY BUTTON", CH, 880, 64)
    elif k == 'cook':
        if t < T(2): d = P(img, 'jh1', 420, 0.62, mouth='smile'); label(d, "THE TEAM COOKOUT", WHITE, 880, 84)
        else: d = P(img, 'jhs', 420, 0.62, mouth='o', eyes='wide'); label(d, "SHIRT OFF...", WHITE, 880, 90)
    elif k == 'pool':
        d = JHS(img, 540, 0.95, fb=FB + 200, t=t, mouth='o', eyes='wide'); label(d, "WARM. BUBBLING. ORANGE.", CH, 900, 80)
    elif k == 'refill':
        d = JHS(img, 380, 0.64, t=t, mouth='flat', eyes='side_l'); x, y, S = navelpt(380, FB, 0.64)
        if t >= T(6):
            d = P(img, 'eg1', 820, 0.55, mouth='o', eyes='wide', arm_up=True); d.ellipse((x + 40, y - 20, x + 110, y + 20), fill=(200, 200, 210)); d.line((x + 110, y, x + 260, y - 120), fill=(200, 200, 210), width=10)
            label(d, "FULL AGAIN BY MORNING", CH, 880, 80)
        else: label(d, "NOBODY KNOWS WHERE IT COMES FROM" if t < T(5) else "IT NEVER RUNS OUT", WHITE, 880, 64)
    elif k == 'nick':
        if t < T(8): d = P(img, 'ns', 540, 0.68, mouth='laugh', eyes='wide', arm_up=int(t * 4) % 2 == 0); label(d, "NICK LOST HIS MIND", CH, 880, 84)
        else:
            d = P(img, 'ns', 540, 0.66, mouth='smile', arm_up=True); x, y, S = sp(540, FB, 0.66, 680, 200)
            d.rounded_rectangle((x - 70, y - 100, x + 70, y + 100), 16, fill=(230, 60, 40), outline=(120, 20, 10), width=5); text(d, (x, y), "CHIPS", F(FL, 36), fill=WHITE, stroke=0)
            d.line((760, 1650, 880, 1850), fill=(60, 60, 65), width=10); d.line((880, 1650, 760, 1850), fill=(60, 60, 65), width=10); d.rectangle((740, 1620, 900, 1660), fill=(60, 60, 65))
            label(d, "TORTILLA CHIPS + A FOLDING CHAIR", WHITE, 880, 64)
    elif k == 'film':
        d.rectangle((160, 760, 920, 1180), fill=(220, 230, 240)); d = JHS(img, 380, 0.5, fb=1850, t=t, mouth='flat', eyes='side_l'); x, y, S = navelpt(380, 1850, 0.5)
        d = P(img, 'ns', 760, 0.5, fb=1850, mouth='smile', eyes='side_l', arm_up=True); ph = (t * 1.2) % 1; chip(d, x + 90 + (1 - abs(ph - 0.5) * 2) * 60, y - 20 - abs(ph - 0.5) * 300, 1.0)
        label(d, "*DIP*", CH, 1280, 90)
    elif k == 'tout':
        d = JHS(img, 380, 0.64, t=t, jersey=True, mouth='flat', eyes='side_l'); x, y, S = navelpt(380, FB, 0.64)
        d = P(img, 'ns', 800 - min(1, (t - T(10)) / 1.5) * 100, 0.6, mouth='laugh', arm_up=True)
        d.ellipse((x + 30, y - 30, x + 100, y + 20), fill=(200, 200, 210)); label(d, "LIFTED THE JERSEY. SCOOP.", WHITE, 880, 70)
    elif k == 'stare':
        d = JHS(img, 540, 0.95, fb=FB + 200, t=t, mouth='flat', eyes='normal'); label(d, "NO EXPRESSION", ES, 900, 90)
    elif k == 'crust':
        for i in range(12): fx = (i * 97 + t * 40) % 1080; fy = (i * 173 + t * 150) % 1900; d.ellipse((fx - 7, fy - 7, fx + 7, fy + 7), fill=WHITE)
        d = JHS(img, 540, 0.95, fb=FB + 200, t=t, crust=True, mouth='flat', eyes='side_l'); x, y, S = navelpt(540, FB + 560, 1.3)
        if t >= T(12) + 2.5: d.ellipse((x + 60, y - 50, x + 120, y + 10), fill=(235, 200, 175), outline=(20, 20, 20), width=4); label(d, "SCRAPED WITH HIS THUMBNAIL. ATE IT.", CH, 900, 56)
        else: label(d, "CRUSTY AROUND THE EDGES", (200, 120, 20), 900, 74)
    elif k == 'smell':
        d = JHS(img, 540, 0.66, t=t, mouth='flat')
        for i in range(5): stink(d, 280 + i * 130, 1200 + (i % 2) * 80, t + i * 0.3, (230, 190, 90))
        label(d, "GAS STATION HOT DOG ROLLER", CH, 880, 70)
    elif k == 'tops':
        d = JHS(img, 540, 0.95, fb=FB + 200, t=t, mouth='flat', eyes='side_l'); x, y, S = navelpt(540, FB + 200, 0.95)
        for i in range(5): d.ellipse((x - 70 + i * 30, y - 30 + (i % 2) * 20, x - 46 + i * 30, y - 6 + (i % 2) * 20), fill=(60, 150, 50), outline=(30, 90, 30), width=3)
        if t >= T(15):
            for i in range(4): d.ellipse((x - 40 + i * 25, y + 10, x - 22 + i * 25, y + 28), fill=(210, 40, 30))
        label(d, "D-LINE: JALAPENOS" if t < T(15) else "O-LINE: SALSA", (60, 200, 80) if t < T(15) else (230, 60, 40), 900, 84)
    elif k == 'line':
        d = JHS(img, 260, 0.56, t=t, mouth='flat')
        for i in range(4): d = P(img, 'eg%d' % i, 480 + i * 170, 0.42, fb=1800, mouth='smile', eyes='side_l')
        if t < T(17): label(d, "A LINE OUT THE DOOR", WHITE, 880, 84)
        elif t < T(18): board(d, [("$3 PER SCOOP", CH), ("ALL TO CHARITY", (80, 230, 120))], y0=860, w=700)
        else: board(d, [("NICK: SEASON PASS", CH)], y0=880, w=700)
    elif k == 'outro':
        d = JHS(img, 420, 0.55, t=t, jersey=True, mouth='flat'); x, y, S = navelpt(420, FB, 0.55); chip(d, x + 70, y - 30, 1.0); vote(d, "WOULD YOU DIP A CHIP?")
