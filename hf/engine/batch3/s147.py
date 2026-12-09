T = lambda i: SENT[i][0]
exec(open('/home/claude/batch3/poo.py').read())
RB = (0, 53, 148); RG = (255, 209, 0); BK = (20, 20, 20)
CHARS['sm'] = coach((238, 205, 185), RB, hair=(115, 80, 50), style='short', pants=(40, 40, 50))
CHARS['kw'] = player('23', (100, 66, 45), RB, numcol=RG, stroke=BK, pants=RG, hair=(25, 18, 12), style='short', trim=RG)
CHARS['pn'] = player('12', (170, 115, 80), RB, numcol=RG, stroke=BK, pants=RG, hair=(25, 18, 12), style='short', beard='mustache', trim=RG)
CHARS['ms'] = player('9', (236, 200, 178), RB, numcol=RG, stroke=BK, pants=RG, hair=(100, 70, 45), style='short', beard='full', trim=RG)
CHARS['mg'] = player('95', (85, 55, 38), RB, numcol=RG, stroke=BK, pants=RG, hair=(20, 15, 10), style='short', beard='full', big=True, trim=RG)
CHARS['op'] = player('54', (225, 190, 165), (0, 34, 68), numcol=WHITE, stroke=BK, pants=(105, 190, 40), hair=(90, 60, 35), style='short', beard='full', trim=(105, 190, 40))
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='THE POOP THROWER'), dict(k='prac', t=T(1), title='RAMS PRACTICE'), dict(k='calm', t=T(3), title='SEAN MCVAY'),
 dict(k='throw', t=T(5), title='THE THROW'), dict(k='look', t=T(8), title='KYREN WILLIAMS'), dict(k='quote', t=T(12), title='THE LESSON'),
 dict(k='style', t=T(13), title='THE NEW STYLE'), dict(k='puka', t=T(20), title='PUKA NACUA'), dict(k='staff', t=T(21), title='MATTHEW STAFFORD'),
 dict(k='gear', t=T(24), title='NEW EQUIPMENT'), dict(k='mg', t=T(26), title='MYLES GARRETT'), dict(k='focus', t=T(27), title='LOCKED IN'),
 dict(k='zoo', t=T(30), title='THE SIDELINE'), dict(k='fans', t=T(31), title='THE FRONT ROW'), dict(k='best', t=T(32), title='MIDSEASON'), dict(k='outro', t=T(33), title='YOU DECIDE')]
FLD = stadium(RB, RG); BG = {s['k']: FLD for s in SCENES}
def KW(img, x, sc=0.6, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; dread_hair(ImageDraw.Draw(img), x, fb, sc, t, length=230, n=11, col=(28, 20, 12)); return P(img, 'kw', x, sc, fb=fb, **kw)
def SM(img, x, sc=0.6, **kw): return P(img, 'sm', x, sc, headset=True, **kw)
def visor(d, x, sc):
    hx, hy, S = sp(x, FB, sc, 450, 250); d.rounded_rectangle((hx - 120 * S, hy - 10 * S, hx + 120 * S, hy + 50 * S), int(14 * S), fill=(40, 40, 45), outline=BK, width=4)
def umbrella(d, x, y, col):
    d.pieslice((x - 120, y - 100, x + 120, y + 100), 180, 360, fill=col, outline=BK, width=5); d.line((x, y, x, y + 160), fill=BK, width=6)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = SM(img, 300, 0.56, mouth='smug'); d = KW(img, 790, 0.56, t=t, mouth='o', eyes='wide')
        hx, hy, S = sp(300, FB, 0.56, 640, 560); throw(d, hx, hy, *head(790, 0.56), t, 1.5, 0.8, 0.6)
        label(d, "SEAN MCVAY THROWS POOP", WHITE, 880, 74)
    elif k == 'prac':
        if t < T(2): d = KW(img, 540, 0.62, t=t, mouth='smile'); label(d, "RAMS PRACTICE", WHITE, 880, 100)
        else:
            d = KW(img, 540, 0.62, t=t, mouth='o', eyes='wide'); f = min(1, (t - T(2)) / 1.2); ball(img, 600 + f * 300, 1300 + f * 450, 1.0, f * 500); d = ImageDraw.Draw(img)
            label(d, "NUMBER 23 FUMBLES", WHITE, 880, 90)
    elif k == 'calm':
        d = SM(img, 540, 0.62, mouth='flat'); label(d, "HE DID NOT YELL" if t < T(4) else "HEADSET STAYS ON", WHITE, 880, 90)
    elif k == 'throw':
        if t < T(5) + 2.0:
            bench(d, 1560); d = SM(img, 540, 0.6, fb=1500, mouth='smug'); d.rectangle((40, 1560, 1040, 1920), fill=(60, 60, 70), outline=BK, width=6)
            label(d, "BEHIND THE BENCH...", WHITE, 880, 90)
        else:
            d = SM(img, 260, 0.52, fb=1880, mouth='smug'); d = KW(img, 800, 0.56, t=t, mouth='o' if t >= T(6) else 'smile', eyes='wide' if t >= T(6) else 'normal')
            hx, hy, S = sp(260, 1880, 0.52, 640, 560); hit = throw(d, hx, hy, *head(800, 0.56), t, T(5) + 2.2, 0.9, 0.7)
            if t >= T(7): burst(d, 540, 1050, 1.3, "SPLAT")
            else: label(d, "RIGHT IN THE HELMET" if hit else "INCOMING", WHITE, 880, 90)
    elif k == 'look':
        d = KW(img, 540, 0.62, t=t, mouth='o', eyes='wide'); splat(d, *head(540, 0.62), 0.9); stink(d, 540, 1000, t)
        label(d, ["PRACTICE STOPS", "HE LOOKS DOWN", "IT WAS POOP.", "MCVAY'S POOP."][sum(t >= T(i) for i in (9, 10, 11))], WHITE, 880, 90)
    elif k == 'quote':
        d = SM(img, 540, 0.62, mouth='smile'); bubble(d, 540, 990, 560, 120, "PROTECT THE\nFOOTBALL.", 56)
    elif k == 'style':
        if t < T(14): board(d, [("THE NEW", WHITE), ("COACHING STYLE", RG)], 960)
        else:
            q = [(14, "DROPPED PASS?"), (16, "WRONG ROUTE?"), (18, "MISSED BLOCK?")]; cur = [s for i, s in q if t >= T(i)][-1]
            n = sum(t >= T(i) for i in (15, 17, 19)); [splat(d, 260 + (i % 3) * 280, 1450 + (i // 3) * 200, 1.4) for i in range(n + (1 if t >= T(19) + 0.4 else 0))]
            label(d, cur, WHITE, 880, 90)
            if t >= T(19): burst(d, 540, 1150, 1.2, "DOUBLE SPLAT")
            elif any(T(i) <= t < T(i) + 0.9 for i in (15, 17)): burst(d, 540, 1150, 1.1, "SPLAT")
    elif k == 'puka':
        d = P(img, 'pn', 540, 0.62, mouth='o', eyes='wide'); throw(d, 1100, 900, *chest(540, 0.62), t, T(20) + 1.6, 0.7, 0.7)
        label(d, "WRONG WAY ON A SLANT" if t < T(20) + 2.3 else "RIGHT IN THE NUMBERS", WHITE, 880, 80)
    elif k == 'staff':
        d = P(img, 'ms', 700, 0.6, mouth='o' if t < T(23) else 'laugh', eyes='wide' if t < T(23) else 'normal')
        if t < T(22): text(d, (540, 880), "INTERCEPTION", F(FA, 80), fill=(255, 120, 100), stroke=8); throw(d, -50, 1200, *head(700, 0.6), t, T(21) + 3.2, 1.6, 0.6, 500)
        elif t < T(23): splat(d, *head(700, 0.6), 0.8); label(d, "FROM 40 YARDS. A PERFECT SPIRAL.", WHITE, 880, 60)
        else: splat(d, *head(700, 0.6), 0.8); bubble(d, 540, 990, 560, 120, "BEST THROW I'VE\nSEEN ALL WEEK", 50)
    elif k == 'gear':
        if t < T(25):
            for i in range(6): d.rounded_rectangle((260 + (i % 3) * 200, 1500 - (i // 3) * 90, 420 + (i % 3) * 200, 1580 - (i // 3) * 90), 14, fill=WHITE, outline=BK, width=5)
            label(d, "EXTRA TOWELS. EVERYWHERE.", WHITE, 880, 74)
        else: d = P(img, 'pn', 540, 0.62, mouth='flat'); visor(d, 540, 0.62); label(d, "VISORS. JUST IN CASE.", WHITE, 880, 84)
    elif k == 'mg':
        d = P(img, 'mg', 540, 0.62, mouth='flat', eyes='wide'); sweat(d, 540, FB, 0.62, t); counter(d, "MISTAKES: 0", (80, 230, 120), 900)
        if t >= T(26) + 2.5: label(d, "TOO SCARED", WHITE, 1080, 80)
    elif k == 'focus':
        d = SM(img, 540, 0.6, mouth='smug')
        if t < T(28): label(d, "MOST FOCUSED TEAM IN FOOTBALL", WHITE, 880, 64)
        else: counter(d, "DROPS: 0" if t < T(29) else "OFFSIDES: 0", (80, 230, 120), 900)
    elif k == 'zoo':
        d = P(img, 'op', 540, 0.62, mouth='o', eyes='wide'); stink(d, 300, 1300, t); stink(d, 800, 1250, t + 0.4)
        label(d, "WHY DOES IT SMELL LIKE A ZOO?", WHITE, 880, 64)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.42, fb=1900, mouth='smile')
        d = ImageDraw.Draw(img)
        for i, x in enumerate((220, 540, 860)): umbrella(d, x, 1260, [RB, RG, (220, 40, 50)][i])
        label(d, "FRONT ROW BRINGS UMBRELLAS", WHITE, 880, 70)
    elif k == 'best':
        if t < T(32) + 3.0: counter(d, "FEWEST PENALTIES IN THE NFL", RG, 1000)
        else: d = SM(img, 540, 0.62, mouth='laugh', arm_up=True); turd(d, 760, 1060, 0.7); label(d, "BEST ARM ON THE STAFF", WHITE, 880, 80)
    elif k == 'outro':
        d = SM(img, 540, 0.6, mouth='smug', arm_up=True); turd(d, 750, 1080, 0.7); vote2(d, "SHOULD EVERY COACH THROW IT?", "YES", "NO")
