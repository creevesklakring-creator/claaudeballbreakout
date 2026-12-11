T = lambda i: SENT[i][0]
BB = (20, 70, 170); BR = (198, 12, 48); BK = (20, 20, 20)
CHARS['ja'] = player('17', (235, 200, 175), BB, numcol=WHITE, stroke=BR, pants=WHITE, hair=(62, 42, 26), style='swoop', beard='full', big=True)
CHARS['fan'] = civ((225, 185, 155), hair=(90, 60, 35), style='short', beard='stubble', outfit='shirt')
CHARS['gma'] = civ((235, 205, 185), hair=(215, 215, 220), style='short', outfit='shirt')
CHARS['doc'] = civ((150, 100, 70), hair=(25, 18, 12), style='short', outfit='shirt')
CHARS['lb'] = player('', (110, 72, 50), (230, 90, 30), numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', big=True)
SCENES = [dict(k='intro', t=0.0, title='CALM JOSH ALLEN'), dict(k='couch', t=T(1), title='A NORMAL SUNDAY'), dict(k='drop', t=T(4), title='NUMBER 17'),
 dict(k='td', t=T(8), title='TOUCHDOWN'), dict(k='slide', t=T(10), title='THE SLIDE'), dict(k='gasp', t=T(13), title='THE CROWD'),
 dict(k='boring', t=T(16), title='SAFE FOOTBALL'), dict(k='calm', t=T(21), title='NO STRESS'), dict(k='win', t=T(24), title='FINAL'),
 dict(k='eye', t=T(25), title='EYE DOCTORS'), dict(k='miss', t=T(26), title='WAIT A MINUTE'), dict(k='outro', t=T(31), title='YOU DECIDE')]
ST = stadium(BB, BR)
def LIV():
    im = grad((235, 215, 185), (215, 190, 155)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(150, 105, 70))
    d.rectangle((560, 880, 1040, 1180), fill=BK); d.rectangle((578, 898, 1022, 1162), fill=(46, 139, 69))
    for i in range(3): d.line((578, 960 + i * 70, 1022, 960 + i * 70), fill=WHITE, width=4)
    text(d, (800, 1030), "BILLS", F(FA, 60), fill=BB, stroke=3); return im
LV = LIV()
BG = {s['k']: (LV if s['k'] in ('couch', 'calm', 'eye', 'miss') else ST) for s in SCENES}
def JA(img, x, sc=0.62, **kw): return P(img, 'ja', x, sc, **kw)
def sofa(d): couch(d, 140, 1600, 800, (120, 60, 50))
def sparkle(d, x, y, t):
    for i in range(4):
        a = t * 3 + i * 1.57; r = 60 + 10 * math.sin(t * 6)
        cx, cy = x + math.cos(a) * r, y + math.sin(a) * r * 0.6
        d.polygon([(cx, cy - 18), (cx + 6, cy), (cx, cy + 18), (cx - 6, cy)], fill=(255, 240, 120))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JA(img, 330, 0.6, mouth='smile'); d = P(img, 'fan', 790, 0.58, mouth='smile'); sparkle(d, 790, 1180, t)
        label(d, "WATCHING JOSH ALLEN, PAINLESSLY", WHITE, 880, 68)
    elif k == 'couch':
        sofa(d); d = P(img, 'fan', 300, 0.58, fb=1800, mouth='smile' if t >= T(3) else 'flat')
        label(d, ["PICTURE IT", "A NORMAL SUNDAY", "FOR ONCE, NOTHING HURTS"][sum(t >= T(i) for i in (2, 3))], WHITE, 820, 76)
    elif k == 'drop':
        n = sum(t >= T(i) for i in (5, 6, 7))
        if n == 1: d = P(img, 'lb', 820, 0.56, mouth='o', eyes='wide')
        d = JA(img, 380 if n == 1 else 540, 0.62, mouth='flat' if n < 3 else 'smile', arm_up=n >= 2); ball(img, 700, 1120, 0.9); d = ImageDraw.Draw(img)
        label(d, ["NUMBER 17 DROPS BACK", "NO HURDLE FOR NO REASON", "NO SIDEARM INTO TRIPLE COVERAGE", "A NICE, BORING SPIRAL"][n], WHITE, 880, 70)
    elif k == 'td':
        if t < T(9): d = JA(img, 540, 0.62, mouth='laugh', arm_up=True); burst(d, 540, 1100, 1.2, "TOUCHDOWN")
        else: img = LV.copy(); sofa(ImageDraw.Draw(img)); d = P(img, 'fan', 300, 0.6, fb=1800, mouth='laugh'); sparkle(d, 300, 1230, t); label(d, "YOUR EYES FEEL AMAZING", WHITE, 820, 78)
    elif k == 'slide':
        q = min(1, (t - T(10)) / 2.5); d = JA(img, int(200 + q * 500), 0.58, fb=1880, mouth='smile', angle=-70 if t >= T(11) else 0)
        label(d, ["HE SLIDES", "FEET FIRST", "LIKE A NORMAL HUMAN BEING"][sum(t >= T(i) for i in (11, 12))], WHITE, 880, 80)
    elif k == 'gasp':
        n = sum(t >= T(i) for i in (14, 15))
        if n < 2:
            d = P(img, 'fan', 330, 0.58, mouth='o', eyes='wide'); d = P(img, 'fan', 760, 0.58, mouth='o', eyes='wide')
            if n == 1: tears(d, 330, FB, 0.58, t); tears(d, 760, FB, 0.58, t); d.ellipse((480, 1500, 600, 1560), fill=(200, 70, 30), outline=BK, width=4)
            label(d, "THE WHOLE STADIUM GASPS" if n == 0 else "CRYING INTO THEIR WINGS", WHITE, 880, 76)
        else:
            d.rectangle((260, 1560, 820, 1600), fill=(200, 200, 200), outline=BK, width=5); d.line((300, 1600, 300, 1760), fill=BK, width=8); d.line((780, 1600, 780, 1760), fill=BK, width=8)
            d = P(img, 'fan', 540, 0.55, fb=1700, mouth='o', eyes='sleep', angle=80); label(d, "A FAN FAINTS ONTO A TABLE", WHITE, 880, 76)
    elif k == 'boring':
        n = sum(t >= T(i) for i in (17, 18, 19, 20)); d = JA(img, 540, 0.62, mouth='flat', angle=0 if n < 4 else 0, fb=FB if n < 4 else 1950)
        label(d, ["ALLEN KEEPS GOING", "CHECK DOWN", "CHECK DOWN", "FIELD GOAL", "A KNEE BEFORE HALFTIME"][n], WHITE, 880, 80)
    elif k == 'calm':
        sofa(d); n = sum(t >= T(i) for i in (22, 23))
        d = P(img, 'fan', 380, 0.56, fb=1800, mouth='smile', eyes='sleep' if n == 0 else None)
        if n == 2: d = P(img, 'gma', 760, 0.54, fb=1800, mouth='smile')
        label(d, ["NOBODY'S HEART IS RACING", "NOBODY SCREAMING AT THE TV", "GRANDMA STAYS IN THE ROOM"][n], WHITE, 820, 74)
    elif k == 'win':
        if t < T(24) + 2.5: d = JA(img, 540, 0.62, mouth='smile', arm_up=True); counter(d, "BILLS WIN BY 3", (120, 180, 255), 900)
        else: board(d, [("THE CALMEST GAME", WHITE), ("BUFFALO HAS EVER SEEN", (120, 180, 255))], 1000)
    elif k == 'eye':
        d.rectangle((240, 900, 840, 1500), fill=(240, 240, 245), outline=BK, width=6); text(d, (540, 980), "EYE DOCTOR", F(FA, 60), fill=BB, stroke=0)
        d.rectangle((360, 1150, 720, 1290), fill=BR, outline=BK, width=5); text(d, (540, 1220), "CLOSED", F(FA, 70), fill=WHITE, stroke=0)
        d = P(img, 'doc', 880, 0.45, fb=1880, mouth='o'); tears(d, 880, 1880, 0.45, t)
    elif k == 'miss':
        n = sum(t >= T(i) for i in (27, 28, 29, 30)); sofa(d); d = P(img, 'fan', 300, 0.58, fb=1800, mouth='flat' if n < 2 else 'o', eyes=None)
        if n >= 2: tears(d, 300, 1800, 0.58, t)
        label(d, ["SOMETHING STRANGE HAPPENS", "THE FANS MISS IT", "THE CHAOS", "THE HURDLES", "PICKS THAT SOMEHOW BECOME TDS"][n], WHITE, 820, 64 if n == 4 else 76)
    elif k == 'outro':
        d = JA(img, 330, 0.6, mouth='smug'); d = P(img, 'fan', 790, 0.56, mouth='o'); vote2(d, "WOULD BILLS FANS STILL WANT HIM?", "YES", "NO")
