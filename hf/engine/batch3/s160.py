T = lambda i: SENT[i][0]
exec(open('/home/claude/batch3/poo.py').read())
GB = (29, 66, 138); GG = (255, 199, 44); BK = (20, 20, 20); YLS = (168, 120, 86)
CHARS['yl'] = player('1', YLS, GB, numcol=GG, stroke=BK, pants=GB, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=GG)
CHARS['sk'] = coach((238, 208, 190), (40, 45, 60), hair=(205, 205, 205), style='short', pants=(40, 40, 50))
CHARS['dg'] = player('23', (88, 58, 40), GB, numcol=GG, stroke=BK, pants=GB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=GG)
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['sco'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
CHARS['jan'] = civ((150, 100, 70), hair=(20, 15, 10), style='short', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('yl', 'dg'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE TECHNICAL'), dict(k='rookie', t=T(1), title='ROOKIE SEASON'), dict(k='tech', t=T(3), title='THE CALL'),
 dict(k='calm', t=T(5), title='YAXEL LENDEBORG'), dict(k='fling1', t=T(7), title='THE REFEREE'), dict(k='fling2', t=T(10), title='THE SCORER\'S TABLE'),
 dict(k='look', t=T(13), title='SILENCE'), dict(k='every', t=T(17), title='EVERY TIME'), dict(k='gear', t=52.7, title='NEW GEAR'),
 dict(k='league', t=T(26), title='THE LEAGUE OFFICE'), dict(k='kerr', t=T(27), title='STEVE KERR'), dict(k='dray', t=T(28), title='DRAYMOND GREEN'),
 dict(k='scared', t=T(29), title='TOO SCARED'), dict(k='wins', t=T(31), title='CLOSE GAMES'), dict(k='crew', t=T(32), title='COURTSIDE'),
 dict(k='xmas', t=T(34), title='BY CHRISTMAS'), dict(k='outro', t=T(35), title='YOU DECIDE')]
CT = court(GB, GG, name='GOLDEN STATE'); BG = {s['k']: CT for s in SCENES}
def locs(d, x, fb, sc):
    hx, hy, S = sp(x, fb, sc, 450, 160)
    for i in range(13):
        a = math.radians(198 + i * 12); bx, by = hx + math.cos(a) * 165 * S, hy + 70 * S + math.sin(a) * 120 * S
        L = (135 - abs(i - 6) * 7) * S; tx = bx + math.cos(a) * 25 * S
        d.line([(bx, by), (tx, by - L)], fill=(10, 8, 6), width=int(42 * S)); d.line([(bx, by), (tx, by - L)], fill=(30, 22, 16), width=int(32 * S))
        d.ellipse((tx - 15 * S, by - L - 15 * S, tx + 15 * S, by - L + 15 * S), fill=(30, 22, 16), outline=(10, 8, 6), width=2)
def YL(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; locs(ImageDraw.Draw(img), x, fb, sc); return P(img, 'yl', x, sc, fb=fb, **kw)
def table(d, y=1640, ppl=True, jackets=False):
    d.rectangle((520, y, 1060, y + 120), fill=(40, 40, 50), outline=BK, width=6); text(d, (790, y + 60), "SCORER'S TABLE", F(FA, 40), fill=GG, stroke=0)
def whistle(d, x, fb, sc):
    hx, hy, S = sp(x, fb, sc, 450, 640); d.rectangle((hx - 30 * S, hy - 15 * S, hx + 30 * S, hy + 15 * S), fill=(200, 200, 210), outline=BK)
def refP(img, x, sc=0.54, fb=1880, **kw):
    d = P(img, 'ref', x, sc, fb=fb, **kw); cx, cy, S = sp(x, fb, sc, 450, 640)
    for i in range(-3, 4): d.rectangle((cx + i * 28 * S - 7 * S, cy - 90 * S, cx + i * 28 * S + 7 * S, cy + 140 * S), fill=BK)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = refP(img, 820, 0.54, mouth='o', eyes='wide'); d = YL(img, 340, 0.6, mouth='smug', arm_up=True); hx, hy = sp(340, FB, 0.6, 640, 560)[:2]
        throw(d, hx, hy, *chest(820, 0.54, 1880), t, 1.4, 0.8, 0.6); label(d, "TECHNICAL = POOP", WHITE, 880, 84)
    elif k == 'rookie':
        d = YL(img, 540, 0.62, mouth='smile'); label(d, "ROOKIE. WARRIORS." if t < T(2) else "NUMBER 1. 11TH OVERALL PICK.", WHITE, 880, 74)
    elif k == 'tech':
        d = refP(img, 820, 0.54, mouth='yell', arm_up=True); d = YL(img, 340, 0.6, mouth='yell', arm_up=True)
        if t >= T(4): burst(d, 600, 1100, 1.2, "TECHNICAL")
        else: label(d, "HE ARGUED", WHITE, 880, 90)
    elif k == 'calm':
        d = YL(img, 540, 0.62, mouth='flat'); label(d, "DID NOT YELL" if t < T(6) else "DID NOT WALK AWAY", WHITE, 880, 90)
    elif k == 'fling1':
        d = refP(img, 820, 0.54, mouth='o', eyes='wide'); d = YL(img, 340, 0.6, mouth='smug', arm_up=t > T(7) + 2.5); hx, hy = sp(340, FB, 0.6, 640, 560)[:2]
        hit = throw(d, hx, hy, *chest(820, 0.54, 1880), t, T(7) + 2.6, 0.8, 0.6)
        if t >= T(8) and t < T(9): burst(d, 600, 1080, 1.3, "SPLAT")
        elif t >= T(9): label(d, "RIGHT ON THE REF'S SHIRT", WHITE, 880, 76)
        else: label(d, "SOMETHING BROWN...", WHITE, 880, 84)
    elif k == 'fling2':
        table(d); d = YL(img, 260, 0.54, fb=1880, mouth='smug', arm_up=True); hx, hy = sp(260, 1880, 0.54, 640, 560)[:2]
        throw(d, hx, hy, 790, 1640, t, T(10) + 1.0, 0.9, 0.6)
        if T(11) <= t < T(12): burst(d, 790, 1300, 1.3, "SPLAT")
        elif t >= T(12): label(d, "RIGHT ON THE SCOREBOOK", WHITE, 880, 78)
        else: label(d, "AND ANOTHER ONE", WHITE, 880, 84)
    elif k == 'look':
        d = refP(img, 540, 0.62, fb=FB, mouth='o', eyes='wide'); splat(d, *chest(540, 0.62), 1.1); stink(d, 540, 1000, t)
        label(d, ["THE ARENA GOES SILENT", "THE REF LOOKS DOWN", "IT WAS POOP.", "YAXEL'S POOP."][sum(t >= T(i) for i in (14, 15, 16))], WHITE, 880, 80)
    elif k == 'every':
        if t < 44.4: board(d, [("EVERY", WHITE), ("SINGLE TIME", GG)], 960)
        else:
            q = [(44.4, "TECHNICAL FOUL?"), (46.3, "SECOND TECHNICAL?"), (48.7, "EJECTION?")]; cur = [s for a, s in q if t >= a][-1]
            n = sum(t >= a for a in (45.4, 47.5, 49.8)) + (2 if t >= 50.5 else 0)
            for i in range(n): splat(d, 200 + (i % 3) * 340, 1450 + (i // 3) * 220, 1.3)
            label(d, cur, WHITE, 880, 90)
            if t >= 49.8: d = YL(img, 540, 0.5, fb=1880, mouth='laugh', arm_up=True); label(d, "EMPTIES THE WHOLE TANK", WHITE, 1060, 60)
            elif 47.5 <= t < 48.7: burst(d, 540, 1150, 1.2, "DOUBLE SPLAT")
            elif 45.4 <= t < 46.3: burst(d, 540, 1150, 1.1, "SPLAT")
    elif k == 'gear':
        if t < 55.4: table(d); [P(img, 'sco', x, 0.4, fb=1660, mouth='flat') for x in (640, 900)]; d = ImageDraw.Draw(img); [d.rectangle((x - 70, 1350, x + 70, 1560), fill=(250, 220, 40), outline=BK, width=4) for x in (640, 900)]; label(d, "RAIN JACKETS AT THE TABLE", WHITE, 880, 74)
        else: d = refP(img, 540, 0.62, fb=FB, mouth='smug'); d.pieslice((620, 1050, 900, 1330), 180, 360, fill=(220, 40, 60), outline=BK, width=5); d.line((760, 1190, 760, 1380), fill=BK, width=8); label(d, "REFS CARRY UMBRELLAS", WHITE, 880, 80)
    elif k == 'league':
        d.rounded_rectangle((560, 1100, 1000, 1650), 12, fill=(220, 225, 235), outline=BK, width=8); text(d, (780, 1170), "LEAGUE OFFICE", F(FA, 44), fill=BK, stroke=0)
        d = YL(img, 280, 0.56, mouth='smug', arm_up=True); hx, hy = sp(280, FB, 0.56, 640, 560)[:2]; throw(d, hx, hy, 780, 1400, t, T(26) + 2.5, 0.9, 0.6)
        label(d, "PAID THE FINE. THEN FLUNG ONE.", WHITE, 880, 68)
    elif k == 'kerr':
        d = P(img, 'sk', 300, 0.56, mouth='yell', arm_up=True); d = YL(img, 780, 0.58, mouth='smug'); label(d, "KERR: CALM DOWN", WHITE, 880, 90)
    elif k == 'dray':
        d = P(img, 'dg', 300, 0.58, mouth='smile'); d = YL(img, 780, 0.58, mouth='smug')
        bubble(d, 300, 990, 460, 110, "RESPECT\nTHE CRAFT." if t < T(28) + 2.4 else "...ANY TIPS?", 52)
    elif k == 'scared':
        d = refP(img, 760, 0.54, mouth='o', eyes='wide'); sweat(d, 760, 1880, 0.54, t); d = YL(img, 320, 0.6, mouth='yell', arm_up=True)
        label(d, "REFS TOO SCARED TO CALL IT" if t < T(30) else "ARGUES EVERYTHING. NO WHISTLE.", WHITE, 880, 66)
    elif k == 'wins':
        d = refP(img, 760, 0.54, mouth='o', eyes='wide'); d = YL(img, 320, 0.6, mouth='laugh'); label(d, "REFS WATCHING HIS SHORTS", WHITE, 880, 74); counter(d, "CLOSE GAMES: WON", (80, 230, 120), 1060)
    elif k == 'crew':
        if t < T(33): d = P(img, 'jan', 540, 0.6, mouth='laugh', arm_up=True); d.line((700, 1300, 760, 1800), fill=(140, 100, 60), width=14); label(d, "CLEANING CREW GETS A RAISE", WHITE, 880, 72)
        else:
            for i, x in enumerate((220, 540, 860)):
                P(img, 'f%d' % i, x, 0.44, fb=1900, mouth='smile'); d = ImageDraw.Draw(img); hx, hy, S = sp(x, 1900, 0.44, 450, 250); d.rounded_rectangle((hx - 190 * S, hy - 160 * S, hx + 190 * S, hy + 170 * S), int(40 * S), outline=(150, 210, 240), width=8)
            label(d, "COURTSIDE FACE SHIELDS", WHITE, 880, 80)
    elif k == 'xmas':
        if t < T(34) + 3.3: d = YL(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "FEWEST TECHS IN THE NBA", (80, 230, 120), 900)
        else: board(d, [("SCORER'S TABLE:", WHITE), ("UPPER DECK", GG)], 1000)
    elif k == 'outro':
        d = P(img, 'dg', 540, 0.6, mouth='smug'); turd(d, 760, 1100, 0.7); vote2(d, "SHOULD DRAYMOND START DOING IT?", "YES", "NO")
