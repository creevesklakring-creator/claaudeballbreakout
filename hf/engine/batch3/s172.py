T = lambda i: SENT[i][0]
exec(open('/home/claude/batch3/lak.py').read())
CHARS['zk'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
CHARS['sec'] = civ((120, 80, 56), hair=(20, 15, 10), style='bald', outfit='suit')
CHARS['op'] = player('', (100, 66, 46), (30, 100, 180), numcol=WHITE, stroke=BK, pants=(30, 100, 180), hair=(20, 15, 10), style='short', big=True)
CHARS['op']['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='WALKER THE GORILLA'), dict(k='zoo', t=T(1), title='THE L.A. ZOO'), dict(k='stare', t=T(4), title='THE SILVERBACK'),
 dict(k='fence', t=T(6), title='THE FENCE'), dict(k='duel', t=T(9), title='THE SHOWDOWN'), dict(k='life', t=T(14), title='LIFE IN THE TROOP'),
 dict(k='sec', t=T(17), title='CLOSING TIME'), dict(k='prac', t=T(21), title='PRACTICE'), dict(k='game', t=T(24), title='GORILLA BALL'),
 dict(k='rim', t=T(28), title='THE LOB'), dict(k='shop', t=T(30), title='THE GIFT SHOP'), dict(k='tv', t=T(31), title='WATCH PARTY'),
 dict(k='hon', t=T(33), title='MAKING IT OFFICIAL'), dict(k='xmas', t=T(35), title='BY CHRISTMAS'), dict(k='outro', t=T(36), title='YOU DECIDE')]
CT = court(LP, LG, name='LOS ANGELES'); LR = lockerroom(LP)
def ENC(fence=True):
    im = grad((140, 195, 240), (200, 230, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(90, 150, 70))
    for x in (120, 960): d.rectangle((x - 25, 1000, x + 25, 1460), fill=(100, 70, 40)); d.ellipse((x - 150, 850, x + 150, 1100), fill=(50, 120, 50))
    d.ellipse((650, 1380, 900, 1520), fill=(140, 135, 125), outline=BK, width=4)
    return im
EN = ENC()
BG = {s['k']: (EN if s['k'] in ('intro', 'zoo', 'stare', 'fence', 'duel', 'life', 'sec', 'hon') else LR if s['k'] in ('prac', 'tv') else CT) for s in SCENES}
def gorilla(d, x, fb, s=1.0, silver=True, beat=False, t=0, baby=False):
    s = s * (0.5 if baby else 1); G = (45, 45, 50); FC = (90, 80, 75)
    d.ellipse((x - 170 * s, fb - 420 * s, x + 170 * s, fb - 80 * s), fill=G)
    for sd in (-1, 1):
        ay = fb - 300 * s if not (beat and int(t * 6) % 2 == (sd > 0)) else fb - 330 * s
        d.rounded_rectangle((x + sd * 140 * s - 45 * s, ay, x + sd * 140 * s + 45 * s, fb), int(30 * s), fill=G)
    d.ellipse((x - 100 * s, fb - 560 * s, x + 100 * s, fb - 360 * s), fill=G); d.ellipse((x - 65 * s, fb - 500 * s, x + 65 * s, fb - 380 * s), fill=FC)
    for sd in (-1, 1): d.ellipse((x + sd * 30 * s - 10 * s, fb - 480 * s, x + sd * 30 * s + 10 * s, fb - 460 * s), fill=BK)
    d.line((x - 25 * s, fb - 410 * s, x + 25 * s, fb - 410 * s), fill=BK, width=max(2, int(5 * s)))
def fence(d, y=1500):
    d.line((0, y - 260, W, y - 260), fill=(100, 100, 100), width=10)
    for x in range(0, W, 70): d.line((x, y - 260, x, y + 40), fill=(110, 110, 110), width=6)
def leaves(d, x, fb, sc):
    hx, hy, S = sp(x, fb, sc, 450, 120)
    for i in range(5): d.ellipse((hx - 120 * S + i * 55 * S, hy - 30 * S + (i % 2) * 20 * S, hx - 80 * S + i * 55 * S, hy + 5 * S + (i % 2) * 20 * S), fill=(60, 150, 50), outline=BK)
def WK(img, x, sc=0.62, fb=None, lv=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'wk', x, sc, fb=fb, **kw)
    if lv: leaves(d, x, fb, sc)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        gorilla(d, 800, 1880, 0.9); d = WK(img, 320, 0.6, lv=True, mouth='yell', arm_up=True); label(d, "WALKER KESSLER, GORILLA", WHITE, 880, 78)
    elif k == 'zoo':
        fence(d); d = WK(img, 540, 0.6, mouth='smile')
        label(d, ["LAKERS OFF DAY", "NUMBER 14 GOES TO THE ZOO", "THE GORILLA EXHIBIT"][sum(t >= T(i) for i in (2, 3))], WHITE, 880, 72)
    elif k == 'stare':
        gorilla(d, 780, 1700, 0.75); fence(d); d = WK(img, 300, 0.6, mouth='flat'); label(d, "THE SILVERBACK STARES" if t < T(5) else "KESSLER STARES BACK", WHITE, 880, 78)
    elif k == 'fence':
        fence(d)
        if t < T(7): q = min(1, (t - T(6)) / 1.8); d = WK(img, 400, 0.55, fb=int(1880 - q * 300), mouth='smug', arm_up=True); label(d, "HE CLIMBED THE FENCE", WHITE, 880, 82)
        else:
            d = P(img, 'zk', 820, 0.48, fb=1900, mouth='yell', eyes='wide'); d = WK(img, 330, 0.55, fb=1700, mouth='smug'); label(d, "ZOOKEEPERS SCREAM" if t < T(8) else "HE DID NOT CARE", WHITE, 880, 80)
    elif k == 'duel':
        beatK = t >= T(11); gorilla(d, 820, 1880, 0.85, beat=T(10) <= t < T(11), t=t); x = 320
        if t < T(10): d = WK(img, x, 0.55, fb=1880, mouth='flat', angle=-25); label(d, "DOWN ON ALL FOURS", WHITE, 880, 84)
        else:
            d = WK(img, x, 0.6, mouth='yell', arm_up=beatK and int(t * 6) % 2 == 0)
            label(d, ["THE SILVERBACK BEATS HIS CHEST", "KESSLER BEATS HIS LOUDER", "THE SILVERBACK STEPS ASIDE", "KESSLER IS IN CHARGE"][sum(t >= T(i) for i in (11, 12, 13))], WHITE, 880, 64)
            if beatK and t < T(12): burst(d, 320, 1150, 1.0, "THUMP")
    elif k == 'life':
        if t < T(15): d = WK(img, 540, 0.6, lv=True, mouth='laugh'); [d.arc((640 + i * 70, 1700, 720 + i * 70, 1780), 200, 340, fill=(240, 210, 60), width=16) for i in range(3)]; label(d, "BANANAS OFF THE GROUND", WHITE, 880, 78)
        elif t < T(16): gorilla(d, 760, 1880, 1.0, baby=True); gorilla(d, 930, 1880, 1.0, baby=True); d = WK(img, 330, 0.58, lv=True, mouth='smile'); label(d, "GROOMING THE BABIES", WHITE, 880, 80)
        else: d.ellipse((140, 1640, 940, 1900), fill=(220, 190, 90), outline=(170, 140, 60), width=6); d = WK(img, 540, 0.5, fb=1840, lv=True, mouth='flat', eyes='closed' if False else None, angle=80); label(d, "SLEEPING IN THE HAY", WHITE, 880, 82)
    elif k == 'sec':
        if t < T(18): d = P(img, 'sec', 780, 0.56, mouth='yell'); d = WK(img, 330, 0.58, lv=True, mouth='o', angle=-10); label(d, "SECURITY PULLS HIM OUT", WHITE, 880, 76)
        else: fence(d); d = WK(img, 540, 0.55, fb=1650, lv=True, mouth='smug', arm_up=True); label(d, ["THE NEXT DAY: BACK IN", "AND THE NEXT DAY", "AND THE NEXT DAY"][sum(t >= T(i) for i in (19, 20))], WHITE, 880, 78)
    elif k == 'prac':
        if t < T(22): d = WK(img, 540, 0.62, lv=True, mouth='flat'); label(d, "LEAVES IN HIS HAIR", WHITE, 880, 84)
        else:
            d = P(img, 'jj', 780, 0.56, mouth='yell' if t < T(23) else 'o', eyes='wide' if t >= T(23) else None); d = WK(img, 320, 0.6, lv=True, mouth='o' if t >= T(23) else 'flat')
            if t < T(23): bubble(d, 780, 1000, 400, 100, "WHERE HAVE\nYOU BEEN?", 44)
            else: bubble(d, 320, 1000, 300, 90, "OOH OOH.", 50)
    elif k == 'game':
        if t < T(25): d = WK(img, 540, 0.62, lv=True, mouth='yell', arm_up=True); label(d, "PLAYING LIKE A GORILLA", WHITE, 880, 80)
        elif t < T(26): d = P(img, 'op', 800, 0.56, mouth='o', eyes='wide'); d = WK(img, 330, 0.62, mouth='yell', arm_up=int(t * 6) % 2 == 0); burst(d, 560, 1150, 1.1, "BLOCK"); label(d, "CHEST BEAT AFTER EVERY BLOCK", WHITE, 880, 64)
        elif t < T(27): d = WK(img, 540, 0.56, fb=1880, mouth='smug', angle=-30); label(d, "WALKING ON HIS KNUCKLES", WHITE, 880, 80)
        else: d = WK(img, 540, 0.62, mouth='smug', angle=15); d.ellipse((620, 1800, 720, 1900), fill=(230, 120, 40), outline=BK, width=4); label(d, "REBOUNDS WITH HIS FEET", WHITE, 880, 80)
    elif k == 'rim':
        d.rectangle((380, 880, 700, 1080), fill=WHITE, outline=BK, width=8); d.line((540, 1080, 540, 1120), fill=BK, width=8); d.ellipse((440, 1110, 640, 1150), outline=(240, 90, 30), width=12)
        if t < T(29): d = WK(img, 500, 0.56, fb=1560, mouth='yell', arm_up=True); label(d, "HUNG ON THE RIM FOR 45 SECONDS", WHITE, 880, 62); counter(d, "%d SECONDS" % min(45, int((t - T(28)) * 11)), LG, 1500) if False else None
        else: d = P(img, 'op', 540, 0.6, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.6, t); label(d, "OPPOSING CENTERS: TERRIFIED", WHITE, 880, 66)
    elif k == 'shop':
        d.rectangle((140, 1100, 940, 1650), fill=(200, 170, 120), outline=BK, width=6); text(d, (540, 1160), "ZOO GIFT SHOP", F(FA, 50), fill=BK, stroke=0)
        for i in range(3): d.polygon([(260 + i * 260, 1260), (380 + i * 260, 1260), (400 + i * 260, 1520), (240 + i * 260, 1520)], fill=LP, outline=BK); text(d, (320 + i * 260, 1400), "14", F(FA, 60), fill=LG, stroke=3)
        label(d, "KESSLER JERSEYS AT THE ZOO", WHITE, 880, 72)
    elif k == 'tv':
        d.rectangle((300, 1000, 780, 1300), fill=BK); d.rectangle((320, 1020, 760, 1280), fill=LP); text(d, (540, 1150), "LAKERS", F(FA, 60), fill=LG, stroke=0)
        for i, x in enumerate((240, 540, 840)): gorilla(d, x, 1880, 0.6, silver=i == 1, beat=t >= T(32), t=t + i)
        label(d, "THE GORILLAS WATCH LAKERS GAMES" if t < T(32) else "EVERY BLOCK: THE TROOP GOES CRAZY", WHITE, 880, 60)
    elif k == 'hon':
        gorilla(d, 820, 1880, 0.8); d = WK(img, 330, 0.6, lv=True, mouth='laugh', arm_up=True)
        if t >= T(34): label(d, "HONORARY MEMBER OF THE TROOP", LG, 880, 66)
        else: label(d, "THE ZOO MAKES IT OFFICIAL", WHITE, 880, 76)
    elif k == 'xmas':
        if t < T(35) + 3.5: d = WK(img, 540, 0.62, lv=True, mouth='yell', arm_up=True); counter(d, "LEAGUE LEADER IN BLOCKS", LG, 900)
        else: board(d, [("NIGHTS IN A REAL BED:", WHITE), ("0 THIS MONTH", (255, 90, 90))], 1000)
    elif k == 'outro':
        gorilla(d, 820, 1880, 0.7); d = WK(img, 330, 0.6, lv=True, mouth='smug'); vote2(d, "SHOULD THE LAKERS SIGN THE SILVERBACK?", "YES", "NO")
