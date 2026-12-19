T = lambda i: SENT[i][0]
GN = (0, 76, 84); SV = (165, 172, 175); BK = (20, 20, 20); JS = (120, 80, 56); HR = (20, 15, 10); FE = (20, 110, 60); GOLD = (255, 205, 60)
CHARS['jh'] = dict(civ(JS, hair=HR, style='short', beard='full', outfit='jersey'), shirt=GN, pants=(40, 44, 52), trim=SV)
CHARS['jg'] = player('1', JS, GN, numcol=WHITE, stroke=SV, pants=WHITE, hair=HR, style='short', beard='full', trim=SV)
CHARS['t1'] = dict(civ((226, 186, 158), hair=(90, 60, 36), beard='full', outfit='jersey'), shirt=GN, pants=(40, 44, 52), trim=SV); CHARS['t2'] = dict(civ((130, 88, 62), hair=HR, beard='stubble', outfit='jersey'), shirt=GN, pants=(40, 44, 52), trim=SV)
CHARS['pro'] = dict(civ((232, 194, 170), hair=(90, 90, 94), style='balding', beard='stubble', outfit='suit'), glasses=True); CHARS['pro2'] = civ((210, 160, 120), hair=(40, 30, 20), style='swoop', outfit='shirt')
CHARS['an'] = civ((236, 200, 176), hair=(110, 80, 50), style='short', outfit='suit'); CHARS['co'] = coach((232, 190, 165), GN, hair=(60, 45, 30), style='short')
SCENES = [dict(k='intro', t=0.0, title='THE POKER FACE'), dict(k='plane', t=T(1), title='THE TEAM PLANE'), dict(k='stare', t=T(3), title='THE STARE'), dict(k='won', t=T(8), title='THE LANDING'),
 dict(k='vegas', t=T(9), title='LAS VEGAS'), dict(k='pros', t=T(11), title='THE PROS'), dict(k='days', t=T(18), title='THE TOURNAMENT'), dict(k='cam', t=T(20), title='THE CLOSE UP'),
 dict(k='hand', t=T(22), title='THE FINAL HAND'), dict(k='allin', t=T(25), title='ALL IN'), dict(k='nod', t=T(28), title='ONE EMOTION'), dict(k='back', t=T(31), title='THE EAGLES'), dict(k='outro', t=T(34), title='YOU DECIDE')]
PL = grad((210, 216, 226), (150, 156, 170)); dp = ImageDraw.Draw(PL); [dp.rounded_rectangle((70 + i * 260, 1000, 230 + i * 260, 1180), 60, fill=(140, 190, 240), outline=(90, 96, 110), width=10) for i in range(4)]; dp.rectangle((0, 1700, W, H), fill=(80, 84, 100))
CA = grad((90, 20, 30), (30, 8, 14)); dc = ImageDraw.Draw(CA); dc.ellipse((-200, 1520, 1280, 2200), fill=FE, outline=(110, 70, 30), width=30); [dc.ellipse((80 + i * 230, 960, 140 + i * 230, 1020), fill=GOLD) for i in range(5)]
VG = night_bg((40, 30, 50)); dv = ImageDraw.Draw(VG); dv.rounded_rectangle((180, 940, 900, 1120), 30, outline=(255, 80, 180), width=12); text(dv, (540, 1030), "LAS VEGAS", F(FA, 120), fill=(255, 230, 120))
ST = stadium(GN, SV); OF = office_bg()
BG = {s['k']: (PL if s['k'] in ('plane', 'stare', 'won') else VG if s['k'] == 'vegas' else OF if s['k'] == 'back' else CA) for s in SCENES}
def card(d, x, y, s=1.0, txt='?', red=False, back=False, ang=0):
    d.rounded_rectangle((x - 70 * s, y - 100 * s, x + 70 * s, y + 100 * s), int(14 * s), fill=(30, 60, 160) if back else WHITE, outline=BK, width=max(2, int(5 * s)))
    if not back: text(d, (x, y), txt, F(FA, int(110 * s)), fill=(200, 30, 40) if red else BK, stroke=0)
def chips(d, x, y, n=5, s=1.0):
    for i in range(n): d.ellipse((x - 50 * s, y - i * 18 * s - 20 * s, x + 50 * s, y - i * 18 * s + 20 * s), fill=[(200, 30, 40), (30, 60, 160), WHITE, (30, 140, 60)][i % 4], outline=BK, width=3)
def JH(img, x, sc=0.6, key='jh', **kw): d = P(img, key, x, sc, mouth='flat', **kw); twists_top(d, x, FB, sc, HR, n=11); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = JH(img, 330, 0.6); card(d, 760, 1520, 1.2, 'A'); card(d, 880, 1560, 1.2, 'K', red=True); label(d, "JALEN HURTS" if t < 2.4 else "NOBODY CAN READ HIS FACE", WHITE, 880, 82)
    elif k == 'plane': n = int(t >= T(2)); P(img, 't1', 220, 0.5, mouth='smile'); d = P(img, 't2', 860, 0.5, mouth='smile'); [card(d, 440 + i * 100, 1640, .6, back=True) for i in range(3)]; label(d, ["THE TEAM PLANE", "A CARD GAME"][n], WHITE, 880, 90)
    elif k == 'stare':
        n = sum(t >= T(i) for i in (4, 5, 6, 7)); d = JH(img, 540, 0.66); card(d, 300, 1700, .7, back=True); card(d, 780, 1700, .7, back=True)
        if n == 4: chips(d, 540, 1780, 8, 1.2)
        label(d, ["JALEN SAT DOWN", "NO BLINK", "NO SMILE", "NO MOVEMENT", "HE WON EVERY HAND"][n], WHITE, 880, 92)
    elif k == 'won': d = JH(img, 300, 0.58); d.rounded_rectangle((560, 1180, 1000, 1460), 20, fill=(255, 245, 220), outline=BK, width=8); text(d, (780, 1250), "TITLE", F(FA, 56), fill=BK, stroke=0); text(d, (780, 1360), "1 PLANE", F(FA, 80), fill=GN, stroke=0); label(d, "HE WON THE PLANE", WHITE, 880, 90)
    elif k == 'vegas': n = int(t >= T(10)); d = JH(img, 540, 0.58); label(d, ["WORD GOT OUT", "THE BIGGEST TOURNAMENT"][n], WHITE, 880, 86)
    elif k == 'pros':
        n = sum(t >= T(i) for i in (12, 13, 14, 15, 16, 17)); JH(img, 300, 0.56); d = P(img, 'pro', 790, 0.54, mouth=['flat', 'flat', 'flat', 'laugh', 'flat', 'o', 'o'][n], eyes='angry' if n < 3 else 'wide')
        if n >= 5: tears(d, 790, FB, .54, t)
        if n == 3: bubble(d, 760, 1100, 300, 90, "HA HA HA", 52)
        label(d, ["THE PROS TRIED EVERYTHING", "AN HOUR OF STARING", "NOTHING", "JOKES", "NOTHING", "ONE GUY CRIED", "HE DIDN'T LOOK UP"][n], WHITE, 880, 84)
    elif k == 'days': n = int(t >= T(19)); scoreboard(d, ["DAY 1: JALEN", "DAY 2: JALEN"][n], "WORLD POKER TOURNAMENT"); d = JH(img, 540, 0.46); chips(d, 840, 1820, 10, 1.0); chips(d, 220, 1820, 6, 1.0)
    elif k == 'cam':
        n = int(t >= T(21)); d = JH(img, 540, 1.0, fb=2350); tvframe(d)
        if n: bubble(d, 540, 1000, 560, 100, "IS HE ALIVE?", 60)
        None
    elif k == 'hand':
        n = sum(t >= T(i) for i in (23, 24)); d = JH(img, 300, 0.54)
        if n >= 1: card(d, 700, 1280, 1.4, '7', red=True); card(d, 900, 1300, 1.4, '2')
        else: card(d, 700, 1280, 1.4, back=True); card(d, 900, 1300, 1.4, back=True)
        label(d, ["THE FINAL HAND", "A SEVEN AND A TWO", "THE WORST HAND IN POKER"][n], WHITE, 880, 84)
    elif k == 'allin':
        n = sum(t >= T(i) for i in (26, 27)); d = JH(img, 260, 0.52); [chips(d, 520 + i * 120 + (u * 40 if n == 0 else 0), 1820, 9) for i in range(3)]
        if n >= 1: d = P(img, 'pro2', 860, 0.5, mouth='o', eyes='wide'); card(d, 990, 1640, .6, back=True)
        if n == 2: counter(d, "$10,000,000", (120, 230, 120))
        label(d, ["ALL IN", "HE FOLDED", "THE WORST HAND WON"][n], WHITE, 880, 90)
    elif k == 'nod':
        n = sum(t >= T(i) for i in (29, 30)); d = JH(img, 540, 0.66, fb=FB + (int(12 * math.sin(u * 8)) if n == 1 else 0))
        if n == 2: burst(d, 220, 1200, 1.0, "AAAAH"); burst(d, 860, 1260, 1.0, "WOW")
        label(d, ["ONE EMOTION", "A TINY NOD", "THE CASINO SCREAMED"][n], WHITE, 880, 90)
    elif k == 'back':
        n = sum(t >= T(i) for i in (32, 33)); d = P(img, 'co', 280, 0.56, mouth='yell' if n == 0 else 'o', eyes='wide'); d = JH(img, 780, 0.56, key='jg')
        if n == 0: bubble(d, 300, 1000, 360, 100, "COME BACK!", 54)
        label(d, ["THE EAGLES BEGGED", "NO EXPRESSION", "WAS THAT A YES?"][n], WHITE, 880, 90)
    elif k == 'outro': d = JH(img, 330, 0.56); card(d, 780, 1600, 1.1, '7', red=True); card(d, 900, 1630, 1.1, '2'); vote2(d, "PLAY POKER AGAINST HIM?", "YES", "NO")
