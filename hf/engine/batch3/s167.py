T = lambda i: SENT[i][0]
BG_ = (0, 71, 27); CR = (238, 225, 198); BK = (20, 20, 20); CLS = (125, 85, 60)
CHARS['cl'] = player('12', CLS, BG_, numcol=CR, stroke=BK, pants=BG_, hair=(20, 15, 10), style='short', beard='full', trim=CR)
CHARS['bk'] = player('', (200, 150, 110), BG_, numcol=CR, stroke=BK, pants=BG_, hair=(30, 22, 15), style='short', trim=CR)
CHARS['ac'] = coach((230, 195, 170), (30, 35, 50), hair=(110, 80, 50), style='short', pants=(30, 35, 50))
CHARS['ac2'] = coach((110, 72, 50), (30, 35, 50), hair=(20, 15, 10), style='bald', beard='full', pants=(30, 35, 50))
CHARS['m1'] = civ((235, 205, 185), hair=(200, 200, 205), style='balding', outfit='suit')
CHARS['m2'] = civ((200, 160, 120), hair=(30, 25, 20), style='short', outfit='shirt')
CHARS['rep'] = civ((230, 195, 170), hair=(90, 60, 30), style='swoop', outfit='shirt')
CHARS['op'] = player('', (220, 185, 160), (200, 30, 40), numcol=WHITE, stroke=BK, pants=(200, 30, 40), hair=(60, 40, 25), style='short')
CHARS['op2'] = player('', (90, 60, 42), (200, 30, 40), numcol=WHITE, stroke=BK, pants=(200, 30, 40), hair=(20, 15, 10), style='short')
for _k in ('cl', 'bk', 'op', 'op2'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE PROFESSOR'), dict(k='bench', t=T(1), title='THE BUCKS BENCH'), dict(k='doodle', t=T(4), title='THE WHITEBOARD'),
 dict(k='full', t=T(8), title='FOURTH QUARTER'), dict(k='rh', t=T(11), title='THE RIEMANN HYPOTHESIS'), dict(k='math', t=T(13), title='THE MATHEMATICIANS'),
 dict(k='money', t=T(16), title='THE PRIZE'), dict(k='rep', t=T(19), title='THE MEDIA'), dict(k='tax', t=T(20), title='TAX SEASON'),
 dict(k='dbl', t=T(21), title='DOUBLE TEAMED'), dict(k='plays', t=T(22), title='NEW PLAYBOOK'), dict(k='xmas', t=T(24), title='BY CHRISTMAS'), dict(k='outro', t=T(25), title='YOU DECIDE')]
CT = court(BG_, CR, name='MILWAUKEE'); LR = lockerroom(BG_)
def ACAD():
    im = grad((60, 40, 30), (110, 80, 55)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(80, 55, 40))
    for i in range(4): d.rectangle((60 + i * 260, 900, 220 + i * 260, 1500), fill=(100, 70, 45), outline=BK, width=4)
    return im
AC = ACAD()
BG = {s['k']: (LR if s['k'] in ('rh', 'tax', 'plays') else AC if s['k'] == 'math' else CT) for s in SCENES}
EQ = ["2 3 5 7 11 13", "ZETA(S) = 0", "RE(S) = 1/2", "17 19 23 29", "PI(X) ~ X / LN X", "1 + 1/2^S + 1/3^S"]
def wb(d, x=760, y=1300, w=300, h=230, n=6, eq=EQ, col=(30, 60, 160)):
    d.rectangle((x - w, y - h, x + w, y + h), fill=WHITE, outline=(120, 120, 130), width=10)
    for i in range(min(n, len(eq))): text(d, (x, y - h + 40 + i * (2 * h - 80) / max(1, len(eq) - 1)), eq[i], F(FA, 40), fill=col, stroke=0)
def CL(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; return P(img, 'cl', x, sc, fb=fb, **kw)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        wb(d); d = CL(img, 260, 0.58, mouth='smug', arm_up=True); label(d, "CARIS LEVERT, MATH GENIUS", WHITE, 880, 76)
    elif k == 'bench':
        d.rectangle((60, 1700, 1020, 1760), fill=CR, outline=BK, width=6); d = CL(img, 540, 0.58, fb=1800, mouth='flat')
        label(d, ["THE BUCKS BENCH", "NUMBER 12. VETERAN. RESERVE.", "LOTS OF FREE TIME"][sum(t >= T(i) for i in (2, 3))], WHITE, 880, 74)
    elif k == 'doodle':
        n = 0 if t < T(5) else 1 if t < T(7) else 2; wb(d, n=n * 2 if t >= T(6) else 1 if t >= T(4) + 1.5 else 0)
        d = CL(img, 260, 0.58, mouth='flat', arm_up=True); label(d, ["DOODLING ON THE WHITEBOARD", "NOT PLAYS", "NUMBERS", "PRIME NUMBERS"][sum(t >= T(i) for i in (5, 6, 7))], WHITE, 880, 74)
    elif k == 'full':
        wb(d, 540, 1150, 400, 200); d = P(img, 'ac', 300, 0.5, fb=1900, mouth='o', eyes='wide'); d = P(img, 'ac2', 780, 0.5, fb=1900, mouth='o')
        if t >= T(9) and t < T(10): bubble(d, 300, 1400, 460, 100, "NEW DEFENSE?", 50)
        label(d, ["NOBODY COULD READ IT", "\"A NEW DEFENSIVE SCHEME?\"", "IT WAS NOT."][sum(t >= T(i) for i in (9, 10))], WHITE, 880, 74)
    elif k == 'rh':
        if t < T(12): board(d, [("THE RIEMANN HYPOTHESIS", WHITE), ("UNSOLVED FOR 160+ YEARS", (255, 200, 60))], 1000)
        else: wb(d, 760, 1250); d = CL(img, 260, 0.58, mouth='laugh', arm_up=True); burst(d, 760, 1600, 1.2, "SOLVED"); label(d, "SOLVED DURING A TIMEOUT", WHITE, 880, 80)
    elif k == 'math':
        for x, kk in ((200, 'm1'), (540, 'm2'), (880, 'm1')): P(img, kk, x, 0.46, fb=1880, mouth='o', eyes='wide')
        d = ImageDraw.Draw(img); label(d, ["MATHEMATICIANS FLY TO MILWAUKEE", "3 WEEKS OF CHECKING", "EVERY LINE: CORRECT"][sum(t >= T(i) for i in (14, 15))], WHITE, 880, 64)
        if t >= T(15): burst(d, 540, 1150, 1.1, "CORRECT")
    elif k == 'money':
        d = CL(img, 320, 0.6, mouth='laugh', arm_up=True)
        if t < T(18):
            d.rectangle((560, 1250, 1020, 1450), fill=(230, 245, 230), outline=BK, width=6); text(d, (790, 1310), "PAY TO: CARIS LEVERT", F(FA, 32), fill=BK, stroke=0); text(d, (790, 1390), "$1,000,000", F(FA, 60), fill=(20, 120, 50), stroke=0)
            label(d, "UNIVERSITIES CALLING" if t < T(17) else "A MILLION DOLLAR PRIZE", WHITE, 880, 78)
        else:
            for i in range(4): d.rounded_rectangle((600 + (i % 2) * 210, 1350 + (i // 2) * 160, 780 + (i % 2) * 210, 1460 + (i // 2) * 160), 20, fill=[(240, 240, 240), CR][i % 2], outline=BK, width=5)
            label(d, "NEW SHOES FOR THE WHOLE TEAM", WHITE, 880, 70)
    elif k == 'rep':
        d.line((780, 1250, 640, 1350), fill=BK, width=10); d.ellipse((610, 1320, 670, 1380), fill=(60, 60, 70)); d = P(img, 'rep', 820, 0.5, fb=1900, mouth='o')
        d = CL(img, 300, 0.58, mouth='smug'); bubble(d, 820, 1000, 420, 100, "ABOUT THOSE PRIMES...", 40); label(d, "NO MORE JUMP SHOT QUESTIONS", WHITE, 880, 70)
    elif k == 'tax':
        d = P(img, 'bk', 800, 0.56, mouth='o'); d.rectangle((900, 1350, 1020, 1500), fill=WHITE, outline=BK, width=4); text(d, (960, 1390), "TAXES", F(FA, 30), fill=BK, stroke=0)
        d = CL(img, 300, 0.58, mouth='smile'); label(d, "TEAMMATES NEED TAX HELP", WHITE, 880, 76)
    elif k == 'dbl':
        d = CL(img, 540, 0.58, mouth='smug'); d = P(img, 'op', 230, 0.52, fb=1900, mouth='o', eyes='wide'); d = P(img, 'op2', 850, 0.52, fb=1900, mouth='o', eyes='wide')
        label(d, "DOUBLE TEAMED. JUST IN CASE.", WHITE, 880, 72)
    elif k == 'plays':
        wb(d, 760, 1250, eq=["X = 3i", "PICK AND ROLL", "( i ) ( i )", "SCORE = 2 + 3i"]); d = CL(img, 260, 0.58, mouth='smug', arm_up=True)
        label(d, "PLAYS WITH IMAGINARY NUMBERS" if t < T(23) else "AND SOMEHOW, THEY WORKED", WHITE, 880, 70)
        if t >= T(23): burst(d, 760, 1600, 1.1, "SWISH")
    elif k == 'xmas':
        if t < T(24) + 3.5: wb(d, 540, 1250, 420, 230); text(d, (540, 950), "MOST FAMOUS WHITEBOARD ON EARTH", F(FA, 44), fill=(255, 200, 60), stroke=5)
        else: board(d, [("BUCKS OFFENSE:", WHITE), ("NOBODY UNDERSTANDS IT", (120, 220, 140))], 1000)
    elif k == 'outro':
        d = CL(img, 540, 0.6, mouth='smug'); vote2(d, "SHOULD CARIS LEVERT START?", "YES", "NO")
