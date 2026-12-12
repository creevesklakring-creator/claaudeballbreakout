T = lambda i: SENT[i][0]
NB_ = (0, 107, 182); NO = (245, 132, 38); BK = (20, 20, 20); DS = (95, 62, 44)
CHARS['ad'] = dict(player('0', DS, NB_, numcol=WHITE, stroke=NO, pants=NB_, hair=(15, 10, 8), style='short', beard='full', big=True), bball=True)
CHARS['adw'] = dict(player('0', DS, (120, 40, 140), numcol=WHITE, stroke=(250, 200, 40), pants=(120, 40, 140), hair=(15, 10, 8), style='short', beard='full', big=True), bball=True)
CHARS['co'] = civ((225, 190, 165), hair=(110, 80, 50), style='short', outfit='polo')
CHARS['mb'] = civ((235, 200, 180), hair=(150, 150, 150), style='balding', outfit='suit')
CHARS['tm'] = dict(player('', (180, 130, 95), (120, 40, 140), numcol=WHITE, stroke=(250, 200, 40), pants=(120, 40, 140), hair=(30, 20, 12), style='swoop'), bball=True)
CHARS['op'] = dict(player('', (225, 190, 160), (30, 140, 90), numcol=WHITE, stroke=BK, pants=(30, 140, 90), hair=(160, 110, 60), style='swoop'), bball=True)
SCENES = [dict(k='intro', t=0.0, title='ANDRE IN THE WNBA'), dict(k='tryout', t=T(1), title='TRYOUT DAY'), dict(k='coaches', t=T(4), title='THE PAPERWORK'),
 dict(k='bench', t=T(7), title='PROBLEM ONE'), dict(k='bus', t=T(9), title='PROBLEM TWO'), dict(k='reb', t=T(11), title='PROBLEM THREE'),
 dict(k='opp', t=T(17), title='NOBODY SHOOTS'), dict(k='role', t=T(19), title='THE WHOLE TEAM'), dict(k='brown', t=T(21), title='MIKE BROWN CALLS'),
 dict(k='stats', t=T(24), title='THE STAT LINE'), dict(k='calc', t=T(29), title='THE STAT GUYS'), dict(k='team', t=T(30), title='TEAMMATES'),
 dict(k='rule', t=T(31), title='NEW RULE'), dict(k='outro', t=T(33), title='YOU DECIDE')]
CT = court((120, 40, 140), (250, 200, 40), name='TRYOUTS'); LR = lockerroom((120, 40, 140))
def bus_bg():
    im = grad((150, 190, 230), (210, 230, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(90, 90, 95))
    d.rounded_rectangle((60, 900, 1020, 1600), 40, fill=(250, 200, 40), outline=BK, width=8)
    for i in range(4): d.rectangle((110 + i * 230, 960, 300 + i * 230, 1150), fill=(180, 210, 235), outline=BK, width=5)
    return im
BUS = bus_bg()
BG = {s['k']: (LR if s['k'] in ('bench', 'brown', 'calc') else BUS if s['k'] == 'bus' else CT) for s in SCENES}
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'adw', 540, 0.66, mouth='smug'); label(d, "ANDRE DRUMMOND: WNBA", WHITE, 880, 76)
    elif k == 'tryout':
        n = sum(t >= T(i) for i in (2, 3)); d = P(img, 'ad', 540, 0.66, mouth='smile')
        d.rounded_rectangle((720, 1450, 900, 1560), 20, fill=NB_, outline=BK, width=5); text(d, (810, 1505), "NY", F(FA, 44), fill=NO, stroke=0)
        if n == 0: label(d, "TRYOUT, KNICKS BAG ON", WHITE, 880, 76)
        else: counter(d, ["6 FOOT 10", "280 POUNDS"][n - 1], (255, 220, 60), 900)
    elif k == 'coaches':
        n = sum(t >= T(i) for i in (5, 6)); d = P(img, 'co', 330, 0.54, mouth=['flat', 'o', 'smile'][n]); d = P(img, 'ad', 790, 0.62, mouth='smile')
        d.rectangle((420, 1380, 560, 1520), fill=WHITE, outline=BK, width=4)
        label(d, ["THEY SHRUG", "NOTHING IN THE RULES", "HE MADE THE TEAM"][n], WHITE, 880, 78)
    elif k == 'bench':
        n = int(t >= T(8)); d = P(img, 'adw', 540, 0.64, mouth='o' if n else 'smile', angle=-6 if n else 0)
        if n: d.line((300, 1700, 500, 1640), fill=(140, 90, 50), width=24); d.line((580, 1640, 780, 1700), fill=(140, 90, 50), width=24); burst(d, 540, 1600, 0.8, "SNAP")
        else: d.rectangle((300, 1660, 780, 1690), fill=(140, 90, 50), outline=BK, width=4)
        label(d, ["THE LOCKER ROOM BENCH", "IT SNAPPED"][n], WHITE, 880, 80)
    elif k == 'bus':
        n = int(t >= T(10)); d = P(img, 'adw', 540, 0.5, fb=1600, mouth='smile')
        label(d, ["THE TEAM BUS", "A WHOLE ROW, BY HIMSELF"][n], WHITE, 880, 78)
    elif k == 'reb':
        n = sum(t >= T(i) for i in (12, 13, 14, 15, 16)); d = P(img, 'adw', 540, 0.64, mouth='laugh' if n >= 2 else 'smug', arm_up=n >= 2)
        if n >= 2: ball(img, 640, 1050 + 20 * math.sin(t * 8), 0.8); d = ImageDraw.Draw(img)
        if n < 2: label(d, ["EVERYBODY ELSE'S PROBLEM", "EVERY MISS IS ANDRE'S"][n], WHITE, 880, 76)
        elif n < 5: label(d, "REBOUND", WHITE, 880, 96)
        else: counter(d, "40 IN THE FIRST HALF", (255, 220, 60), 900)
    elif k == 'opp':
        n = int(t >= T(18)); d = P(img, 'op', 300, 0.5, mouth='o', eyes='wide'); d = P(img, 'op', 560, 0.5, mouth='flat'); d = P(img, 'adw', 840, 0.6, mouth='smug')
        label(d, ["OPPONENTS STOP SHOOTING", "PASS IT AROUND AND HOPE"][n], WHITE, 880, 74)
    elif k == 'role':
        n = int(t >= T(20))
        if n == 0: d = P(img, 'ad', 540, 0.5, mouth='flat'); label(d, "IN NEW YORK: ROLE PLAYER", WHITE, 880, 74)
        else: d = P(img, 'adw', 540, 0.7, mouth='laugh', arm_up=True); label(d, "HERE: THE WHOLE TEAM", WHITE, 880, 78)
    elif k == 'brown':
        n = sum(t >= T(i) for i in (22, 23)); d = P(img, 'mb', 330, 0.56, mouth='o'); d = P(img, 'adw', 790, 0.6, mouth='smug' if n == 2 else 'smile')
        if n == 0: bubble(d, 330, 990, 440, 100, "COMING BACK?", 50)
        elif n == 1: bubble(d, 790, 990, 380, 100, "SOON, COACH", 50)
        else: label(d, "HE DID NOT MEAN IT", WHITE, 880, 80)
    elif k == 'stats':
        n = sum(t >= T(i) for i in (25, 26, 27, 28)); d = P(img, 'adw', 330, 0.56, mouth='laugh', arm_up=True)
        d.rectangle((560, 1000, 1000, 1500), fill=(20, 20, 25), outline=(80, 80, 90), width=8)
        rows = ["PTS 68.2", "REB 411", "BLK 28", "PER GAME"]
        for i in range(min(n, 4)): text(d, (780, 1080 + i * 110), rows[i], F(FA, 60), fill=(255, 220, 60) if i < 3 else WHITE, stroke=0)
        if n == 0: label(d, "THE STAT LINE BROKE THE BOARD", WHITE, 880, 70)
    elif k == 'calc':
        d = P(img, 'co', 330, 0.56, mouth='o', eyes='wide'); d.rounded_rectangle((600, 1150, 960, 1650), 30, fill=(70, 70, 80), outline=BK, width=8); d.rectangle((640, 1190, 920, 1290), fill=(180, 220, 180))
        text(d, (780, 1240), "411", F(FA, 60), fill=BK, stroke=0); label(d, "A BIGGER CALCULATOR", WHITE, 880, 78)
    elif k == 'team':
        d = P(img, 'tm', 300, 0.5, mouth='laugh'); d = P(img, 'adw', 560, 0.62, mouth='smile'); d = P(img, 'tm', 820, 0.5, mouth='laugh'); label(d, "NO MORE BOXING OUT", WHITE, 880, 80)
    elif k == 'rule':
        n = int(t >= T(32)); d = P(img, 'adw', 300, 0.56, mouth='o' if n else 'smile', eyes='wide' if n else None)
        d.rectangle((560, 1150, 980, 1560), fill=WHITE, outline=BK, width=6); text(d, (770, 1230), "NEW RULE", F(FA, 52), fill=BK, stroke=0)
        if n: text(d, (770, 1400), "NO ANDRE", F(FA, 66), fill=(210, 30, 40), stroke=0)
        label(d, ["THE NEXT YEAR", "IT JUST SAID: NO ANDRE"][n], WHITE, 880, 78)
    elif k == 'outro':
        d = P(img, 'adw', 330, 0.58, mouth='smug'); vote2(d, "GREATEST REBOUNDER EVER?", "YES", "NO")
