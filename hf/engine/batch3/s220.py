T = lambda i: SENT[i][0]
BR = (213, 10, 10); PW = (52, 48, 43); OR = (255, 121, 0); BK = (20, 20, 20); SKW = (236, 200, 176); PO = (110, 70, 35); POD = (60, 35, 15)
CHARS['bk'] = player('6', SKW, BR, numcol=WHITE, stroke=PW, pants=PW, hair=(100, 70, 45), style='short', beard='full', trim=PW)
CHARS['pt'] = player('19', (226, 190, 160), BR, numcol=WHITE, stroke=PW, pants=PW, hair=(150, 110, 60), style='short', trim=PW)
CHARS['co'] = coach((140, 96, 70), (60, 60, 70), hair=(30, 22, 16), style='short', beard='stubble', pants=(40, 40, 50))
CHARS['f1'] = civ((232, 196, 170), hair=(90, 60, 36), style='short', outfit='shirt'); CHARS['f1']['shirt'] = BR
CHARS['f2'] = civ((130, 88, 62), hair=(24, 17, 12), style='short', beard='full', outfit='shirt'); CHARS['f2']['shirt'] = PW
CHARS['df'] = player('24', (110, 72, 50), (0, 50, 110), numcol=WHITE, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), trim=WHITE)
SCENES = [dict(k='intro', t=0.0, title='THE PUNT'), dict(k='loss', t=T(1), title='A BAD LOSS'), dict(k='int', t=T(4), title='THE INTERCEPTION'),
 dict(k='kick', t=T(5), title='THE LAUNCH'), dict(k='crowd', t=T(7), title='SILENCE'), dict(k='tried', t=T(9), title='THE BUCS TRY'),
 dict(k='gear', t=T(14), title='FAN GEAR'), dict(k='punter', t=T(18), title='JEALOUS PUNTER'), dict(k='film', t=T(19), title='FILM STUDY'),
 dict(k='def', t=T(23), title='SCARED DEFENSES'), dict(k='letter', t=T(25), title='THE LETTER'), dict(k='seats', t=T(27), title='NOSEBLEEDS'),
 dict(k='outro', t=T(29), title='YOU DECIDE')]
ST = stadium(BR, PW); LR = lockerroom(BR); OF = office_bg()
BG = {s['k']: (LR if s['k'] in ('loss', 'film') else OF if s['k'] in ('tried', 'letter') else ST) for s in SCENES}
def turdball(d, x, y, r=34, ang=0):
    d.ellipse((x - r * 1.3, y - r, x + r * 1.3, y + r), fill=PO, outline=POD, width=4)
    d.arc((x - r * 0.9, y - r * 0.6, x + r * 0.9, y + r * 0.6), 200 + ang, 330 + ang, fill=POD, width=4)
def stink(d, x, y, t, col=(140, 180, 70)):
    for i in range(3):
        xo = x + (i - 1) * 40; ph = t * 4 + i
        pts = [(xo + math.sin(ph + j * 0.9) * 14, y - j * 18) for j in range(6)]; d.line(pts, fill=col, width=6)
def arcfly(d, x0, y0, x1, y1, f, arc=420):
    f = max(0, min(1, f)); turdball(d, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - arc * 4 * f * (1 - f), 30, ang=int(f * 300))
def deck(d):
    d.rectangle((0, 300, 1080, 700), fill=(70, 72, 86))
    for r in range(6):
        for c in range(14): d.ellipse((20 + c * 76, 330 + r * 60, 60 + c * 76, 370 + r * 60), fill=[(230, 200, 170), (130, 88, 62), (180, 130, 95)][(r + c) % 3])
def umbrella(d, x, y, col):
    d.pieslice((x - 90, y - 70, x + 90, y + 70), 180, 360, fill=col, outline=BK, width=5); d.line((x, y, x, y + 110), fill=BK, width=6)
def net(d, x, y):
    d.ellipse((x - 70, y - 50, x + 70, y + 50), outline=(230, 230, 230), width=6)
    for i in range(-3, 4): d.line((x + i * 18, y - 45, x + i * 12, y + 90), fill=(200, 200, 200), width=3)
    d.line((x, y + 50, x, y + 170), fill=(120, 90, 50), width=8)
def mitt(d, x, y):
    d.ellipse((x - 60, y - 70, x + 60, y + 70), fill=(160, 100, 50), outline=BK, width=5); d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=(120, 70, 35))
def poncho(d, x, y, col=(250, 220, 60)):
    d.polygon([(x, y - 120), (x - 140, y + 160), (x + 140, y + 160)], fill=col, outline=BK)
def letter(d, x, y):
    d.rectangle((x - 170, y - 220, x + 170, y + 220), fill=(250, 248, 240), outline=BK, width=6)
    text(d, (x, y - 170), "NFL", F(FA, 60), fill=(0, 50, 110), stroke=0); text(d, (x, y - 100), "WARNING", F(FA, 44), fill=BR, stroke=0)
    for i in range(5): d.line((x - 130, y - 40 + i * 40, x + 130, y - 40 + i * 40), fill=(150, 150, 150), width=5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'bk', 540, 0.62, mouth='yell' if t > 2 else 'flat', eyes='angry'); label(d, "BAKER MAYFIELD" if t < 2.5 else "ANGRY BAKER", WHITE, 880, 92)
        if t > 2.5: arcfly(d, 600, 1500, 1000, 400, (t - 2.5) / 1.6)
    elif k == 'loss':
        n = sum(t >= T(i) for i in (2, 3)); d = P(img, 'bk', 540, 0.6, mouth=['flat', 'flat', 'smile'][n], eyes=['angry', 'angry', None][n])
        label(d, ["A BAD LOSS", "INTO THE LOCKER ROOM", "BACK OUT SMILING"][n], WHITE, 880, 88)
        if n == 2: label(d, "NOBODY KNEW WHY", (255, 220, 60), 1000, 60)
    elif k == 'int':
        P(img, 'bk', 300, 0.54, mouth='o', eyes='wide'); d = P(img, 'df', 800, 0.54, mouth='yell', arm_up=True)
        ball(img, sp(800, FB, .54, 780, 120)[0], sp(800, FB, .54, 780, 120)[1], 0.5); d = ImageDraw.Draw(img); label(d, "INTERCEPTION", WHITE, 880, 96)
    elif k == 'kick':
        n = int(t >= T(6)); d = P(img, 'bk', 380, 0.58, mouth='yell', arm_up=True)
        if n: arcfly(d, 470, 1600, 1000, 300, (t - T(6)) / 1.5, arc=500); burst(d, 520, 1640, 0.9, "BOOM")
        label(d, ["HE DROPS BACK LIKE A PUNTER", "FORTY YARDS INTO THE UPPER DECK"][n], WHITE, 880, 74)
    elif k == 'crowd':
        n = int(t >= T(8)); deck(d); P(img, 'f1', 540, 0.56, mouth='o' if not n else 'yell', arm_up=n == 1)
        d = ImageDraw.Draw(img)
        if n: turdball(d, sp(540, FB, .56, 760, 700)[0], sp(540, FB, .56, 760, 700)[1] - 40, 34); stink(d, 640, 960, t)
        label(d, ["THE CROWD WENT SILENT", "ROW 30: I CAUGHT IT"][n], WHITE, 1000 if True else 880, 84)
    elif k == 'tried':
        n = sum(t >= T(i) for i in (10, 11, 12, 13)); P(img, 'bk', 330, 0.56, mouth='smug'); d = P(img, 'co', 790, 0.56, mouth='yell' if n < 4 else 'o', eyes='wide' if n == 4 else None)
        if n == 2: d.rounded_rectangle((640, 1200, 940, 1700), 12, fill=(240, 240, 245), outline=BK, width=8); text(d, (790, 1290), "LOCKED", F(FA, 56), fill=BR, stroke=0)
        if n == 3: scoreboard(d, "POOP WATCH", "", y=1120)
        label(d, ["THE BUCS TRIED EVERYTHING", "NO MORE SNACKS", "LOCKED BATHROOMS", "A COACH ON POOP WATCH", "NOTHING WORKED"][n], WHITE, 880, 80)
    elif k == 'gear':
        n = sum(t >= T(i) for i in (15, 16, 17)); deck(d); P(img, 'f1', 320, 0.54, mouth='o'); P(img, 'f2', 760, 0.54, mouth='o'); d = ImageDraw.Draw(img)
        if n == 1: umbrella(d, 320, 1040, (60, 120, 220)); umbrella(d, 760, 1040, (240, 200, 40))
        if n == 2: net(d, 320, 1060); net(d, 760, 1060)
        if n == 3: mitt(d, 420, 1300); mitt(d, 860, 1300)
        arcfly(d, 100, 900, 980, 1200, (u % 1.4) / 1.4, arc=200)
        label(d, ["EVERY TURNOVER: ANOTHER LAUNCH", "UMBRELLAS", "THEN NETS", "THEN CATCHER'S MITTS"][n], WHITE, 1720, 74 if n == 0 else 90)
    elif k == 'punter':
        P(img, 'bk', 300, 0.56, mouth='smug'); d = P(img, 'pt', 790, 0.56, mouth='flat', eyes='angry'); label(d, "THE PUNTER GOT JEALOUS", WHITE, 880, 80)
        scoreboard(d, "60 YDS VS 44", "", y=1120)
    elif k == 'film':
        n = sum(t >= T(i) for i in (20, 21, 22)); d.rounded_rectangle((140, 1000, 940, 1450), 16, fill=(20, 24, 30), outline=BK, width=10)
        arcfly(d, 240, 1380, 840, 1380, (u % 2.0) / 2.0, arc=300); P(img, 'pt', 540, 0.42, fb=1900, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        label(d, ["SPECIAL TEAMS STUDIED THE FILM", "5 SECONDS OF HANG TIME", "PERFECT SPIRAL", "SOMEHOW"][n], WHITE, 880, 78 if n == 0 else 90)
    elif k == 'def':
        n = int(t >= T(24)); d = P(img, 'df', 540, 0.6, mouth='o', eyes='wide')
        if n: poncho(d, 540, 1400); label(d, ["DEFENSES: TOO SCARED TO PICK HIM", "ROAD CROWDS IN PONCHOS"][n], WHITE, 880, 70)
        else: label(d, "DEFENSES: TOO SCARED TO PICK HIM", WHITE, 880, 70)
    elif k == 'letter':
        n = int(t >= T(26)); d = P(img, 'bk', 320, 0.56, mouth='smile' if n else 'smug'); letter(d, 790, 1260)
        if n: d.rectangle((600, 1020, 980, 1500), outline=(200, 160, 60), width=22)
        label(d, ["A WARNING LETTER FROM THE LEAGUE", "HE FRAMED IT"][n], WHITE, 880, 72 if n == 0 else 96)
    elif k == 'seats':
        n = int(t >= T(28)); deck(d); P(img, 'f1', 320, 0.54, mouth='smile', arm_up=True); P(img, 'f2', 760, 0.54, mouth='yell', arm_up=True); d = ImageDraw.Draw(img)
        scoreboard(d, "SOLD OUT" if not n else "SOUVENIRS", "", y=1080)
        label(d, ["NOBODY WANTS THE FRONT ROW", "EVERYBODY WANTS A SOUVENIR"][n], WHITE, 1720, 76)
    elif k == 'outro': d = P(img, 'bk', 540, 0.56, mouth='smug'); vote2(d, "UPPER DECK AT A BUCS GAME?", "YES", "NO WAY")
