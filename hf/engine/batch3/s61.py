T = lambda i: SENT[i][0]
NR = (170, 0, 0); NG = (179, 153, 93)
CHARS['bp'] = player('13', (238, 205, 180), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(150, 110, 70), trim=NG)
CHARS['cm'] = player('23', (232, 198, 172), NR, numcol=WHITE, stroke=NG, pants=NG, hair=(90, 60, 35), style='swoop', beard='stubble', trim=NG)
CHARS['ksh'] = coach((232, 196, 170), (30, 30, 30), hair=(60, 45, 30))
CHARS['df'] = player('55', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), big=True, beard='full')
CHARS['df2'] = player('91', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), big=True, beard='full', hair=(120, 80, 40))
SCENES = [dict(k='intro', t=0.0, title='THE THIRD NIPPLE'), dict(k='bio', t=T(1), title='THE QB'), dict(k='mirror', t=T(6), title='ONE MORNING'),
 dict(k='notice', t=T(9), title='THE RB'), dict(k='pinch', t=T(11), title='THE PINCH'), dict(k='every', t=T(15), title='EVERY PLAY'),
 dict(k='kyle', t=T(20), title='THE PLAY CALL'), dict(k='def', t=T(21), title='COUNTERMEASURES'), dict(k='off', t=T(23), title='THE DEFENSE'),
 dict(k='win', t=T(25), title='THE PLAYBOOK'), dict(k='mr', t=T(27), title='MR IRRELEVANT'), dict(k='outro', t=T(29), title='YOU DECIDE')]
FIELD = stadium(NR, NG)
BG = {k: FIELD for k in ['intro', 'bio', 'notice', 'pinch', 'every', 'kyle', 'off', 'win', 'mr', 'outro']}
BG['mirror'] = grad((200, 220, 230), (150, 170, 185)); BG['def'] = lockerroom((140, 20, 20))
def bump(d, cx, fb, sc, t=0, cup=False):
    x, y, S = sp(cx, fb, sc, 450, 640); r = 46 * S
    d.ellipse((x - r * 1.6, y - r * 1.6, x + r * 1.6, y + r * 1.6), fill=NR, outline=(20, 20, 20), width=max(2, int(4 * S)))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 140, 150), outline=(150, 60, 80), width=max(2, int(4 * S)))
    if cup: d.polygon([(x - r * 2, y - r * 1.4), (x + r * 2, y - r * 1.4), (x + r * 1.5, y + r * 1.6), (x - r * 1.5, y + r * 1.6)], fill=(230, 235, 245), outline=(120, 120, 140)); d.line((x - r * 2.6, y, x + r * 2.6, y), fill=(200, 200, 200), width=int(14 * S))
    return x, y, S
def pinch(d, x, y, S, t):
    o = abs(math.sin(t * 8)) * 12 * S
    for s in (-1, 1): d.rounded_rectangle((x + 40 * S, y + s * (14 * S + o) - 12 * S, x + 160 * S, y + s * (14 * S + o) + 12 * S), int(10 * S), fill=(232, 198, 172), outline=(20, 20, 20), width=3)
def honk(d, x, y, t, size=80):
    text(d, (x + math.sin(t * 30) * 6, y), "HONK!", F(FL, size + int(abs(math.sin(t * 14)) * 10)), fill=(255, 220, 0), stroke=10)
def BP(img, x, sc=0.62, fb=None, t=0, cup=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'bp', x, sc, fb=fb, **kw); return d, bump(d, x, fb, sc, t, cup)
def duo(img, t, sc=0.62, h=True, cup=False):
    d = P(img, 'cm', 800, sc, angle=-8, mouth='laugh', eyes='side_l'); d, (x, y, S) = BP(img, 380, sc, t=t, cup=cup, mouth='o', eyes='wide'); pinch(d, x, y, S, t)
    if h: honk(d, 540, 1030, t)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        if t < 2.4: d, _ = BP(img, 540, 0.7, t=t, mouth='o', eyes='wide'); label(d, "BROCK PURDY: 3 NIPPLES", WHITE, 960, 76)
        else: d = duo(img, t, 0.66); label(d, "MCCAFFREY: ADDICTED", NG, 880, 80)
    elif k == 'bio':
        d, _ = BP(img, 770, mouth='smile') if False else (P(img, 'bp', 770, mouth='smile'), None)
        card(d, t, [(T(1), "BROCK PURDY"), (T(2), "49ERS QB"), (T(3), "#13"), (T(4), "MR. IRRELEVANT"), (T(5), "THE LAST PICK")], hl=NG, size=46, gap=74)
    elif k == 'mirror':
        d = P(img, 'bp', 540, 1.3, fb=FB + 500, mouth='o' if t >= T(7) else 'flat', eyes='wide' if t >= T(7) else 'sleep')
        pts = chest_skin(d, 540, FB + 500, 1.3, (238, 205, 180))
        if t >= T(7):
            x, y, S = sp(540, FB + 500, 1.3, 450, 720); r = (14 if t < T(8) else 24) * S; d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 90, 80)); d.ellipse((x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2), outline=(255, 220, 0), width=8)
        label(d, step(t, [(T(6), "ONE MORNING..."), (T(7), "RIGHT IN THE MIDDLE"), (T(8), "SLIGHTLY BIGGER")]), WHITE, 880, 80)
    elif k == 'notice':
        d = P(img, 'cm', 800, 0.6, mouth='flat' if t < T(10) else 'o', eyes='normal' if t < T(10) else 'side_l'); d, _ = BP(img, 340, 0.6, t=t, mouth='smile', eyes='side_r')
        label(d, "NOBODY WILL NOTICE" if t < T(10) else "MCCAFFREY NOTICES", WHITE, 960, 80)
    elif k == 'pinch':
        d = duo(img, t, 0.66, h=t >= T(12))
        label(d, step(t, [(T(11), "*PINCH*"), (T(12), "HONK"), (T(13), "IT HONKS"), (T(14), "LIKE A CLOWN HORN")]), WHITE, 880, 84)
    elif k == 'every':
        d = duo(img, t, 0.6, h=t >= T(17)); label(d, "EVERY HANDOFF" if t < T(18) else "EVERY HUDDLE", WHITE, 880, 84)
    elif k == 'kyle':
        d = P(img, 'ksh', 540, 0.66, mouth='yell', eyes='angry', headset=True)
        for i in range(5): honk(d, 160 + i * 190, 1100 + (i % 2) * 120, t + i, 50)
        label(d, "SHANAHAN: CAN'T HEAR", WHITE, 880, 76)
    elif k == 'def':
        if t < T(22): d, _ = BP(img, 540, 0.7, t=t, cup=True, mouth='smug'); label(d, "TAPED A CUP OVER IT", WHITE, 960, 80)
        else:
            d = P(img, 'cm', 540, 0.7, mouth='laugh', eyes='angry', arm_up=True); x, y, S = sp(540, FB, 0.7, 600, 290)
            d.line((x - 30, y + 60, x + 20, y - 90), fill=(130, 130, 140), width=16); d.line((x + 30, y + 60, x - 10, y - 90), fill=(130, 130, 140), width=16); d.ellipse((x - 20, y - 10, x + 20, y + 30), fill=(200, 40, 40))
            label(d, "MCCAFFREY BRINGS PLIERS", NG, 960, 76)
    elif k == 'off':
        for x, kk in ((230, 'df'), (540, 'df2'), (850, 'df')): d = P(img, kk, x, 0.52, angle=-15, mouth='o', eyes='wide')
        if t >= T(24):
            for k_ in range(9): flag(d, 120 + k_ * 105, 1050, t, k_)
            board(d, [("OFFSIDES x9", (255, 220, 0))], y0=860, w=560)
        else: honk(d, 540, 1020, t); label(d, "THEY THINK IT'S THE SNAP", WHITE, 880, 70)
    elif k == 'win':
        if t < T(26): board(d, [("49ERS WIN BY 30", NG)], y0=860, w=700); d = duo(img, t, 0.6, h=False)
        else:
            d = P(img, 'ksh', 330, 0.6, mouth='smug', headset=True); d.rounded_rectangle((560, 1250, 1000, 1700), 20, fill=WHITE, outline=(20, 20, 20), width=8)
            text(d, (780, 1320), "PLAYBOOK", F(FL, 50), fill=NR, stroke=0); text(d, (780, 1450), "PLAY 1:", F(FL, 44), fill=(20, 20, 20), stroke=0); text(d, (780, 1540), "HONK", F(FL, 70), fill=(20, 20, 20), stroke=0)
    elif k == 'mr':
        d, _ = BP(img, 540, 0.7, t=t, mouth='smug')
        board(d, [("MR IRRELEVANT", WHITE)] + ([("3 NIPPLES", (240, 140, 150))] if t >= T(28) else []), y0=860, w=620)
    elif k == 'outro':
        d = duo(img, t, 0.5, h=False); vote(d, "PINCH IT IF IT WON THE GAME?")
