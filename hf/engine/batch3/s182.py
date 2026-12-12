T = lambda i: SENT[i][0]
GB = (30, 65, 160); GR = (200, 30, 50); BK = (20, 20, 20); MS = (240, 205, 180); MH = (120, 80, 45)
CHARS['jj'] = player('18', MS, GB, numcol=WHITE, stroke=GR, pants=(220, 220, 225), hair=MH, style='swoop', beard='stubble', big=True)
CHARS['ctr'] = player('', (110, 72, 50), GB, numcol=WHITE, stroke=GR, pants=(220, 220, 225), hair=(20, 15, 10), style='short', beard='full', big=True)
CHARS['harb'] = coach((235, 200, 180), GB, hair=(175, 175, 175), style='short', beard='none')
CHARS['lik'] = player('', (130, 85, 60), GB, numcol=WHITE, stroke=GR, pants=(220, 220, 225), hair=(25, 18, 12), style='short', beard='full')
CHARS['sing'] = player('', (105, 68, 48), GB, numcol=WHITE, stroke=GR, pants=(220, 220, 225), hair=(20, 15, 10), style='short', beard='full')
CHARS['eq'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='polo')
CHARS['lo'] = civ((225, 190, 165), hair=(110, 110, 110), style='balding', outfit='suit')
CHARS['df'] = player('', (200, 160, 130), (0, 120, 110), numcol=WHITE, stroke=BK, pants=WHITE, hair=(60, 40, 25), style='short', big=True)
CHARS['fan'] = civ((200, 150, 115), hair=(40, 30, 20), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE CHEEK CLAMP'), dict(k='prac', t=T(1), title='GIANTS PRACTICE'), dict(k='stuck', t=T(3), title='STUCK'),
 dict(k='froze', t=T(8), title='EVERYBODY FROZE'), dict(k='td', t=T(10), title='ISAIAH LIKELY'), dict(k='again', t=T(12), title='RUN IT BACK'),
 dict(k='grip', t=T(16), title='THE GRIP'), dict(k='official', t=T(20), title='IT IS OFFICIAL'), dict(k='fans', t=T(23), title='THWACK'),
 dict(k='def', t=T(27), title='WHERE IS THE BALL'), dict(k='warm', t=T(29), title='DEVIN SINGLETARY'), dict(k='eq', t=T(31), title='LAUNDRY'),
 dict(k='office', t=T(32), title='THE LEAGUE OFFICE'), dict(k='win', t=T(35), title='GIANTS KEEP WINNING'), dict(k='outro', t=T(36), title='YOU DECIDE')]
ST = stadium(GB, GR); LR = lockerroom(GB); OF = office_bg()
BG = {s['k']: (LR if s['k'] == 'eq' else OF if s['k'] == 'office' else ST) for s in SCENES}
def BACK(img, x, sc=0.62, t=0, held=True, shake=False):
    d = backview(img, 'jj', x, FB, sc, t=t, shake=shake)
    if held:
        bx, by, S = sp(x, FB, sc, 450, 935); ball(img, bx, by, sc * 1.1, ang=90); d = ImageDraw.Draw(img)
        for sx in (-1, 1): d.arc((bx + sx * 40 * S - 50 * S, by - 60 * S, bx + sx * 40 * S + 50 * S, by + 60 * S), 60 if sx < 0 else 240, 120 if sx < 0 else 300, fill=BK, width=max(2, int(5 * S)))
    return d
def thwack(d, x, y, t, s=1.0):
    if int(t * 3) % 2 == 0: burst(d, x, y, s, "THWACK")
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BACK(img, 540, 0.64, t=t); label(d, "J.J. MCCARTHY'S NEW GRIP", WHITE, 880, 74)
    elif k == 'prac':
        n = int(t >= T(2)); d = P(img, 'ctr', 300, 0.55, mouth='flat'); d = P(img, 'jj', 780, 0.58, mouth='smile' if n == 0 else 'o', eyes='wide' if n else None)
        if n: ball(img, 560, 1500, 0.9); d = ImageDraw.Draw(img)
        label(d, ["GIANTS PRACTICE", "THE SNAP... HE MISSED"][n], WHITE, 880, 78)
    elif k == 'stuck':
        n = sum(t >= T(i) for i in (4, 5, 6, 7)); d = BACK(img, 540, 0.64, t=t, shake=n == 4)
        label(d, ["THE BALL GOT STUCK", "RIGHT THERE", "BETWEEN THE CHEEKS", "PANTS ON", "CLAMPED TIGHT"][n], WHITE, 880, 80)
    elif k == 'froze':
        n = int(t >= T(9)); d = P(img, 'harb', 330, 0.6, mouth='yell' if n else 'o', eyes='wide')
        if n: d.ellipse((470, 1180, 530, 1220), fill=(200, 200, 205), outline=BK, width=4); burst(d, 560, 1120, 0.7, "CRACK")
        d = P(img, 'ctr', 800, 0.56, mouth='o', eyes='wide')
        label(d, ["EVERYBODY FROZE", "JOHN HARBAUGH'S WHISTLE CRACKED"][n], WHITE, 880, 70)
    elif k == 'td':
        n = int(t >= T(11)); d = P(img, 'jj', 330, 0.58, mouth='smug', arm_up=True); d = P(img, 'lik', 790, 0.56, mouth='laugh' if n else 'o', arm_up=n == 1); curly_top(d, 790, FB, 0.56, col=(25, 18, 12), n=16, rows=3)
        if not n: ball(img, 560 + (t - T(10)) * 40, 1150, 0.8, ang=-20); d = ImageDraw.Draw(img); label(d, "A PERFECT SPIRAL", WHITE, 880, 80)
        else: counter(d, "TOUCHDOWN", (255, 220, 60), 900)
    elif k == 'again':
        n = sum(t >= T(i) for i in (13, 14, 15))
        if n <= 1: d = BACK(img, 540, 0.62, t=t, held=n == 1)
        else: d = P(img, 'jj', 540, 0.62, mouth='smug', arm_up=True)
        if n == 1: thwack(d, 820, 1400, t, 0.8)
        label(d, ["RUN IT AGAIN", "CLAMP", "SPIRAL", "TOUCHDOWN"][n], WHITE, 880, 84)
    elif k == 'grip':
        n = sum(t >= T(i) for i in (17, 18, 19)); d = BACK(img, 540, 0.62, t=t)
        if n == 0: label(d, "A GRIP LIKE A VISE", WHITE, 880, 80)
        else: counter(d, ["NO FUMBLES", "NO BOBBLES", "EVER"][n - 1], (120, 230, 120), 900)
    elif k == 'official':
        n = sum(t >= T(i) for i in (21, 22)); d = P(img, 'harb', 300, 0.56, mouth='smile' if n == 0 else 'yell', arm_up=n == 1)
        if n < 2: d.rectangle((560, 1180, 960, 1560), fill=WHITE, outline=BK, width=6); text(d, (760, 1300), "NEW SNAP:", F(FA, 44), fill=GB, stroke=0); text(d, (760, 1400), "THE CHEEK", F(FA, 52), fill=GR, stroke=0); text(d, (760, 1470), "CLAMP", F(FA, 52), fill=GR, stroke=0)
        else: d = P(img, 'ctr', 760, 0.56, mouth='flat', angle=12)
        label(d, ["THE COACHES MAKE IT OFFICIAL", "THE CHEEK CLAMP", "BEND, AIM, FIRE IT BACK"][n], WHITE, 880, 70)
    elif k == 'fans':
        n = sum(t >= T(i) for i in (24, 25, 26)); d = BACK(img, 300, 0.5, t=t)
        for i in range(3): d = P(img, 'fan', 640 + i * 150, 0.42, fb=1880, mouth='laugh', arm_up=(n >= 1 and int(t * 4 + i) % 2 == 0))
        if n in (0, 2): thwack(d, 300, 1300, t, 0.8)
        label(d, ["HEARD FROM THE UPPER DECK", "FANS CLAP ALONG", "THWACK", "CLAP CLAP"][n], WHITE, 880, 76)
    elif k == 'def':
        n = int(t >= T(28)); d = P(img, 'df', 330, 0.56, mouth='o', eyes='wide'); d = BACK(img, 780, 0.56, t=t, held=n == 1)
        if n: ball(img, 780, 1120 - (t - T(28)) * 120, 0.8, ang=-30); d = ImageDraw.Draw(img)
        label(d, ["WHERE IS THE BALL?", "IT VANISHES, THEN FLIES OUT"][n], WHITE, 880, 74)
    elif k == 'warm':
        n = int(t >= T(30)); d = P(img, 'sing', 540, 0.6, mouth='o' if n == 0 else 'flat', eyes='wide'); ball(img, 760, 1420, 0.9); d = ImageDraw.Draw(img); heat(d, 760, 1640, 0.4, t)
        label(d, ["HANDOFFS STILL WARM", "NOBODY TALKS ABOUT IT"][n], WHITE, 880, 78)
    elif k == 'eq':
        d = P(img, 'eq', 330, 0.56, mouth='flat'); d.rounded_rectangle((600, 1450, 980, 1700), 30, fill=(150, 190, 230), outline=BK, width=6)
        for i in range(3): ball(img, 680 + i * 110, 1520, 0.6); 
        d = ImageDraw.Draw(img)
        for i in range(8): x = 640 + (i * 53) % 320; y = 1460 - ((t * 120 + i * 40) % 160); d.ellipse((x, y, x + 26, y + 26), outline=WHITE, width=3)
        label(d, "WASH AFTER EVERY SERIES", WHITE, 880, 74)
    elif k == 'office':
        n = sum(t >= T(i) for i in (33, 34)); d = P(img, 'lo', 330, 0.58, mouth='o' if n < 2 else 'flat', eyes='wide' if n < 2 else None)
        d.rectangle((580, 1200, 980, 1480), fill=(30, 30, 35), outline=BK, width=8); BACK(img, 780, 0.22, t=t); d = ImageDraw.Draw(img)
        if n == 0: label(d, "THE LEAGUE OFFICE CALLS", WHITE, 880, 74)
        elif n == 1: counter(d, "3 DAYS OF TAPE", (255, 220, 60), 900)
        else: bubble(d, 330, 990, 560, 100, "NOTHING IN THE RULES", 44)
    elif k == 'win':
        d = P(img, 'jj', 330, 0.58, mouth='laugh', arm_up=True); d = P(img, 'harb', 780, 0.56, mouth='laugh', arm_up=True); label(d, "THE GIANTS KEEP WINNING", WHITE, 880, 76)
    elif k == 'outro':
        d = BACK(img, 330, 0.56, t=t); vote2(d, "BEST GRIP IN FOOTBALL?", "YES", "NO")
