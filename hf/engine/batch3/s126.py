T = lambda i: SENT[i][0]
GB = (29, 66, 138); GG = (255, 199, 44); BK = (20, 20, 20); YLS = (98, 64, 45)
CHARS['yl'] = player('1', YLS, GB, numcol=GG, stroke=BK, pants=GB, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=GG)
CHARS['sk'] = coach((235, 200, 180), (30, 30, 40), hair=(205, 205, 205), style='short', pants=(30, 30, 40))
CHARS['sc'] = player('30', (170, 120, 85), GB, numcol=GG, stroke=BK, pants=GB, hair=(25, 18, 12), style='short', beard='stubble', trim=GG)
CHARS['dg'] = player('23', (88, 58, 40), GB, numcol=GG, stroke=BK, pants=GB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=GG)
SCENES = [dict(k='intro', t=0.0, title='NIPPLE CORNROWS'), dict(k='game', t=T(1), title='THE FIRST BIG GAME'), dict(k='lock', t=T(3), title='THE LOCKER ROOM'),
 dict(k='work', t=T(4), title='THE REWARD'), dict(k='done', t=T(6), title='TEN MINUTES LATER'), dict(k='team', t=T(7), title='THE WARRIORS'),
 dict(k='trad', t=T(8), title='THE TRADITION'), dict(k='steph', t=T(11), title='STEPH CURRY'), dict(k='dray', t=T(12), title='DRAYMOND GREEN'),
 dict(k='hard', t=T(13), title='MOTIVATED'), dict(k='jan', t=T(14), title='BY JANUARY'), dict(k='outro', t=T(15), title='YOU DECIDE')]
CT = court(GB, GG, name='GOLDEN STATE'); LR = lockerroom(GB)
BG = {s['k']: (CT if s['k'] in ('game', 'hard', 'intro', 'outro') else LR) for s in SCENES}
def braids(d, pts, S, n=2, beads=False, t=0):
    for (nx, ny) in pts:
        d.ellipse((nx - 16 * S, ny - 16 * S, nx + 16 * S, ny + 16 * S), fill=(175, 110, 95), outline=BK, width=2)
        for b in range(n):
            ang = math.radians(90 + (b - (n - 1) / 2) * min(26, 140 / max(1, n))); L = 115 * S
            for j in range(6):
                q = (j + 1) / 6; x = nx + math.cos(ang) * L * q; y = ny + 14 * S + math.sin(ang) * L * q
                d.ellipse((x - 10 * S, y - 11 * S, x + 10 * S, y + 11 * S), fill=(30, 22, 15), outline=(5, 5, 5), width=2)
            if beads:
                x = nx + math.cos(ang) * L * 1.15; y = ny + 14 * S + math.sin(ang) * L * 1.15; c = [GG, GB, (220, 40, 60), WHITE][b % 4]
                d.ellipse((x - 15 * S, y - 15 * S, x + 15 * S, y + 15 * S), fill=c, outline=BK, width=2)
def YL(img, x, sc=0.62, fb=None, bare=True, n=0, beads=False, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'yl', x, sc, fb=fb, **kw)
    twists_top(d, x, fb, sc)
    if bare:
        pts = chest_skin(d, x, fb, sc, YLS, nips=False); S = sc * 1.25
        if n == 0:
            rnd = random.Random(5)
            for (nx, ny) in pts:
                d.ellipse((nx - 16 * S, ny - 16 * S, nx + 16 * S, ny + 16 * S), fill=(175, 110, 95), outline=BK, width=2)
                for _ in range(14): a = rnd.uniform(0, 6.28); r = rnd.uniform(16, 40) * S; hx, hy = nx + math.cos(a) * r, ny + math.sin(a) * r; d.line((hx, hy, hx + rnd.uniform(-8, 8) * S, hy + 12 * S), fill=(25, 18, 12), width=max(2, int(4 * S)))
        else: braids(d, pts, S, n, beads, t)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = YL(img, 540, 0.66, n=3, beads=True, mouth='laugh'); label(d, "YAXEL LENDEBORG", WHITE, 880, 84)
    elif k == 'game':
        d = YL(img, 540, 0.62, bare=False, mouth='laugh', arm_up=True)
        if t >= T(2): counter(d, "30 POINTS. AS A ROOKIE.", GG, 1000)
        else: label(d, "NUMBER 1. FIRST BIG GAME.", WHITE, 880, 76)
    elif k == 'lock':
        d = P(img, 'sk', 360, 0.6, mouth='smug', arm_up=True); comb(d, 520, 1080, 1.4); YL(img, 760, 0.58, bare=False, mouth='o'); d = ImageDraw.Draw(img)
        label(d, "STEVE KERR HAS A SPECIAL REWARD", WHITE, 880, 64)
    elif k == 'work':
        bare = t >= T(4) + 0.8; d = YL(img, 640, 0.66, bare=bare, mouth='smile')
        if t >= T(5): P(img, 'sk', 250, 0.6, mouth='smug', arm_up=True); d = ImageDraw.Draw(img); comb(d, 440 + math.sin(t * 12) * 20, 1270, 1.2)
        label(d, "OFF COMES THE JERSEY" if t < T(5) else "KERR GETS TO WORK", WHITE, 880, 80)
    elif k == 'done':
        d = YL(img, 540, 0.8, fb=FB + 170, n=3, mouth='laugh'); label(d, "PERFECT LITTLE CORNROWS", (255, 200, 60), 880, 78)
    elif k == 'team':
        d = YL(img, 540, 0.56, fb=1880, n=3, mouth='laugh', arm_up=True)
        for x, key in ((170, 'sc'), (910, 'dg')): P(img, key, x, 0.46, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); label(d, "THE WHOLE TEAM CHEERS", WHITE, 880, 80)
    elif k == 'trad':
        if t < T(9): d = YL(img, 540, 0.6, n=3, mouth='smile'); label(d, "A WARRIORS TRADITION", WHITE, 880, 80)
        elif t < T(10): d = YL(img, 540, 0.62, n=2, mouth='smile'); board(d, [("20 POINTS", WHITE), ("= 2 BRAIDS", GG)], 900)
        else: d = YL(img, 540, 0.62, n=3, beads=True, mouth='laugh'); board(d, [("DOUBLE DOUBLE", WHITE), ("= BEADS", GG)], 900)
    elif k == 'steph':
        d = YL(img, 720, 0.6, n=3, beads=True, mouth='smug'); P(img, 'sc', 280, 0.56, mouth='smile', arm_up=True); d = ImageDraw.Draw(img); mirror(d, 470, 1230, 1.0)
        label(d, "STEPH BRINGS A MIRROR", WHITE, 880, 80)
    elif k == 'dray':
        if t < T(12) + 2.6: d = P(img, 'dg', 540, 0.62, mouth='yell', arm_up=True); label(d, "\"I WANT BRAIDS TOO!\"", WHITE, 880, 84)
        else: d = P(img, 'sk', 540, 0.6, mouth='smug'); bubble(d, 540, 1000, 560, 140, "EARN THEM.", 64)
    elif k == 'hard':
        x = 300 + ((t - T(13)) * 180) % 480; d = YL(img, x, 0.6, bare=False, mouth='angry'); speedlines(d, x, 1400, t); label(d, "PLAYING FOR FRESH CORNROWS", WHITE, 880, 70)
    elif k == 'jan':
        d = YL(img, 540, 0.8, fb=FB + 200, n=6, beads=True, mouth='laugh')
        board(d, [("SO MANY BRAIDS", WHITE), ("A TINY COURT", GG)], 900)
    elif k == 'outro':
        d = YL(img, 540, 0.6, n=5, beads=True, mouth='smug'); vote2(d, "HOW MANY BRAIDS FOR ROOKIE OF THE YEAR?", "50", "100")
