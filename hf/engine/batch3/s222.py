T = lambda i: SENT[i][0]
RB = (0, 53, 148); RG = (255, 209, 0); BK = (20, 20, 20); SW = (170, 215, 250)
CHARS['pk'] = player('12', (196, 146, 108), RB, numcol=RG, stroke=WHITE, pants=RG, hair=(20, 15, 12), style='swoop', beard='full', trim=RG)
CHARS['ms'] = player('9', (236, 200, 176), RB, numcol=RG, stroke=WHITE, pants=RG, hair=(110, 72, 40), style='short', beard='full', trim=RG)
CHARS['lb'] = player('54', (120, 80, 58), (0, 120, 70), numcol=WHITE, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), big=True, trim=WHITE)
CHARS['sf'] = player('21', (226, 186, 158), (0, 120, 70), numcol=WHITE, stroke=WHITE, pants=WHITE, hair=(90, 60, 36), trim=WHITE)
CHARS['de'] = player('99', (100, 66, 46), (0, 120, 70), numcol=WHITE, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), big=True, beard='full', trim=WHITE)
CHARS['tr'] = civ((226, 186, 158), hair=(90, 60, 36), style='short', outfit='polo')
CHARS['oc'] = coach((232, 194, 170), (0, 120, 70), hair=(120, 120, 124), style='balding', pants=(40, 40, 50))
CHARS['kid'] = civ((232, 196, 170), hair=(150, 90, 45), style='short', outfit='shirt')
CHARS['lg'] = dict(civ((232, 194, 170), hair=(90, 90, 94), style='short', outfit='suit'), glasses=True)
SCENES = [dict(k='intro', t=0.0, title='THE SLIP N SLIDE'), dict(k='warm', t=T(1), title='WARMUPS'), dict(k='tackle', t=T(4), title='FIRST CATCH'),
 dict(k='td', t=T(6), title='TOUCHDOWN'), dict(k='safeties', t=T(8), title='DOUBLE TEAM'), dict(k='mop', t=T(10), title='THE MOP'),
 dict(k='mitts', t=T(11), title='OVEN MITTS'), dict(k='coaches', t=T(12), title='THE FIX'), dict(k='name', t=T(17), title='THE NICKNAME'),
 dict(k='kids', t=T(18), title='RIDES'), dict(k='league', t=T(19), title='THE LEAGUE'), dict(k='season', t=T(20), title='THE SEASON'),
 dict(k='hof', t=T(21), title='HALL OF FAME'), dict(k='outro', t=T(22), title='YOU DECIDE')]
ST = stadium(RB, RG); LR = lockerroom(RB); OF = office_bg()
BG = {s['k']: (LR if s['k'] in ('warm', 'mitts') else OF if s['k'] in ('league', 'hof') else ST) for s in SCENES}
def MS(img, x, sc=0.56, **kw):
    d = P(img, 'ms', x, sc, **kw); curly_top(d, x, FB, sc, col=(110, 72, 40)); return d
def PK(img, x, sc=0.6, t=0, **kw):
    d = P(img, 'pk', x, sc, **kw); sweat(d, x, FB, sc, t, col=SW, n=8)
    return d
def puddle(d, x, y, w=260): d.ellipse((x - w, y - w * 0.18, x + w, y + w * 0.18), fill=SW, outline=(90, 150, 210), width=5)
def slider(img, key, x, y_off, ang):
    return P(img, key, x, 0.5, fb=FB + y_off, angle=ang, mouth='o', eyes='wide')
def mop(d, x, y):
    d.line((x, y - 300, x - 40, y), fill=(140, 100, 60), width=12)
    for i in range(9): d.line((x - 40, y, x - 100 + i * 15, y + 70), fill=(235, 235, 220), width=8)
def mitt(d, x, y): d.rounded_rectangle((x - 60, y - 80, x + 60, y + 60), 40, fill=(200, 60, 50), outline=BK, width=5); d.ellipse((x + 30, y - 40, x + 90, y + 10), fill=(200, 60, 50), outline=BK, width=5)
def board(d, x, y, col): d.rounded_rectangle((x - 50, y - 130, x + 50, y + 130), 40, fill=col, outline=BK, width=5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = PK(img, 540, 0.62, t=t, mouth='smile'); label(d, "PUKA NACUA" if t < 2.5 else "SLIPPERY BACK SWEAT", WHITE, 880, 92)
    elif k == 'warm':
        n = sum(t >= T(i) for i in (2, 3)); puddle(d, 540, 1700, 300 + 40 * n); d = PK(img, 540, 0.6, t=t, mouth='smile')
        label(d, ["IT STARTED IN WARMUPS", "A PUDDLE FOLLOWED HIM", "SHINING LIKE A GLAZED DONUT"][n], WHITE, 880, 80)
    elif k == 'tackle':
        n = int(t >= T(5)); d = PK(img, 330, 0.56, t=t, mouth='smile'); f = min(1, u / 1.2)
        slider(img, 'lb', int(560 + 380 * f), 80, -70 * f); d = ImageDraw.Draw(img)
        if n: puddle(d, 800, 1750, 200)
        label(d, ["LIKE A BAR OF SOAP", "HE SLID 20 YARDS ON HIS FACE"][n], WHITE, 880, 80)
    elif k == 'td':
        n = int(t >= T(7)); d = PK(img, 540, 0.6, t=t, mouth='yell' if n else 'smile', arm_up=n == 1)
        if n: burst(d, 540, 1150, 1.4, "TOUCHDOWN")
        label(d, ["PUKA JUST KEPT RUNNING", "TOUCHDOWN"][n], WHITE, 880, 88)
    elif k == 'safeties':
        n = int(t >= T(9)); d = PK(img, 540, 0.56, t=t, mouth='smug')
        if not n: P(img, 'sf', 200, 0.5, mouth='yell'); P(img, 'sf', 880, 0.5, mouth='yell')
        else: slider(img, 'sf', 150, 60, 50); slider(img, 'sf', 930, 60, -50)
        d = ImageDraw.Draw(img); label(d, ["TWO SAFETIES TRY TOGETHER", "THEY BOUNCE INTO THE BENCH"][n], WHITE, 880, 80)
    elif k == 'mop':
        d = P(img, 'tr', 420, 0.56, mouth='flat', eyes='side_r'); mop(d, 640, 1600); puddle(d, 700, 1720, 240); label(d, "MOP THE END ZONE AFTER EVERY SCORE", WHITE, 880, 68)
    elif k == 'mitts':
        d = MS(img, 540, 0.6, mouth='flat'); hx, hy = sp(540, FB, .6, 760, 700)[:2]; mitt(d, hx, hy); mitt(d, 1080 - hx, hy)
        label(d, "STAFFORD: OVEN MITTS", WHITE, 880, 92)
    elif k == 'coaches':
        n = sum(t >= T(i) for i in (13, 14, 15, 16))
        if n < 3: d = P(img, 'oc', 540, 0.58, mouth='yell' if n == 0 else 'smug')
        else: d = P(img, 'de', 540, 0.58, mouth='flat'); d.rounded_rectangle((330, 1080, 750, 1700), 60, fill=(245, 245, 250), outline=BK, width=6)
        if n == 1: hx, hy = sp(540, FB, .58, 760, 700)[:2]; d.ellipse((hx - 50, hy - 50, hx + 50, hy + 50), fill=(200, 170, 110), outline=BK, width=4)
        if n == 2: d.rectangle((0, 1760, 1080, 1920), fill=(190, 180, 160))
        if n == 4: P(img, 'pk', 860, 0.42, fb=1880, mouth='smug'); d = ImageDraw.Draw(img)
        label(d, ["COACHES TRIED EVERYTHING", "SANDPAPER GLOVES", "KITTY LITTER ON THE FIELD", "A FULL TOWEL SUIT", "NOTHING STUCK"][n], WHITE, 880, 84)
    elif k == 'name':
        d = PK(img, 540, 0.6, t=t, mouth='smile'); puddle(d, 540, 1720, 380); label(d, "THE SLIP N SLIDE", WHITE, 880, 100)
    elif k == 'kids':
        puddle(d, 540, 1740, 460); PK(img, 300, 0.52, t=t, mouth='laugh'); P(img, 'kid', 620, 0.4, fb=1880, mouth='laugh'); P(img, 'kid', 860, 0.4, fb=1880, mouth='smile')
        d = ImageDraw.Draw(img); board(d, 620, 1700, (240, 80, 80)); board(d, 860, 1700, (80, 200, 120)); label(d, "KIDS LINE UP FOR RIDES", WHITE, 880, 88)
    elif k == 'league':
        d = P(img, 'lg', 540, 0.58, mouth='flat'); d.rounded_rectangle((720, 1300, 840, 1520), 20, fill=SW, outline=BK, width=5)
        label(d, "LEGAL. JUST VERY GREASY", WHITE, 880, 88)
    elif k == 'season':
        d = PK(img, 540, 0.58, t=t, mouth='yell', arm_up=True); scoreboard(d, "TACKLE RECORD", "", y=1100); scoreboard(d, "MOPS: $2M", "", y=1240, col=(120, 220, 255))
        label(d, "BY THE END OF THE SEASON", WHITE, 880, 84)
    elif k == 'hof':
        d = MS(img, 330, 0.56, mouth='smile'); d.rectangle((640, 1050, 980, 1550), fill=(60, 40, 30), outline=(220, 180, 60), width=14); mitt(d, 810, 1300)
        text(d, (810, 1500), "HALL OF FAME", F(FA, 36), fill=(220, 180, 60), stroke=0); label(d, "MITTS TO THE HALL OF FAME", WHITE, 880, 84)
    elif k == 'outro': d = PK(img, 540, 0.56, t=t, mouth='smug'); vote2(d, "WOULD YOU TRY TO TACKLE PUKA?", "YES", "NO WAY")
