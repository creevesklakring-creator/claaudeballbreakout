T = lambda i: SENT[i][0]
LB = (0, 118, 182); LS = (176, 183, 188); BK = (20, 20, 20)
CHARS['jg'] = player('16', (238, 205, 182), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(170, 130, 80), style='short', trim=LS)
CHARS['dc'] = coach((235, 195, 172), LB, hair=(120, 95, 70), style='short', beard='mustache', pants=(40, 40, 45))
CHARS['pr'] = player('97', (110, 72, 50), (24, 48, 40), numcol=WHITE, stroke=(255, 184, 28), pants=(255, 184, 28), hair=(20, 15, 10), style='short', big=True)
CHARS['pr2'] = player('55', (220, 185, 160), (24, 48, 40), numcol=WHITE, stroke=(255, 184, 28), pants=(255, 184, 28), hair=(110, 75, 40), style='short', beard='full', big=True)
CHARS['ol'] = player('77', (225, 190, 165), LB, numcol=WHITE, stroke=BK, pants=LS, hair=(90, 60, 35), style='short', beard='full', big=True, trim=LS)
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
SCENES = [dict(k='intro', t=0.0, title='BUTT LASERS'), dict(k='rush', t=T(1), title='THE PACKERS GAME'), dict(k='zap1', t=T(5), title='IT HAPPENED'),
 dict(k='silent', t=T(8), title='THE STADIUM'), dict(k='again', t=T(10), title='AGAIN'), dict(k='line', t=T(17), title='THE O LINE'),
 dict(k='censor', t=T(19), title='THE BROADCAST'), dict(k='blitz', t=T(20), title='THE BLITZ'), dict(k='mirror', t=T(25), title='THE MIRROR'),
 dict(k='season', t=T(26), title='END OF THE SEASON'), dict(k='outro', t=T(28), title='YOU DECIDE')]
FLD = stadium(LB, LS); BG = {s['k']: FLD for s in SCENES}
def BACKG(img, x, sc=0.6, t=0, fire=False, ang=0):
    d = backview(img, 'jg', x, FB, sc, t=t, sag=1.0, censor=True)
    if fire:
        bx, by, S = sp(x, FB, sc, 450, 860); L = 900; a = math.radians(ang)
        ex, ey = bx + math.cos(a) * L, by + math.sin(a) * L
        d.line((bx, by, ex, ey), fill=(255, 60, 60), width=max(14, int(44 * S))); d.line((bx, by, ex, ey), fill=(255, 220, 220), width=max(5, int(16 * S)))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'pr', 150, 0.5, fb=1880, mouth='o', eyes='wide'); BACKG(img, 620, 0.58, t=t, fire=True, ang=180); d = ImageDraw.Draw(img); label(d, "JARED GOFF", WHITE, 880, 96)
    elif k == 'rush':
        if t < T(2): d = P(img, 'jg', 540, 0.6, mouth='smile'); label(d, "LIONS VS. PACKERS", WHITE, 880, 90)
        else:
            d = P(img, 'jg', 540, 0.56, mouth='o' if t >= T(3) else 'flat', eyes='wide' if t >= T(3) else 'normal')
            for i, (key, x) in enumerate((('pr', 150), ('pr2', 930))): xx = x + (540 - x) * min(0.45, (t - T(2)) * 0.08); P(img, key, xx, 0.5, fb=1880, mouth='angry')
            d = ImageDraw.Draw(img); label(d, "FOUR DEFENDERS" if t < T(3) else ("HE PANICS" if t < T(4) else "HE CLENCHES"), WHITE, 880, 90)
    elif k == 'zap1':
        on = t >= T(6); d = BACKG(img, 680, 0.6, t=t, fire=on, ang=180); P(img, 'pr', 220, 0.52, fb=1880, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        if t >= T(7): burst(d, 260, 1300, 0.9, "ZAP!", (255, 120, 120))
        label(d, "THEN IT HAPPENED" if t < T(6) else "A BRIGHT RED LASER", WHITE, 880, 88)
    elif k == 'silent':
        if t < T(9): d = P(img, 'pr', 540, 0.6, mouth='o', eyes='wide', fb=FB - int(abs(math.sin(t * 8)) * 30)); label(d, "SPINNING LIKE A TOP", WHITE, 880, 84)
        else: d = P(img, 'dc', 540, 0.62, mouth='laugh', arm_up=True); label(d, "DAN CAMPBELL CHEERS", WHITE, 880, 84)
    elif k == 'again':
        if t < T(13): d = P(img, 'jg', 540, 0.62, mouth='o', eyes='wide'); label(d, "HE DIDN'T KNOW HE COULD DO THAT" if t < T(11) else ("BUT HE COULD" if t < T(12) else "AND AGAIN"), WHITE, 880, 74)
        else:
            ang = [180, 200, 160][int((t - T(13)) * 2) % 3]; d = BACKG(img, 700, 0.58, t=t, fire=True, ang=ang); P(img, 'pr2', 220, 0.5, fb=1880, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
            if t >= T(14): text(d, (300, 1080), "ZAP!", F(FA, 100), fill=(255, 80, 80), stroke=8)
            else: label(d, "TURN. BEND. FIRE.", WHITE, 880, 90)
    elif k == 'line':
        d = BACKG(img, 540, 0.58, t=t); P(img, 'ol', 170, 0.48, fb=1880, mouth='o'); P(img, 'ol', 910, 0.48, fb=1880, mouth='o'); d = ImageDraw.Draw(img)
        label(d, "THE LINE STOPS BLOCKING" if t < T(18) else "THEY GET OUT OF THE WAY", WHITE, 880, 76)
    elif k == 'censor':
        d.rounded_rectangle((60, 940, 1020, 1840), 16, outline=(220, 30, 40), width=10); text(d, (170, 990), "LIVE", F(FA, 50), fill=(220, 30, 40), stroke=0)
        d = BACKG(img, 540, 0.58, t=t, fire=True, ang=180); label(d, "CENSOR BAR ON EVERY SNAP", WHITE, 880, 76)
    elif k == 'blitz':
        if t < T(21): d = P(img, 'dc', 540, 0.6, mouth='smug'); label(d, "DEFENSES TRY EVERYTHING", WHITE, 880, 78)
        elif t < T(23): d = BACKG(img, 700, 0.58, t=t, fire=t >= T(22), ang=180); P(img, 'pr', 220, 0.5, fb=1880, mouth='angry'); d = ImageDraw.Draw(img); label(d, "FROM THE FRONT: HE SPINS", WHITE, 880, 76)
        else: d = BACKG(img, 300, 0.58, t=t, fire=t >= T(24), ang=0); P(img, 'pr2', 880, 0.5, fb=1880, mouth='angry'); d = ImageDraw.Draw(img); label(d, "FROM THE SIDE: SIDEWAYS", WHITE, 880, 76)
    elif k == 'mirror':
        d = BACKG(img, 760, 0.56, t=t, fire=True, ang=180); P(img, 'pr2', 230, 0.5, fb=1880, mouth='smug'); d = ImageDraw.Draw(img); mirror(d, 340, 1330, 1.0)
        d.line((340, 1330, 700, 980), fill=(255, 60, 60), width=14); burst(d, 760, 1000, 1.1, "BOOM!", (255, 160, 60)); label(d, "THE SCOREBOARD EXPLODES", WHITE, 880, 72)
    elif k == 'season':
        d = P(img, 'jg', 540, 0.6, mouth='laugh', arm_up=True)
        if t < T(27): counter(d, "SACKS ALL SEASON: 0", (255, 90, 90), 1000)
        else: P(img, 'ref', 860, 0.48, fb=1880, mouth='yell', arm_up=True); d = ImageDraw.Draw(img); board(d, [("NEW PENALTY", WHITE), ("ILLEGAL USE OF THE REAR", (255, 200, 60))], 900)
    elif k == 'outro':
        d = BACKG(img, 540, 0.6, t=t, fire=True, ang=180); vote2(d, "WHAT HAPPENS IN THE SUPER BOWL?", "BIGGER LASER", "MISSILES")
