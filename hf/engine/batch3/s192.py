T = lambda i: SENT[i][0]
FR = (167, 25, 48); BK = (20, 20, 20); BS = (130, 85, 58)
CHARS['bij'] = player('7', BS, FR, numcol=WHITE, stroke=BK, pants=(30, 30, 30), hair=(20, 14, 10), style='short', beard='stubble', big=True)
CHARS['bijt'] = dict(player('7', BS, (220, 40, 50), numcol=WHITE, stroke=(250, 210, 60), pants=(30, 30, 30), hair=(20, 14, 10), style='short', beard='stubble', big=True), bball=True)
CHARS['eq'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='polo')
CHARS['chef'] = civ((150, 100, 70), hair=(25, 18, 12), style='short', outfit='shirt')
CHARS['tm'] = player('', (110, 72, 50), FR, numcol=WHITE, stroke=BK, pants=(30, 30, 30), hair=(20, 15, 10), style='short', beard='full', big=True)
CHARS['co'] = coach((225, 190, 165), FR, hair=(110, 80, 50), style='short', beard='stubble')
CHARS['op'] = dict(player('', (235, 210, 190), (40, 90, 200), numcol=WHITE, stroke=BK, pants=(30, 30, 30), hair=(20, 15, 10), style='swoop'), bball=True)
SCENES = [dict(k='intro', t=0.0, title='PING PONG BIJAN'), dict(k='tv', t=T(1), title='TUESDAY NIGHT'), dict(k='buy', t=T(5), title='THE TABLES'),
 dict(k='paddle', t=T(8), title='THE PADDLE'), dict(k='lose', t=T(9), title='EARLY DAYS'), dict(k='train', t=T(11), title='THE GRIND'),
 dict(k='coach', t=T(15), title='THE COACH'), dict(k='china', t=T(17), title='NATIONALS'), dict(k='wins', t=T(19), title='THE RUN'),
 dict(k='titles', t=T(22), title='DYNASTY'), dict(k='endzone', t=T(25), title='TROPHY ROOM'), dict(k='outro', t=T(26), title='YOU DECIDE')]
ST = stadium(FR, BK); LR = lockerroom(FR)
def home_bg():
    im = grad((60, 50, 70), (90, 80, 100)); d = ImageDraw.Draw(im); d.rectangle((0, 1600, W, H), fill=(110, 80, 60))
    d.rectangle((560, 900, 1000, 1200), fill=(20, 20, 25), outline=BK, width=10); d.rectangle((580, 920, 980, 1180), fill=(60, 130, 200)); d.rectangle((760, 1060, 800, 1080), fill=WHITE); return im
def hall_bg(col=(150, 30, 40)):
    im = grad((40, 40, 60), (80, 70, 90)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=col)
    for i in range(12): d.ellipse((i * 95, 1000 + (i % 2) * 40, i * 95 + 70, 1070 + (i % 2) * 40), fill=(200 - i * 5, 160, 140))
    return im
HM = home_bg(); HL = hall_bg((130, 30, 40)); CN = hall_bg((180, 30, 30))
BG = {s['k']: (HM if s['k'] == 'tv' else LR if s['k'] in ('buy', 'paddle', 'lose', 'train', 'coach') else CN if s['k'] in ('china', 'wins', 'titles') else ST) for s in SCENES}
def BJ(img, key, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw); twists_top(d, x, fb, sc, col=(20, 14, 10)); return d
def table(d, x, y, w=520):
    d.rectangle((x - w / 2, y - 30, x + w / 2, y), fill=(20, 90, 60), outline=BK, width=6); d.line((x, y - 30, x, y - 90), fill=WHITE, width=6)
    d.line((x - w / 2 + 30, y, x - w / 2 + 30, y + 160), fill=BK, width=10); d.line((x + w / 2 - 30, y, x + w / 2 - 30, y + 160), fill=BK, width=10)
def paddle(d, x, y, s=1.0):
    d.ellipse((x - 40 * s, y - 50 * s, x + 40 * s, y + 30 * s), fill=(200, 30, 30), outline=BK, width=4); d.rectangle((x - 10 * s, y + 25 * s, x + 10 * s, y + 80 * s), fill=(150, 100, 50), outline=BK, width=3)
def pball(d, t, x0=300, x1=780, y=1300):
    p = (t * 1.6) % 2; p = p if p < 1 else 2 - p; x = x0 + (x1 - x0) * p; d.ellipse((x - 14, y - 14 - math.sin(p * math.pi) * 80, x + 14, y + 14 - math.sin(p * math.pi) * 80), fill=WHITE, outline=BK, width=3)
def trophy(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y - 90 * s), (x + 50 * s, y - 90 * s), (x + 30 * s, y), (x - 30 * s, y)], fill=(255, 200, 40), outline=BK)
    d.rectangle((x - 12 * s, y, x + 12 * s, y + 40 * s), fill=(255, 200, 40), outline=BK); d.rectangle((x - 40 * s, y + 40 * s, x + 40 * s, y + 62 * s), fill=(120, 80, 40), outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        table(d, 540, 1560, 760); d = BJ(img, 'bijt', 540, 0.56, fb=1880, mouth='smug'); paddle(d, 700, 1250, 1.2); label(d, "BIJAN ROBINSON: PING PONG", WHITE, 880, 72)
    elif k == 'tv':
        n = sum(t >= T(i) for i in (2, 3, 4)); d = BJ(img, 'bij', 330, 0.6, mouth='o' if n >= 2 else 'smile', eyes='wide' if n >= 2 else None)
        label(d, ["TUESDAY NIGHT IN ATLANTA", "PING PONG FROM SHANGHAI", "FORGOT TO BLINK", "UNTIL 3 IN THE MORNING"][n], WHITE, 880, 72)
    elif k == 'buy':
        n = sum(t >= T(i) for i in (6, 7)); table(d, 540, 1560, 560)
        if n >= 1: table(d, 540, 1380, 380)
        d = BJ(img, 'bij', 200 if n else 540, 0.54, fb=1880, mouth='laugh')
        label(d, ["HE BOUGHT A TABLE", "THEN A SECOND TABLE", "A PING PONG HALL"][n], WHITE, 880, 76)
    elif k == 'paddle':
        d = BJ(img, 'bij', 540, 0.64, mouth='smile', arm_up=True); paddle(d, 690, 1060, 0.7); label(d, "LIKE A COOKIE IN HIS HAND", WHITE, 880, 74)
    elif k == 'lose':
        n = int(t >= T(10)); table(d, 540, 1560, 760); d = BJ(img, 'bij', 220, 0.5, fb=1880, mouth='o'); d = P(img, 'eq' if n == 0 else 'chef', 860, 0.48, fb=1880, mouth='laugh'); pball(d, t, 330, 750)
        label(d, ["LOST TO THE EQUIPMENT GUY", "LOST TO THE TEAM CHEF"][n], WHITE, 880, 72)
    elif k == 'train':
        n = sum(t >= T(i) for i in (12, 13, 14)); x = 540 + (math.sin(t * 5) * 180 if n == 2 else 0); table(d, 540, 1560, 760)
        d = BJ(img, 'bijt', x, 0.54, fb=1880, mouth='flat', eyes='angry' if n else None); pball(d, t)
        if n == 1: counter(d, "5 HOURS A DAY", (255, 220, 60), 900)
        else: label(d, ["SO HE TRAINED", "", "JUKING AROUND THE TABLE", "SERVES AT MIDNIGHT"][n], WHITE, 880, 74)
    elif k == 'coach':
        n = int(t >= T(16)); d = P(img, 'co', 330, 0.56, mouth='o'); d = BJ(img, 'bijt', 790, 0.58, mouth='smile' if n else 'flat')
        if n == 0: bubble(d, 330, 990, 460, 100, "WHERE YOU BEEN?", 50)
        else: bubble(d, 790, 990, 520, 100, "I FOUND MY PURPOSE", 46)
    elif k == 'china':
        n = int(t >= T(18)); table(d, 540, 1560, 760); d = BJ(img, 'bijt', 540, 0.56, fb=1880, mouth='smile')
        label(d, ["THE NATIONAL TOURNAMENT", "THE ARENA WENT SILENT"][n], WHITE, 880, 74)
    elif k == 'wins':
        n = sum(t >= T(i) for i in (20, 21)); table(d, 540, 1560, 760); d = BJ(img, 'bijt', 240, 0.5, fb=1880, mouth='laugh', arm_up=n == 2); d = P(img, 'op', 840, 0.48, fb=1880, mouth='o', eyes='wide'); pball(d, t)
        if n < 2: counter(d, ["WIN #1", "WIN #2"][n], (120, 230, 120), 900)
        else: label(d, "CHAMPION", WHITE, 880, 90)
    elif k == 'titles':
        n = sum(t >= T(i) for i in (23, 24)); d = BJ(img, 'bijt', 330, 0.6, mouth='laugh', arm_up=True)
        for i in range([2, 4, 12][n]): trophy(d, 620 + (i % 4) * 100, 1300 + (i // 4) * 170, 0.7)
        if n < 2: label(d, ["AGAIN", "AND AGAIN"][n], WHITE, 880, 90)
        else: counter(d, "12 STRAIGHT TITLES", (255, 200, 40), 900)
    elif k == 'endzone':
        for i in range(12): trophy(d, 120 + (i % 6) * 170, 1600 + (i // 6) * 150, 0.8)
        d = BJ(img, 'bij', 540, 0.5, fb=1600, mouth='smug'); label(d, "STORED IN THE END ZONE", WHITE, 880, 76)
    elif k == 'outro':
        d = BJ(img, 'bijt', 330, 0.58, mouth='smug'); vote2(d, "GREATEST PING PONG PLAYER?", "YES", "NO")
