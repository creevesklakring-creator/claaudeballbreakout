T = lambda i: SENT[i][0]
CB = (0, 133, 202); PB = (16, 24, 32); BK = (20, 20, 20); SV = (191, 192, 191); BS = (192, 140, 100); TS_ = (200, 150, 112); PK = (236, 160, 165)
CHARS['by'] = player('9', BS, PB, numcol=WHITE, stroke=CB, pants=SV, hair=(22, 16, 12), style='short', beard='stubble', trim=CB)
CHARS['bs'] = civ(BS, hair=(22, 16, 12), style='short', beard='stubble', outfit='suit')
CHARS['tt'] = player('82', TS_, PB, numcol=WHITE, stroke=CB, pants=SV, hair=(22, 16, 12), style='short', beard='stubble', big=True, trim=CB)
CHARS['dc'] = coach((222, 180, 148), PB, hair=(40, 30, 22), style='short', beard='stubble')
CHARS['r1'] = civ((235, 200, 175), hair=(150, 100, 55), style='swoop', outfit='shirt'); CHARS['r2'] = dict(civ((125, 82, 58), hair=(20, 15, 10), style='short', outfit='polo'), glasses=True); CHARS['r3'] = civ((205, 160, 125), hair=(50, 40, 32), style='short', beard='full', outfit='shirt')
CHARS['fan'] = civ((228, 190, 165), hair=(110, 75, 45), style='short', outfit='suit'); CHARS['fan2'] = civ((115, 76, 52), hair=(20, 15, 10), style='short', outfit='suit')
for k_ in ('bs', 'fan', 'fan2'): CHARS[k_]['tie'] = (28, 28, 36)
SCENES = [dict(k='intro', t=0.0, title='THE NECKTIE'), dict(k='win', t=T(1), title='A BIG WIN'), dict(k='need', t=T(2), title='NO TIE'), dict(k='tt', t=T(3), title='TOMMY TREMBLE'),
 dict(k='jar', t=T(4), title='THE JAR'), dict(k='long', t=T(6), title='THE CORD'), dict(k='light', t=T(7), title='HIS COLOR'), dict(k='knot', t=T(9), title='FULL WINDSOR'),
 dict(k='pod', t=T(11), title='THE PODIUM'), dict(k='reps', t=T(12), title='THE REPORTERS'), dict(k='one', t=T(14), title='ONE QUESTION'), dict(k='tom', t=T(15), title='THE ANSWER'),
 dict(k='drip', t=T(17), title='HOT LIGHTS'), dict(k='snap', t=T(18), title='THE SNAPBACK'), dict(k='four', t=T(19), title='THE NEXT SUNDAY'), dict(k='off', t=T(20), title='LUCKY TIE'),
 dict(k='wed', t=T(21), title='DAVE CANALES'), dict(k='store', t=T(22), title='THE TEAM STORE'), dict(k='bow', t=T(23), title='BY CHRISTMAS'), dict(k='hosp', t=T(24), title='THE PHONE CALL'), dict(k='outro', t=T(26), title='YOU DECIDE')]
ST = stadium(CB, PB); LR = lockerroom(CB); PR = podium_bg((40, 40, 50), (0, 85, 130))
BG = {s['k']: (ST if s['k'] in ('win', 'four', 'intro') else LR if s['k'] in ('need', 'tt', 'jar', 'long', 'light', 'knot', 'off', 'wed', 'store') else PR) for s in SCENES}
def rope(d, pts, S, t=0):
    d.line(pts, fill=(120, 55, 65), width=max(5, int(46 * S)), joint='curve'); d.line(pts, fill=PK, width=max(3, int(34 * S)), joint='curve'); d.line([(x + math.sin(i * 1.1) * 9 * S, y) for i, (x, y) in enumerate(pts)], fill=(150, 90, 170), width=max(2, int(8 * S)))
def tie(d, x, sc, fb=None, t=0, snap=0.0):
    fb = FB if fb is None else fb; a, b, S = sp(x, fb, sc, 450, 590); w = math.sin(t * 4) * 6 * S
    if snap > 0: pts = [(a + math.sin(q * 3.1) * 70 * S, b + 30 * S - q * 190 * S * snap) for q in [i / 10 for i in range(11)]]
    else: pts = [(a + math.sin(q * 5 + t * 2) * 9 * S + w * q, b + 24 * S + q * 265 * S) for q in [i / 14 for i in range(15)]]
    rope(d, pts, S); ex, ey = pts[-1]; d.ellipse((ex - 26 * S, ey - 20 * S, ex + 26 * S, ey + 24 * S), fill=PK, outline=(120, 55, 65), width=max(2, int(5 * S)))
    d.ellipse((ex - 26 * S, ey - 90 * S, ex - 10 * S, ey - 56 * S), fill=WHITE)
    d.polygon([(a - 44 * S, b - 22 * S), (a + 44 * S, b - 22 * S), (a + 28 * S, b + 42 * S), (a - 28 * S, b + 42 * S)], fill=PK, outline=(120, 55, 65)); d.line((a - 20 * S, b - 8 * S, a + 14 * S, b + 30 * S), fill=(120, 55, 65), width=max(2, int(5 * S)))
def bow(d, x, sc):
    a, b, S = sp(x, FB, sc, 450, 600)
    for s_ in (-1, 1): d.polygon([(a, b), (a + s_ * 110 * S, b - 58 * S), (a + s_ * 96 * S, b), (a + s_ * 110 * S, b + 58 * S)], fill=(190, 120, 105), outline=(90, 45, 40))
    d.ellipse((a - 24 * S, b - 24 * S, a + 24 * S, b + 24 * S), fill=(165, 95, 85), outline=(90, 45, 40), width=4)
def BY(img, x, sc=0.6, suit=True, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'bs' if suit else 'by', x, sc, fb=fb, **kw); curly_top(d, x, fb, sc, col=(26, 19, 14), n=13, rows=2); return d
def TT(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'tt', x, sc, fb=fb, **kw); curly_top(d, x, fb, sc, col=(26, 19, 14), n=14, rows=2); return d
def jar(d, x, y, s=1.0):
    d.rounded_rectangle((x - 90 * s, y - 130 * s, x + 90 * s, y + 110 * s), int(24 * s), fill=(205, 228, 238), outline=(60, 80, 90), width=7); d.rectangle((x - 80 * s, y - 165 * s, x + 80 * s, y - 125 * s), fill=(200, 165, 70), outline=BK, width=5)
    for i in range(4): d.ellipse((x - 60 * s, y - 90 * s + i * 42 * s, x + 60 * s, y - 30 * s + i * 42 * s), outline=PK, width=int(15 * s))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = BY(img, 540, 0.64, mouth='smug'); tie(d, 540, 0.64, t=t); label(d, "BRYCE YOUNG'S NEW TIE", WHITE, 880, 84)
    elif k == 'win': d = BY(img, 330, 0.58, suit=False, mouth='laugh', arm_up=True); d = TT(img, 780, 0.58, mouth='laugh', arm_up=True); label(d, "A BIG PANTHERS WIN", WHITE, 880, 84)
    elif k == 'need':
        d = BY(img, 540, 0.62, mouth='o', eyes='wide'); a, b, S = sp(540, FB, 0.62, 450, 560); d.polygon([(a - 60 * S, b), (a, b + 150 * S), (a + 60 * S, b)], fill=WHITE); d.rectangle((a - 26 * S, b + 60 * S, a + 26 * S, b + 252 * S), fill=(28, 28, 36)); d.polygon([(a - 50 * S, b), (a, b + 130 * S), (a + 50 * S, b)], fill=WHITE); label(d, "LEFT HIS TIE AT HOME", WHITE, 880, 84)
    elif k == 'tt': d = TT(img, 540, 0.62, mouth='smug'); bubble(d, 540, 990, 560, 100, "I HAVE SOMETHING", 54)
    elif k == 'jar':
        n = int(t >= T(5)); d = TT(img, 340, 0.58, mouth='smile'); jar(d, 760, 1520, 1.5); label(d, ["A MASON JAR", "SAVED HIS ENTIRE LIFE"][n], WHITE, 880, 84)
    elif k == 'long':
        n = sum(t > T(6) + a for a in (.95, 1.9)); d = TT(img, 200, 0.5, mouth='laugh', arm_up=True); d = BY(img, 890, 0.5, mouth='o', eyes='wide'); rope(d, [(290 + i * 25, 1330 + math.sin(i * .5 + t * 3) * 40 + math.sin(i / 20 * 3.14) * 130) for i in range(21)], 0.9)
        if n == 2:
            for i in range(5): burst(d, 350 + i * 100, 1350 + (i % 2) * 120, 0.22 + .1 * abs(math.sin(t * 5 + i)), "", WHITE)
        label(d, ["IT WAS LONG", "IT WAS PINK", "A LITTLE BIT SHINY"][n], WHITE, 880, 86)
    elif k == 'light':
        n = int(t >= T(8)); d = BY(img, 380, 0.6, mouth='smile', arm_up=True, eyes='up'); a, b, S = sp(380, FB, 0.6, 590, 330); d.ellipse((790, 1080, 1010, 1300), fill=(255, 245, 170), outline=BK, width=5); [d.line((900 + math.cos(q) * 130, 1190 + math.sin(q) * 130, 900 + math.cos(q) * 175, 1190 + math.sin(q) * 175), fill=(255, 245, 170), width=10) for q in (i * .785 for i in range(8))]; rope(d, [(a + i * 11, b + 20 + math.sin(i * .5 + t * 3) * 14 + i * 13) for i in range(16)], 0.8)
        if n: bubble(d, 400, 990, 620, 100, "NICE COLOR ON ME", 52)
        else: label(d, "UP TO THE LIGHT", WHITE, 830, 84)
    elif k == 'knot':
        n = int(t >= T(10)); d = BY(img, 540, 0.64, mouth='smug'); tie(d, 540, 0.64, t=t * (4 if n else 1))
        if n: burst(d, 820, 1500, 1.4, "SQUEAK")
        label(d, ["FULL WINDSOR KNOT", "IT SQUEAKED"][n], WHITE, 880, 86)
    elif k in ('pod', 'tom', 'drip', 'snap', 'bow', 'hosp', 'outro'):
        n16 = k == 'tom' and t >= T(16); sn = 0
        if k == 'snap': q = (t - T(18)) % 1.4; sn = max(0, min(1, (q - .8) / .15)) if q < 1.25 else 0
        hs = k in ('hosp', 'outro'); sc = 0.56 if k == 'outro' else 0.62; fb_ = 1850
        d = BY(img, 540, sc, mouth={'pod': 'smile', 'tom': 'flat' if n16 else 'smug', 'drip': 'smug', 'snap': 'o' if sn else 'flat', 'bow': 'smug', 'hosp': 'flat', 'outro': 'smug'}[k], eyes='wide' if sn else 'normal')
        if k == 'bow' or hs and k == 'hosp': bow(d, 540, sc)
        else: tie(d, 540, sc, t=t, snap=sn)
        podium(d, 540, 1730, (25, 60, 85), 560)
        if k == 'pod': bubble(d, 540, 960, 520, 100, "ANY QUESTIONS?", 56) if t > T(11) + 2 else label(d, "AFTER THE GAME", WHITE, 880, 84)
        elif k == 'tom': label(d, "DEAD SILENCE", WHITE, 880, 88) if n16 else bubble(d, 540, 960, 380, 100, "TOMMY.", 70)
        elif k == 'drip':
            a, b, S = sp(540, FB, sc, 450, 870)
            for i in range(4): q = (t * 1.1 + i / 4) % 1; d.ellipse((a - 12, b - 30 + q * 170, a + 12, b + q * 170), fill=PK, outline=(120, 55, 65), width=3)
            d.polygon([(0, 700), (260, 1200), (420, 1150)], fill=(255, 245, 180)); d.ellipse((-40, 660, 60, 760), fill=WHITE, outline=BK, width=5); label(d, "DRIPPING ON THE MIC", WHITE, 880, 84)
        elif k == 'snap':
            if sn: burst(d, 800, 1330, 1.2, "SLAP")
            label(d, "RIGHT IN THE CHIN", WHITE, 880, 84)
        elif k == 'bow': n = t > T(23) + 2.5; snow(d, t); label(d, "NOW IT'S A BOW TIE" if n else "DRIED OUT AND CURLED UP", WHITE, 880, 82)
        elif k == 'hosp':
            if t < T(25): d.rounded_rectangle((700, 1130, 1010, 1330), 26, fill=WHITE, outline=BK, width=7); text(d, (855, 1190), "HOSPITAL", F(FA, 56), fill=(210, 30, 40), stroke=0); text(d, (855, 1270), "CALLING...", F(FA, 48), fill=BK, stroke=0); label(d, "THEY WANT IT BACK", WHITE, 880, 84)
            else: bubble(d, 540, 960, 660, 100, "AFTER THE PLAYOFFS", 54)
        elif k == 'outro': vote2(d, "STILL TAKE HIM SERIOUSLY?", "YES", "NO")
    elif k in ('reps', 'one'):
        n = int(t >= T(13))
        for i, c_ in enumerate(('r1', 'r2', 'r3')):
            up = k == 'reps' or i == 1; d = P(img, c_, 200 + i * 340, 0.52 if not (k == 'one' and i == 1) else 0.6, mouth='yell' if k == 'reps' and int(t * 4 + i) % 2 else 'o', arm_up=up, eyes='wide')
        if k == 'one': bubble(d, 540, 960, 620, 100, "WHAT IS THAT MADE OF?", 46)
        else: label(d, ["SO MANY QUESTIONS", "ZERO ABOUT FOOTBALL"][n], WHITE, 880, 84)
    elif k == 'four':
        n = t > T(19) + 2.6; d = BY(img, 300, 0.56, suit=False, mouth='laugh', arm_up=True); tie(d, 300, 0.56, t=t); d = TT(img, 790, 0.56, mouth='laugh', arm_up=True); ball(img, 620, 1200, 0.9, ang=-25); d = ImageDraw.Draw(img); counter(d, "2 OF THEM TO TOMMY" if n else "4 TOUCHDOWNS", (120, 230, 120), 850, 740)
    elif k == 'off': d = BY(img, 540, 0.62, suit=False, mouth='flat'); tie(d, 540, 0.62, t=t); label(d, "NOW HE CAN'T TAKE IT OFF", WHITE, 880, 80)
    elif k == 'wed': d = P(img, 'dc', 300, 0.58, mouth='smile'); d = BY(img, 800, 0.58, mouth='flat'); tie(d, 800, 0.58, t=t); bubble(d, 330, 980, 560, 100, "I HAVE A WEDDING", 50)
    elif k == 'store':
        n = t > T(22) + 1.7; d = P(img, 'fan', 250, 0.54, mouth='laugh'); tie(d, 250, 0.54, t=t); d = P(img, 'fan2', 830, 0.54, mouth='laugh'); tie(d, 830, 0.54, t=t + 1)
        if n: d.rounded_rectangle((390, 1560, 690, 1700), 14, fill=(215, 30, 40), outline=BK, width=8); text(d, (540, 1630), "SOLD OUT", F(FA, 72), fill=WHITE, stroke=0)
        label(d, "GONE IN AN HOUR" if n else "OFFICIAL REPLICA TIE", WHITE, 880, 84)
