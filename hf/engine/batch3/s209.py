T = lambda i: SENT[i][0]
RD = (227, 24, 55); GD = (255, 184, 28); BK = (20, 20, 20); PM = (196, 146, 108); PH = (40, 28, 18); DG = (226, 170, 80); OR = (251, 79, 20); NV = (12, 34, 82)
CHARS['pm'] = player('15', PM, RD, numcol=WHITE, stroke=GD, pants=WHITE, hair=PH, style='short', beard='stubble', trim=GD)
CHARS['ol'] = player('62', (226, 186, 158), RD, numcol=WHITE, stroke=GD, pants=WHITE, hair=(80, 56, 36), beard='full', big=True, trim=GD)
CHARS['ol2'] = player('71', (110, 74, 52), RD, numcol=WHITE, stroke=GD, pants=WHITE, hair=PH, beard='full', big=True, trim=GD)
CHARS['hc'] = coach((232, 190, 165), RD, hair=(225, 225, 225), style='balding', beard='full')
CHARS['df'] = player('54', (120, 80, 58), (60, 60, 70), numcol=WHITE, stroke=BK, pants=(60, 60, 70), hair=PH, beard='stubble')
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=OR, pants=NV, trim=NV)
SCENES = [dict(k='intro', t=0.0, title='SQUEAKY AUDIBLES'), dict(k='wake', t=T(1), title='TUESDAY MORNING'), dict(k='high', t=T(4), title='THURSDAY'), dict(k='prac', t=T(5), title='PRACTICE'),
 dict(k='fix', t=T(7), title='THE PLAN'), dict(k='bis', t=T(8), title='THE TRANSLATOR'), dict(k='snap', t=T(10), title='THE SYSTEM'), dict(k='film', t=T(14), title='THE DEFENSE'),
 dict(k='road', t=T(17), title='ROAD GAMES'), dict(k='bark', t=T(21), title='EVERYBODY BARKS'), dict(k='win', t=T(24), title='UNSTOPPABLE'), dict(k='outro', t=T(27), title='YOU DECIDE')]
ST = stadium(RD, GD); DS = stadium(OR, NV); LR = lockerroom(RD); OF = office_bg(); TV = grad((40, 44, 60), (20, 22, 30))
BG = {s['k']: (LR if s['k'] == 'wake' else OF if s['k'] in ('fix', 'high') else TV if s['k'] == 'film' else DS if s['k'] == 'road' else ST) for s in SCENES}
def dog(d, x, y, s=1.0, t=0, bark=False, run=False):
    b = 6 * math.sin(t * 14) if run else 0
    d.ellipse((x - 150 * s, y - 80 * s + b, x + 120 * s, y + 40 * s + b), fill=DG, outline=BK, width=max(2, int(6 * s)))
    for lx in (-110, -60, 50, 90): d.rounded_rectangle((x + lx * s, y + 10 * s, x + (lx + 30) * s, y + 120 * s), int(10 * s), fill=DG, outline=BK, width=max(2, int(5 * s)))
    d.line((x - 145 * s, y - 40 * s + b, x - 220 * s, y - 110 * s + 20 * math.sin(t * 10)), fill=DG, width=max(4, int(22 * s)))
    d.ellipse((x + 70 * s, y - 190 * s + b, x + 230 * s, y - 50 * s + b), fill=DG, outline=BK, width=max(2, int(6 * s)))
    d.ellipse((x + 190 * s, y - 120 * s + b, x + 270 * s, y - 60 * s + b), fill=DG, outline=BK, width=max(2, int(5 * s))); d.ellipse((x + 245 * s, y - 112 * s + b, x + 272 * s, y - 88 * s + b), fill=BK)
    d.ellipse((x + 70 * s, y - 170 * s + b, x + 125 * s, y - 70 * s + b), fill=(190, 130, 60), outline=BK, width=max(2, int(4 * s))); d.ellipse((x + 160 * s, y - 155 * s + b, x + 185 * s, y - 130 * s + b), fill=BK)
    if bark: d.pieslice((x + 190 * s, y - 85 * s + b, x + 260 * s, y - 25 * s + b), 0, 180, fill=(200, 60, 70), outline=BK, width=3)
def wave(d, x, y, t, w=300, col=(120, 220, 255)):
    pts = [(x + i * 6, y + 40 * math.sin(i * 0.9 + t * 30) * (1 if i % 2 else -1)) for i in range(w // 6)]; d.line(pts, fill=col, width=7)
def PMH(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'pm', x, sc, fb=fb, **kw); curly_top(d, x, fb, sc, PH, n=12, rows=2); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = PMH(img, 330, 0.6, mouth='o', eyes='wide'); a, b, S = sp(330, FB, .6, 655, 400); wave(d, a + 20, b, t, 280); dog(d, 720, 1700, .8, t, bark=True); label(d, "PATRICK MAHOMES" if t < 2.2 else "ONLY DOGS CAN HEAR HIM", WHITE, 880, 82)
    elif k == 'wake':
        n = sum(t >= T(i) for i in (2, 3)); d = PMH(img, 330, 0.58, mouth='o' if n else 'smile', eyes='sleep' if n == 0 else 'wide')
        if n >= 1: bubble(d, 540, 1000, 420, 90, "good morning...?", 48)
        dog(d, 760, 1720, .75, t, bark=n == 2, run=n == 2); label(d, ["TUESDAY", "NOBODY HEARD IT", "THE DOG WENT CRAZY"][n], WHITE, 1130, 84)
    elif k == 'high':
        d.rounded_rectangle((640, 1000, 800, 1780), 30, fill=WHITE, outline=BK, width=8); lv = min(1.0, u / 2.5); d.rounded_rectangle((660, 1760 - 740 * lv, 780, 1760), 20, fill=RD)
        text(d, (720, 990), "PITCH", F(FA, 60), fill=BK, stroke=0)
        if lv >= 1: burst(d, 760, 960, .8, "OFF THE CHART")
        d = PMH(img, 300, 0.56, mouth='o', eyes='wide'); label(d, "OFF THE HUMAN SCALE", WHITE, 880, 82)
    elif k == 'prac':
        n = int(t >= T(6)); d = PMH(img, 250, 0.5, mouth='yell', arm_up=True); P(img, 'ol', 600, 0.48, mouth='flat', eyes='side_l'); P(img, 'ol2', 880, 0.48, mouth='flat', eyes='side_l'); d = ImageDraw.Draw(img)
        a, b, S = sp(250, FB, .5, 655, 400); wave(d, a + 10, b, t, 80)
        if n: [dog(d, 150 + i * 300, 1180 + (i % 2) * 40, .45, t + i, bark=True) for i in range(3)]
        label(d, ["HE YELLED THE PLAY", "EVERY DOG STARTED HOWLING"][n], WHITE, 880, 82)
    elif k == 'fix': d = P(img, 'hc', 360, 0.6, mouth='flat', eyes='side_r'); bubble(d, 560, 1010, 520, 100, "DO SOMETHING. FAST.", 52); label(d, "THE CHIEFS HAD A PROBLEM", WHITE, 880, 80)
    elif k == 'bis':
        n = int(t >= T(9)); dog(d, 520, 1650, 1.5, t, bark=False); d.rounded_rectangle((330, 1560, 650, 1610), 14, fill=RD, outline=BK, width=4); text(d, (490, 1585), "STAFF", F(FA, 40), fill=WHITE, stroke=0)
        label(d, ["THEY HIRED A TRANSLATOR", "BISCUIT"][n], WHITE, 880, 96 if n else 80)
    elif k == 'snap':
        n = sum(t >= T(i) for i in (11, 12, 13)); P(img, 'ol', 560, 0.42, fb=1750, mouth='flat'); d = PMH(img, 260, 0.46, mouth='o'); dog(d, 800, 1760, .7, t, bark=n > 0)
        if n: text(d, (540, 1150), ["", "WOOF", "WOOF WOOF", "WOOF WOOF WOOF"][n], F(FA, 90), fill=GD)
        label(d, ["BISCUIT BARKS THE PLAY", "1 BARK = RUN", "2 BARKS = PASS", "3 BARKS = GO DEEP"][n], WHITE, 880, 88)
    elif k == 'film':
        n = sum(t >= T(i) for i in (15, 16)); tvframe(d, live=False); d = P(img, 'df', 540, 0.58, mouth='o', eyes='wide')
        if n: text(d, (540, 1050), "WOOF? WOOF?", F(FA, 90), fill=GD)
        label(d, ["DEFENSES WERE LOST", "HOURS OF FILM", "ALL BARKING"][n], WHITE, 1180 if n else 880, 80)
    elif k == 'road':
        n = sum(t >= T(i) for i in (18, 19, 20)); d = P(img, 'fan', 300 if n < 2 else 220, 0.52, mouth='smug', arm_up=n >= 1)
        if n >= 1: a, b, S = sp(300, FB, .52, 690, 120); d.rounded_rectangle((a - 10, b - 20, a + 90, b + 10), 8, fill=(200, 200, 210), outline=BK, width=4); [d.arc((a + 70 + r, b - 30 - r, a + 130 + r * 2, b + 20 + r), -60, 60, fill=WHITE, width=6) for r in (0, 30)]
        dog(d, 780 - (u * 60 if n >= 2 else 0), 1700, .7, t, run=n >= 2)
        if n == 3: d.polygon([(700, 1100), (860, 1140), (760, 1260)], fill=(250, 220, 40), outline=BK); burst(d, 640, 1300, .9, "DELAY OF GAME")
        label(d, ["DENVER", "A DOG WHISTLE", "BISCUIT IS GONE", "FLAG"][n], WHITE, 880, 90)
    elif k == 'bark':
        n = sum(t >= T(i) for i in (22, 23))
        if n < 1: d = P(img, 'hc', 380, 0.6, mouth='yell'); bubble(d, 620, 1010, 300, 100, "WOOF!", 64)
        else: P(img, 'ol', 300, 0.5, mouth='yell'); d = P(img, 'ol2', 780, 0.5, mouth='yell'); text(d, (540, 1060), "WOOF WOOF WOOF", F(FA, 100), fill=GD)
        if n == 2: [dog(d, 160 + i * 380, 1240, .35, t + i, bark=True) for i in range(3)]
        label(d, ["THE COACHES BARK", "THE LINE BARKS", "A DOG PARK"][n], WHITE, 880, 88)
    elif k == 'win':
        n = sum(t >= T(i) for i in (25, 26)); scoreboard(d, ["UNSTOPPABLE", "CAN'T STOP IT", "4 TOUCHDOWNS"][n], "CHIEFS OFFENSE"); d = PMH(img, 300, 0.52, mouth='smile')
        dog(d, 790, 1740, .65, t, bark=True)
        if n == 2: ball(img, 870, 1530, .5); d = ImageDraw.Draw(img); label(d, "GAME BALL: BISCUIT", WHITE, 880, 82)
    elif k == 'outro': d = PMH(img, 330, 0.54, mouth='smug'); dog(d, 780, 1740, .65, t); vote2(d, "LET BISCUIT CALL PLAYS?", "YES", "NO")
