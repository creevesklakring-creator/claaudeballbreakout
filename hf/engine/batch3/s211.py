T = lambda i: SENT[i][0]
NV = (12, 35, 64); GR = (120, 190, 32); LB = (35, 97, 146); BK = (20, 20, 20); AS = (100, 66, 46); HR = (20, 15, 10)
FP = (220, 40, 70); LL = (190, 230, 60); ORJ = (255, 150, 30); BR = (60, 120, 240)
def bp(num, skin, shirt=NV, **kw): return dict(player(num, skin, shirt, numcol=WHITE, stroke=GR, pants=shirt, trim=GR, **kw), bball=True)
CHARS['ae'] = bp('5', AS, hair=HR, style='short', beard='stubble')
CHARS['t1'] = bp('27', (226, 186, 158), hair=(90, 60, 36), beard='full'); CHARS['t2'] = bp('11', (130, 88, 62), hair=HR, beard='stubble')
CHARS['op'] = dict(player('3', (226, 186, 158), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=(110, 72, 40)), bball=True); CHARS['op2'] = dict(player('22', (120, 80, 58), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=HR), bball=True)
CHARS['tr'] = civ((206, 156, 124), hair=(50, 36, 26), style='short', beard='full', outfit='polo'); CHARS['ex'] = civ((232, 194, 170), hair=(90, 90, 94), style='balding', outfit='suit')
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=LB, pants=(50, 56, 80), trim=GR)
SCENES = [dict(k='intro', t=0.0, title='ANT JUICE'), dict(k='huddle', t=T(1), title='THE TIMEOUT'), dict(k='drip', t=T(3), title='THE DRIP'), dict(k='line', t=T(6), title='HALFTIME'),
 dict(k='cancel', t=T(7), title='THE BUDGET'), dict(k='flav', t=T(9), title='THE FLAVORS'), dict(k='fight', t=T(13), title='THE LEFT ARMPIT'), dict(k='opp', t=T(15), title='THE OTHER TEAMS'),
 dict(k='forty', t=T(19), title='FORTY A NIGHT'), dict(k='taste', t=T(20), title='THE TASTE TEST'), dict(k='store', t=T(23), title='THE TEAM STORE'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(NV, GR, name='MINNESOTA'); LR = lockerroom(NV); OF = office_bg(); SH = grad((40, 60, 90), (20, 30, 50))
BG = {s['k']: (OF if s['k'] in ('cancel', 'taste') else SH if s['k'] in ('store', 'flav') else LR if s['k'] == 'line' else CT) for s in SCENES}
def cup(d, x, y, s=1.0, col=FP, lab=None):
    d.polygon([(x - 50 * s, y - 140 * s), (x + 50 * s, y - 140 * s), (x + 38 * s, y), (x - 38 * s, y)], fill=WHITE, outline=BK); d.rectangle((x - 46 * s, y - 128 * s, x + 46 * s, y - 100 * s), fill=col)
    if lab: text(d, (x, y + 40 * s), lab, F(FA, int(34 * s)), fill=WHITE)
def drops(d, cx, sc, t, col=FP, side=1):
    a, b, S = sp(cx, FB, sc, 450 + side * 300, 700)
    for i in range(3): y = b + ((t * 140 + i * 50) % 150) * S * 2; d.ellipse((a - 12 * S, y - 16 * S, a + 12 * S, y + 16 * S), fill=col, outline=BK, width=2)
def bottle(d, x, y, s=1.0):
    d.rounded_rectangle((x - 110 * s, y - 420 * s, x + 110 * s, y), int(40 * s), fill=FP, outline=BK, width=max(3, int(8 * s))); d.rectangle((x - 60 * s, y - 480 * s, x + 60 * s, y - 420 * s), fill=GR, outline=BK, width=6)
    d.line((x + 20 * s, y - 480 * s, x + 70 * s, y - 640 * s), fill=WHITE, width=max(4, int(16 * s))); d.rectangle((x - 100 * s, y - 300 * s, x + 100 * s, y - 160 * s), fill=WHITE, outline=BK, width=5)
    text(d, (x, y - 255 * s), "ANT", F(FA, int(60 * s)), fill=NV, stroke=0); text(d, (x, y - 195 * s), "JUICE", F(FA, int(50 * s)), fill=NV, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = P(img, 'ae', 330, 0.6, mouth='smug', arm_up=True); drops(d, 330, .6, t); cup(d, 800, 1720, 1.3); label(d, "ANTHONY EDWARDS" if t < 2.4 else "HIS SWEAT IS A SPORTS DRINK", WHITE, 880, 78)
    elif k == 'huddle': n = int(t >= T(2)); P(img, 'ae', 330, 0.58, mouth='o', arm_up=True); d = P(img, 't1', 720 - (60 if n else 0), 0.56, mouth='flat', eyes='side_l'); sweat(d, 330, FB, .58, t); label(d, ["TIMEOUT", "LEANING IN CLOSE"][n], WHITE, 880, 90)
    elif k == 'drip':
        n = sum(t >= T(i) for i in (4, 5)); P(img, 'ae', 330, 0.58, mouth='flat', arm_up=True); d = P(img, 't1', 680, 0.56, mouth='o', eyes='wide' if n else 'side_l'); drops(d, 330, .58, t)
        if n == 2: bubble(d, 700, 1180, 440, 100, "THAT'S FRUIT PUNCH", 50)
        label(d, ["A DRIP", "HE FROZE", "FRUIT PUNCH"][n], WHITE, 880, 90)
    elif k == 'line': d = P(img, 'ae', 260, 0.56, mouth='smile', arm_up=True); drops(d, 260, .56, t); [cup(d, 560 + i * 170, 1760, .9) for i in range(3)]; P(img, 't2', 880, 0.46, mouth='smile'); d = ImageDraw.Draw(img); label(d, "THE WHOLE BENCH LINED UP", WHITE, 880, 80)
    elif k == 'cancel':
        n = int(t >= T(8)); d = P(img, 'ex', 300, 0.56, mouth='smile')
        if n: counter(d, "SAVED: $200,000", (120, 230, 120))
        else: d.rounded_rectangle((560, 1160, 1000, 1400), 20, fill=WHITE, outline=BK, width=8); text(d, (780, 1230), "DRINK ORDER", F(FA, 54), fill=BK, stroke=0); text(d, (780, 1320), "CANCELED", F(FA, 66), fill=(200, 30, 40), stroke=0)
        label(d, ["NO MORE DRINK ORDERS", "IN ONE WEEK"][n], WHITE, 880, 86)
    elif k == 'flav':
        n = sum(t >= T(i) for i in (10, 11, 12))
        for i, (c, lab) in enumerate(((LL, "1ST QTR"), (ORJ, "2ND QTR"), (BR, "4TH QTR"))):
            if n > i: cup(d, 220 + i * 320, 1620, 1.5, c, lab)
        label(d, ["THE TRAINERS TRACK FLAVORS", "LEMON LIME", "ORANGE", "BLUE RASPBERRY"][n], WHITE, 880, 84)
    elif k == 'fight':
        n = int(t >= T(14)); P(img, 't1', 180, 0.5, mouth='yell'); d = P(img, 'ae', 540, 0.56, mouth='flat', eyes='side_l', arm_up=True); P(img, 't2', 900, 0.5, mouth='yell'); d = ImageDraw.Draw(img); drops(d, 540, .56, t, BR, -1)
        label(d, ["FIGHTING FOR THE LEFT ONE", "THE LEFT ONE IS COLDER"][n], WHITE, 880, 82)
    elif k == 'opp':
        n = sum(t >= T(i) for i in (16, 17, 18)); d = P(img, 'ae', 540, 0.56, mouth='smug'); P(img, 'op', 230, 0.52, mouth='o', eyes='side_r'); P(img, 'op2', 860, 0.52, mouth='o', eyes='side_l'); d = ImageDraw.Draw(img)
        if n >= 3: cup(d, 330, 1500, .7); cup(d, 760, 1500, .7)
        label(d, ["THEY FOUND OUT", "GUARDING WAY TOO CLOSE", "NOT TO STOP HIM", "JUST TO GET A SIP"][n], WHITE, 880, 84)
    elif k == 'forty': scoreboard(d, "40 POINTS", "EVERY NIGHT"); d = P(img, 'ae', 400, 0.48, mouth='smile', arm_up=True); label(d, "NOBODY WATCHED THE BALL", WHITE, 880, 82)
    elif k == 'taste':
        n = sum(t >= T(i) for i in (21, 22)); d.rectangle((40, 1640, 1040, 1690), fill=(140, 100, 64), outline=BK, width=6)
        for i in range(5): cup(d, 140 + i * 200, 1635, 1.25, FP if i else ORJ, ("ANT" if (n >= 1 and i < 4) else ("MORE?" if n == 2 and i == 4 else None)))
        label(d, ["A BLIND TASTE TEST", "4 OUT OF 5 PICKED ANT", "THE 5TH WANTED SECONDS"][n], WHITE, 880, 84)
    elif k == 'store': n = sum(t >= T(i) for i in (24, 25)); bottle(d, 540, 1800, 1.4 if n else 1.1); label(d, ["IN THE TEAM STORE", "ANT JUICE", "COMES WITH A STRAW"][n], WHITE, 880, 90)
    elif k == 'outro': d = P(img, 'ae', 300, 0.54, mouth='smug'); bottle(d, 800, 1800, .9); vote2(d, "WOULD YOU DRINK IT?", "YES", "NO")
