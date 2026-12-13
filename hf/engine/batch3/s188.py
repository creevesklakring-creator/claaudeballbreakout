T = lambda i: SENT[i][0]
MN = (12, 35, 64); MG = (120, 190, 32); BK = (20, 20, 20); RS = (150, 100, 70); RT = (196, 122, 72); PK = (240, 150, 190); CR = (158, 27, 50)
CHARS['rg'] = dict(player('27', RS, MN, numcol=WHITE, stroke=MG, pants=MN, hair=RS, style='short', beard='full', big=True), beardcol=(30, 22, 16), bball=True)
CHARS['rgt'] = dict(player('27', RT, MN, numcol=WHITE, stroke=MG, pants=MN, hair=RT, style='short', beard='full', big=True), beardcol=(30, 22, 16), bball=True)
CHARS['rga'] = dict(player('', RS, PK, numcol=PK, stroke=PK, pants=PK, hair=RS, style='short', beard='full', big=True, trim=PK), beardcol=(30, 22, 16))
CHARS['rgat'] = dict(player('', RT, PK, numcol=PK, stroke=PK, pants=PK, hair=RT, style='short', beard='full', big=True, trim=PK), beardcol=(30, 22, 16))
CHARS['rgc'] = dict(player('', RT, CR, numcol=WHITE, stroke=WHITE, pants=WHITE, hair=RT, style='short', beard='full', big=True, trim=WHITE), beardcol=(30, 22, 16))
CHARS['ae'] = dict(player('5', (95, 62, 44), MN, numcol=WHITE, stroke=MG, pants=MN, hair=(15, 10, 8), style='short', beard='stubble'), bball=True)
CHARS['cf'] = coach((230, 195, 175), MN, hair=(170, 170, 170), style='balding', beard='none')
CHARS['s1'] = civ((235, 200, 180), hair=(200, 160, 90), style='swoop', outfit='shirt')
CHARS['s2'] = civ((150, 100, 70), hair=(25, 18, 12), style='swoop', outfit='shirt')
CHARS['s3'] = civ((220, 180, 150), hair=(110, 70, 40), style='swoop', outfit='polo')
CHARS['op'] = dict(player('', (225, 190, 160), (200, 30, 40), numcol=WHITE, stroke=BK, pants=(200, 30, 40), hair=(160, 110, 60), style='swoop'), bball=True)
SCENES = [dict(k='intro', t=0.0, title='PHI MU RUDY'), dict(k='degree', t=T(1), title='THE OFFSEASON'), dict(k='rush', t=T(3), title='RUSH WEEK'),
 dict(k='tall', t=T(4), title='SEVEN FOOT ONE'), dict(k='pick', t=T(6), title='PHI MU'), dict(k='bid', t=T(8), title='BID DAY'),
 dict(k='allin', t=T(9), title='ALL IN'), dict(k='tan', t=T(10), title='SUNDAY NIGHT'), dict(k='brace', t=T(11), title='THE BRACELETS'),
 dict(k='fit', t=T(12), title='THE FIT'), dict(k='cup', t=T(13), title='THE CUP'), dict(k='chant', t=T(14), title='THE CHANTS'),
 dict(k='game', t=T(15), title='GAME DAY'), dict(k='fly', t=T(16), title='BACK TO MINNESOTA'), dict(k='ant', t=T(17), title='ANTHONY EDWARDS'),
 dict(k='finch', t=T(18), title='CHRIS FINCH'), dict(k='glow', t=T(20), title='THE GLOW'), dict(k='block', t=T(22), title='BLOCK PARTY'),
 dict(k='sis', t=T(24), title='THE SISTERS'), dict(k='outro', t=T(25), title='YOU DECIDE')]
CT = court(MN, MG, name='MINNESOTA'); LR = lockerroom(MN); ST = stadium(CR, WHITE)
def campus_bg():
    im = grad((140, 195, 240), (210, 235, 250)); d = ImageDraw.Draw(im)
    d.rectangle((60, 700, 1020, 1500), fill=(170, 80, 60), outline=BK, width=6); d.polygon([(40, 700), (540, 480), (1040, 700)], fill=(120, 60, 45), outline=BK)
    for c in (200, 380, 700, 880): d.rectangle((c - 25, 760, c + 25, 1500), fill=(240, 235, 225), outline=BK, width=4)
    text(d, (540, 620), "PHI MU", F(FA, 60), fill=WHITE, stroke=4)
    d.rectangle((0, 1500, W, H), fill=(80, 160, 70)); return im
def room_bg():
    im = grad((250, 220, 235), (255, 240, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1600, W, H), fill=(200, 170, 140))
    d.rectangle((700, 900, 980, 1250), fill=(200, 230, 250), outline=BK, width=6); return im
def sky_bg():
    im = grad((90, 150, 230), (200, 225, 250)); d = ImageDraw.Draw(im)
    for i in range(4): d.ellipse((100 + i * 250, 1500 + (i % 2) * 80, 360 + i * 250, 1620 + (i % 2) * 80), fill=WHITE)
    return im
CP = campus_bg(); RM = room_bg(); SKY = sky_bg()
BG = {s['k']: (CP if s['k'] in ('degree', 'rush', 'tall', 'pick', 'bid', 'chant', 'sis') else RM if s['k'] in ('allin', 'tan', 'brace', 'fit', 'cup') else ST if s['k'] == 'game' else SKY if s['k'] == 'fly' else LR if s['k'] in ('ant', 'finch', 'glow') else CT) for s in SCENES}
def bracelets(d, cx, fb, sc, n=6):
    for sd in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + sd * 140, 735)
        for i in range(n): d.ellipse((x - 46 * S, y - (12 + i * 20) * S, x + 46 * S, y - i * 20 * S + 6 * S), outline=(235, 200, 90), width=max(2, int(8 * S)))
def stanley(d, x, y, s=1.0, col=(120, 200, 190)):
    d.rounded_rectangle((x - 40 * s, y - 120 * s, x + 40 * s, y + 80 * s), int(14 * s), fill=col, outline=BK, width=4)
    d.rectangle((x - 46 * s, y - 140 * s, x + 46 * s, y - 115 * s), fill=(230, 230, 230), outline=BK, width=3); d.line((x + 10 * s, y - 140 * s, x + 30 * s, y - 210 * s), fill=(200, 200, 200), width=max(3, int(8 * s)))
    d.arc((x + 25 * s, y - 90 * s, x + 95 * s, y + 20 * s), -90, 90, fill=col, width=max(4, int(14 * s)))
def glow(d, cx, fb, sc, t):
    x, y, S = sp(cx, fb, sc, 450, 300)
    for i in range(8):
        a = i * math.pi / 4 + t; r = 300 * S
        d.line((x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, x + math.cos(a) * r * 1.1, y + math.sin(a) * r * 1.1), fill=(255, 230, 120), width=8)
def plane(d, x, y):
    d.ellipse((x - 220, y - 50, x + 220, y + 50), fill=(240, 240, 245), outline=BK, width=6); d.polygon([(x - 40, y), (x + 60, y), (x - 20, y + 160)], fill=(200, 205, 215), outline=BK)
    d.polygon([(x - 200, y - 20), (x - 160, y - 20), (x - 220, y - 130)], fill=MN, outline=BK)
    for i in range(6): d.ellipse((x - 120 + i * 50, y - 20, x - 95 + i * 50, y + 5), fill=(150, 200, 240))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'rgat', 540, 0.64, mouth='laugh'); bracelets(d, 540, FB, 0.64); label(d, "RUDY GOBERT: PHI MU", WHITE, 880, 76)
    elif k == 'degree':
        n = int(t >= T(2)); d = P(img, 'rg', 540, 0.62, mouth='smile')
        label(d, ["THE OFFSEASON", "TIME TO FINISH HIS DEGREE"][n], WHITE, 880, 74)
    elif k == 'rush':
        for i, x in enumerate((140, 330, 750, 940)): d = P(img, ['s1', 's2', 's3', 's1'][i], x, 0.36, mouth='smile')
        d = P(img, 'rga', 540, 0.6, mouth='smile'); label(d, "RUSH WEEK AT ALABAMA", WHITE, 880, 76)
    elif k == 'tall':
        n = int(t >= T(5))
        for i, x in enumerate((180, 360, 720, 900)): d = P(img, ['s1', 's2', 's3', 's2'][i], x, 0.36, mouth='o', eyes='wide' if n else None)
        d = P(img, 'rga', 540, 0.66, mouth='smug')
        if n == 0: counter(d, "7 FOOT 1", (255, 220, 60), 900)
        else: label(d, "OVER EVERY SINGLE HEAD", WHITE, 880, 74)
    elif k == 'pick':
        n = int(t >= T(7)); d = P(img, 'rga', 330, 0.6, mouth='smile'); d = P(img, 's2', 760, 0.46, mouth='laugh'); d = P(img, 's1', 930, 0.46, mouth='laugh')
        label(d, ["HE PICKED PHI MU", "PHI MU PICKED HIM BACK"][n], WHITE, 880, 74)
    elif k == 'bid':
        x = 200 + ((t - T(8)) * 160) % 700; d = P(img, 'rga', x, 0.58, mouth='yell', arm_up=True); label(d, "SCREAMING ACROSS THE QUAD", WHITE, 880, 70)
    elif k == 'allin':
        d = P(img, 'rga', 540, 0.62, mouth='smug'); label(d, "RUDY WENT ALL IN", WHITE, 880, 84)
    elif k == 'tan':
        p = min(1, (t - T(10)) / 1.5); d = P(img, 'rgat' if p > 0.5 else 'rga', 540, 0.62, mouth='smile'); label(d, "FAKE TANNER", WHITE, 880, 84)
    elif k == 'brace':
        d = P(img, 'rgat', 540, 0.62, mouth='smile'); bracelets(d, 540, FB, 0.62, n=1 + min(6, int((t - T(11)) * 3))); label(d, "BRACELETS UP TO THE ELBOW", WHITE, 880, 72)
    elif k == 'fit':
        d = P(img, 'rgat', 540, 0.62, mouth='smug'); bracelets(d, 540, FB, 0.62); label(d, "MATCHING SET, EVERY DAY", WHITE, 880, 74)
    elif k == 'cup':
        d = P(img, 'rgat', 480, 0.62, mouth='smile'); stanley(d, 760, 1480, 1.2); counter(d, "40 OUNCES", (120, 200, 190), 900)
    elif k == 'chant':
        d = P(img, 'rgat', 330, 0.58, mouth='yell', arm_up=True); d = P(img, 's2', 760, 0.46, mouth='yell'); d = P(img, 's3', 930, 0.46, mouth='yell')
        notes(d, t); label(d, "EVERY CHANT", WHITE, 880, 84)
    elif k == 'game':
        d = P(img, 'rgc', 540, 0.62, mouth='yell', arm_up=True); bubble(d, 540, 990, 420, 100, "ROLL TIDE!", 60)
    elif k == 'fly':
        plane(d, 300 + (t - T(16)) * 120, 1150); label(d, "BACK TO MINNESOTA", WHITE, 880, 80)
    elif k == 'ant':
        n = int(t >= T(17) + 2.5); d = P(img, 'ae', 300, 0.56, mouth='o', eyes='wide'); d = P(img, 'rgt', 780, 0.62, mouth='smile')
        d.ellipse((900, 1240, 960, 1300), fill=(205, 140, 90), outline=BK, width=4)
        label(d, ["ANT WALKS IN", "BRONZER BEFORE SHOOTAROUND"][n], WHITE, 880, 70)
    elif k == 'finch':
        n = int(t >= T(19)); d = P(img, 'cf', 300, 0.56, mouth='o'); d = P(img, 'rgt', 780, 0.62, mouth='laugh' if n else 'smile')
        if n == 0: bubble(d, 300, 990, 380, 100, "YOU OKAY?", 56)
        else: bubble(d, 780, 990, 560, 100, "NEVER BEEN BETTER", 48)
    elif k == 'glow':
        n = int(t >= T(21)); d = P(img, 'rgt', 540, 0.62, mouth='smile'); glow(d, 540, FB, 0.62, t)
        label(d, ["AND HE WAS RIGHT", "RESTED. GLOWING. HYDRATED."][n], WHITE, 880, 72)
    elif k == 'block':
        n = int(t >= T(23)); d = P(img, 'op', 300, 0.52, mouth='o', eyes='wide'); d = P(img, 'rgt', 700, 0.64, mouth='laugh', arm_up=True)
        if n == 0: counter(d, "6 BLOCKS A NIGHT", MG, 900)
        else: label(d, "THEN THE PHI MU HAND SIGN", WHITE, 880, 72)
    elif k == 'sis':
        d = P(img, 's1', 200, 0.46, mouth='laugh'); d = P(img, 's2', 400, 0.46, mouth='laugh'); d = P(img, 's3', 600, 0.46, mouth='laugh')
        car(d, 850, 1750, s=1.8, col=PK); label(d, "14 HOURS TO MINNEAPOLIS", WHITE, 880, 74)
    elif k == 'outro':
        d = P(img, 'rgt', 330, 0.58, mouth='smug'); vote2(d, "BEST THING FOR PHI MU?", "YES", "NO")
