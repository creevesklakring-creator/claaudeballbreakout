T = lambda i: SENT[i][0]
NR = (170, 0, 0); NG = (173, 153, 93); RED = (200, 20, 30)
CHARS['mj'] = player('10', (238, 205, 180), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(110, 75, 45), style='swoop', trim=NG)
CHARS['mjs'] = player('10', (238, 205, 180), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(110, 75, 45), style='swoop', beard='stubble', trim=NG)
CHARS['ks'] = coach((232, 196, 170), (30, 30, 35), hair=(90, 70, 50), style='short', beard='stubble')
CHARS['bp'] = player('13', (238, 205, 180), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(120, 85, 50), style='short', trim=NG)
CHARS['cmc'] = player('23', (238, 205, 180), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(110, 75, 45), style='short', trim=NG)
CHARS['gk'] = player('85', (235, 200, 175), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(120, 85, 50), style='swoop', beard='full', big=True, trim=NG)
CHARS['tm'] = player('99', (110, 72, 50), NR, numcol=WHITE, stroke=NG, pants=NG, big=True, beard='full', trim=NG)
SCENES = [dict(k='intro', t=0.0, title='COMRADE MAC'), dict(k='start', t=T(1), title='HOW IT STARTED'), dict(k='book', t=T(2), title='THE PLAYBOOK'),
 dict(k='caught', t=T(3), title='2 MINUTE DRILL'), dict(k='noup', t=T(4), title='THE RESPONSE'), dict(k='bench', t=T(6), title='WEEK 3'),
 dict(k='stink', t=T(7), title='THE SMELL'), dict(k='purdy', t=T(9), title='THE INJURY'), dict(k='chapter', t=T(10), title='NOT NOW'),
 dict(k='limp', t=T(12), title=''), dict(k='pamph', t=T(13), title='THE LOCKER ROOM'), dict(k='bread', t=T(15), title='THE BREAD LINE'),
 dict(k='sob', t=T(16), title='THE ENDING'), dict(k='plan', t=T(17), title='THE BACKUP ROLE'), dict(k='outro', t=T(19), title='YOU DECIDE')]
FIELD = stadium(NR, NG)
def sunny():
    im = stadium(NR, NG); d = ImageDraw.Draw(im); d.ellipse((800, 330, 1000, 530), fill=(255, 215, 60)); return im
def snowfield():
    im = stadium(NR, NG); d = ImageDraw.Draw(im); d.rectangle((0, 1250, W, H), fill=(235, 240, 250)); return im
LOCK = lockerroom((150, 20, 20))
BG = dict(intro=sunny(), start=FIELD, book=grad((90, 20, 20), (40, 10, 10)), caught=FIELD, noup=FIELD, bench=sunny(), stink=sunny(), purdy=FIELD,
          chapter=sunny(), limp=FIELD, pamph=LOCK, bread=LOCK, sob=LOCK, plan=LOCK, outro=snowfield())
def star(d, x, y, r, col=(255, 220, 0)):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.4; pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=col)
def furhat(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 150)
    d.rounded_rectangle((x - 230 * S, y - 110 * S, x + 230 * S, y + 60 * S), int(60 * S), fill=(110, 75, 45), outline=(20, 20, 20), width=max(3, int(6 * S)))
    for s in (-1, 1): d.rounded_rectangle((x + s * 230 * S - 50 * S, y, x + s * 230 * S + 50 * S, y + 230 * S), int(30 * S), fill=(110, 75, 45), outline=(20, 20, 20), width=max(3, int(6 * S)))
    star(d, x, y - 30 * S, 40 * S, RED)
def blanket(d, cx, fb, sc):
    x0, y0, S = sp(cx, fb, sc, 230, 640); x1, y1, _ = sp(cx, fb, sc, 670, 1000)
    d.rounded_rectangle((x0, y0, x1, y1), int(40 * S), fill=(120, 110, 90), outline=(20, 20, 20), width=max(3, int(6 * S)))
    for j in range(4): d.line((x0 + 20 * S, y0 + (60 + j * 80) * S, x1 - 20 * S, y0 + (60 + j * 80) * S), fill=(90, 80, 65), width=max(2, int(8 * S)))
def bookat(d, x, y, s=1.0, title="HOW THE STEEL\nWAS TEMPERED", col=(120, 85, 55)):
    d.rounded_rectangle((x - 170 * s, y - 120 * s, x + 170 * s, y + 120 * s), int(14 * s), fill=col, outline=(20, 20, 20), width=max(3, int(6 * s)))
    d.line((x, y - 120 * s, x, y + 120 * s), fill=(20, 20, 20), width=max(2, int(5 * s)))
    star(d, x - 85 * s, y - 50 * s, 30 * s, (200, 25, 35))
    for i, ln in enumerate(title.split('\n')): text(d, (x + 85 * s, y - 30 * s + i * 40 * s), ln, F(FL, max(12, int(26 * s))), fill=(255, 235, 200), stroke=0)
def candle(d, x, y, t, s=1.0):
    d.rectangle((x - 18 * s, y - 90 * s, x + 18 * s, y), fill=(245, 235, 200), outline=(20, 20, 20), width=3)
    f = 1 + 0.15 * math.sin(t * 20)
    d.ellipse((x - 14 * s, y - 140 * s * f, x + 14 * s, y - 90 * s), fill=(255, 170, 40)); d.ellipse((x - 6 * s, y - 120 * s * f, x + 6 * s, y - 95 * s), fill=(255, 240, 150))
def MJ(img, x, sc=0.62, fb=None, t=0, read=True, hat=False, blank=False, key='mj', tit="HOW THE STEEL\nWAS TEMPERED", **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw)
    if blank: blanket(d, x, fb, sc)
    if hat: furhat(d, x, fb, sc)
    if read: bx, by, S = sp(x, fb, sc, 450, 960); bookat(d, bx, by, S * 1.05, tit)
    return d
def pamphlet(d, x, y, s=1.0, ang=0):
    d.rectangle((x - 60 * s, y - 80 * s, x + 60 * s, y + 80 * s), fill=(240, 235, 220), outline=(20, 20, 20), width=4); star(d, x, y - 30 * s, 26 * s, (200, 25, 35))
    for j in range(3): d.line((x - 40 * s, y + 20 * s + j * 18 * s, x + 40 * s, y + 20 * s + j * 18 * s), fill=(120, 120, 120), width=4)
def bar(d, x, y, s=1.0):
    d.rounded_rectangle((x - 70 * s, y - 25 * s, x + 70 * s, y + 25 * s), 10, fill=(90, 60, 40), outline=(20, 20, 20), width=4); text(d, (x, y), "PROTEIN", F(FL, int(24 * s)), fill=WHITE, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        bench(d); d = MJ(img, 540, 0.72, hat=True, mouth='smug', eyes='side_l'); candle(d, 850, 1560, t, 1.3)
        label(d, "MAC JONES READS SOVIET BOOKS", (255, 215, 60), 880, 70)
    elif k == 'start':
        d = MJ(img, 540, 0.68, mouth='smile', eyes='side_l'); label(d, "IT STARTED INNOCENT", WHITE, 880, 84)
    elif k == 'book':
        d.rounded_rectangle((170, 1050, 910, 1650), 30, fill=(235, 235, 235), outline=(20, 20, 20), width=8); text(d, (540, 1110), "49ERS PLAYBOOK", F(FL, 56), fill=NR, stroke=0)
        for i in range(4): d.line((230, 1200 + i * 30, 380, 1200 + i * 30), fill=(150, 150, 150), width=6)
        bookat(d, 600, 1420, 1.5); label(d, "HIDDEN INSIDE", (255, 215, 60), 900, 90)
    elif k == 'caught':
        d = P(img, 'ks', 800, 0.62, mouth='yell', eyes='angry', headset=True); d = MJ(img, 330, 0.62, mouth='smile', eyes='sleep')
        label(d, "CAUGHT READING", WHITE, 880, 84)
    elif k == 'noup':
        d = MJ(img, 540, 1.3, fb=FB + 560, mouth='flat', eyes='sleep', hat=t >= T(5))
        if t < T(5): label(d, "DIDN'T EVEN LOOK UP", WHITE, 900, 84)
        else: bubble(d, 540, 960, 900, 200, "\"THE TRACTOR QUOTAS WILL\nBE MET, COMRADE.\"", 52)
    elif k == 'bench':
        bench(d); d = MJ(img, 480, 0.66, hat=True, blank=True, mouth='smile', eyes='sleep'); candle(d, 820, 1600, t, 1.3)
        label(d, step(t, [(T(6), "FUR HAT"), (T(6) + 2.0, "WOOL BLANKET"), (T(6) + 3.8, "CANDLELIGHT. IN CALIFORNIA.")]), WHITE, 880, 76)
    elif k == 'stink':
        bench(d); d = MJ(img, 480, 0.66, hat=True, blank=True, mouth='smug', eyes='side_l')
        for i in range(4): stink(d, 300 + i * 160, 1150 + (i % 2) * 60, t + i * 0.4)
        flies(d, 640, 1050, t, 5)
        if t < T(8): counter(d, "DAYS WITHOUT A SHOWER: 9", (255, 90, 90), 880, 820)
        else: label(d, "BOILED CABBAGE + WET SOCKS", (200, 230, 120), 880, 70)
    elif k == 'purdy':
        d = P(img, 'bp', 760, 0.55, angle=-80, fb=FB + 40, mouth='o', eyes='sleep'); d = P(img, 'ks', 330, 0.62, mouth='yell', eyes='wide', headset=True)
        if t >= T(9) + 1.8: bubble(d, 540, 940, 640, 140, "\"MAC, YOU'RE IN!\"", 64)
        else: label(d, "PURDY GOES DOWN", (255, 90, 90), 900, 84)
    elif k == 'chapter':
        bench(d); d = MJ(img, 540, 0.7, hat=True, blank=True, mouth='flat', eyes='sleep'); candle(d, 860, 1600, t, 1.3)
        bubble(d, 540, 940, 900, 150, "\"I MUST FINISH THE CHAPTER.\"" if t < T(11) else "\"ONLY 600 PAGES LEFT.\"", 54)
    elif k == 'limp':
        x = 800 - (t - T(12)) * 120; d = P(img, 'bp', x, 0.62, angle=8 * math.sin(t * 8), mouth='flat', eyes='angry')
        d.rounded_rectangle((x - 70, 1600, x + 70, 1680), 12, fill=(160, 200, 240), outline=(20, 20, 20), width=4)
        label(d, "PURDY LIMPS BACK IN", WHITE, 880, 84)
    elif k == 'pamph':
        if t < T(14):
            d = P(img, 'tm', 800, 0.6, mouth='o', eyes='side_l'); d = MJ(img, 320, 0.62, read=False, hat=True, arm_up=True, mouth='smile'); x, y, S = sp(320, FB, 0.62, 680, 200); pamphlet(d, x, y, 1.0)
            for i in range(5): pamphlet(d, 150 + i * 190, 1780, 0.7)
            label(d, "PAMPHLETS", (255, 215, 60), 880, 90)
        else:
            cooler(d, 540, 1450, 2.2, NR); d.rounded_rectangle((90, 1020, 990, 1170), 24, fill=WHITE, outline=(20, 20, 20), width=6)
            text(d, (540, 1095), "PEOPLE'S HYDRATION COLLECTIVE", F(FL, 52), fill=RED, stroke=0); star(d, 540, 1350, 60, WHITE)
    elif k == 'bread':
        for i, key in enumerate(['tm', 'gk', 'cmc']): d = P(img, key, 150 + i * 250, 0.46, mouth='flat', eyes='sleep' if key != 'cmc' else 'angry')
        d = MJ(img, 920, 0.46, read=False, hat=True, mouth='smug'); bar(d, 920, 1120, 1.3)
        label(d, "CMC WAITS FOR A PROTEIN BAR", WHITE, 880, 66)
    elif k == 'sob':
        d = P(img, 'gk', 800, 0.62, mouth='o', eyes='wide'); d = MJ(img, 340, 0.64, hat=True, mouth='o', eyes='sleep', tit="AND QUIET\nFLOWS THE DON")
        tears(d, 340, FB, 0.64, t)
        if t >= T(16) + 3.8:
            x, y, S = sp(800, FB, 0.62, 450, 700); d.ellipse((x - 40, y - 25, x + 40, y + 25), fill=(170, 220, 150), outline=(80, 120, 60), width=4); label(d, "ON KITTLE'S JERSEY", (170, 230, 140), 880, 84)
        else: label(d, "SOBBING", (150, 200, 255), 880, 90)
    elif k == 'plan':
        d = MJ(img, 330, 0.62, read=False, hat=True, mouth='smug', eyes='side_l')
        if t < T(18): board(d, [("BACKUP ROLE", (180, 180, 180))], y0=1150, w=520); d.line((400, 1260, 900, 1200), fill=RED, width=14)
        else: board(d, [("THE 5 YEAR PLAN", (255, 90, 90)), ("YEAR 1: BENCH", WHITE), ("YEAR 5: QB1", (255, 215, 60))], y0=1080, w=560)
        label(d, "IT'S NOT A BACKUP ROLE", WHITE, 900, 76)
    elif k == 'outro':
        d = MJ(img, 420, 0.55, hat=True, mouth='smile'); snow(d, t, 40); vote(d, "TRADE MAC JONES TO SIBERIA?")
