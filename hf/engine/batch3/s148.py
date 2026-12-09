T = lambda i: SENT[i][0]
exec(open('/home/claude/batch3/poo.py').read())
WB = (29, 66, 138); WG = (255, 199, 44); BK = (20, 20, 20)
CHARS['sk'] = coach((238, 208, 190), (40, 45, 60), hair=(205, 205, 205), style='short', pants=(40, 40, 50))
CHARS['wr'] = player('3', (110, 72, 50), WB, numcol=WG, stroke=BK, pants=WB, hair=(20, 15, 10), style='short', beard='stubble', trim=WG)
CHARS['dg'] = player('23', (95, 62, 42), WB, numcol=WG, stroke=BK, pants=WB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=WG)
CHARS['sc'] = player('30', (165, 115, 82), WB, numcol=WG, stroke=BK, pants=WB, hair=(25, 18, 12), style='short', beard='stubble', trim=WG)
CHARS['jb'] = civ((125, 82, 58), hair=(20, 15, 10), style='short', beard='full', outfit='shirt')
CHARS['op'] = player('8', (200, 150, 110), (120, 30, 40), numcol=WHITE, stroke=BK, pants=(120, 30, 40), hair=(25, 18, 12), style='short')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('wr', 'dg', 'sc', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE POOP THROWER'), dict(k='prac', t=T(1), title='WARRIORS PRACTICE'), dict(k='calm', t=T(3), title='STEVE KERR'),
 dict(k='throw', t=T(5), title='THE THROW'), dict(k='look', t=T(8), title='WILL RICHARD'), dict(k='quote', t=T(12), title='THE LESSON'),
 dict(k='style', t=T(13), title='THE NEW STYLE'), dict(k='dg', t=T(20), title='DRAYMOND GREEN'), dict(k='sc', t=T(22), title='STEPH CURRY'),
 dict(k='jb', t=T(25), title='JIMMY BUTLER'), dict(k='gear', t=T(26), title='NEW EQUIPMENT'), dict(k='fans', t=T(27), title='CHASE CENTER'),
 dict(k='opp', t=T(28), title='THE OPPONENTS'), dict(k='best', t=T(29), title='MIDSEASON'), dict(k='outro', t=T(30), title='YOU DECIDE')]
CT = court(WB, WG, name='GOLDEN STATE'); BG = {s['k']: CT for s in SCENES}
def SK(img, x, sc=0.6, **kw): return P(img, 'sk', x, sc, **kw)
def bball(d, x, y, r=40):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 120, 40), outline=BK, width=4); d.line((x - r, y, x + r, y), fill=BK, width=3); d.arc((x - r * 0.6, y - r, x + r * 0.6, y + r), 90, 270, fill=BK, width=3)
def poncho(d, x, sc, col):
    hx, hy, S = sp(x, 1900, sc, 450, 250); d.polygon([(hx, hy + 230 * S), (hx + 260 * S, hy + 760 * S), (hx - 260 * S, hy + 760 * S)], fill=col, outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = SK(img, 300, 0.56, mouth='smug'); d = P(img, 'wr', 790, 0.56, mouth='o', eyes='wide')
        hx, hy, S = sp(300, FB, 0.56, 640, 560); throw(d, hx, hy, *chest(790, 0.56), t, 1.5, 0.8, 0.6)
        label(d, "STEVE KERR THROWS POOP", WHITE, 880, 76)
    elif k == 'prac':
        if t < T(2): d = P(img, 'wr', 540, 0.62, mouth='smile'); label(d, "WARRIORS PRACTICE", WHITE, 880, 90)
        else:
            d = P(img, 'wr', 540, 0.62, mouth='o', eyes='wide'); f = min(1, (t - T(2)) / 1.2); bball(d, 640 + f * 420, 1300 - f * 500, 40)
            label(d, "LAZY PASS. INTO THE STANDS.", WHITE, 880, 72)
    elif k == 'calm':
        d = SK(img, 540, 0.62, mouth='flat')
        if t < T(4): label(d, "HE DID NOT YELL", WHITE, 880, 90)
        else: d.rounded_rectangle((640, 1250, 980, 1500), 10, fill=WHITE, outline=BK, width=6); label(d, "WHITEBOARD STAYS BLANK", WHITE, 880, 74)
    elif k == 'throw':
        if t < T(5) + 2.0:
            bench(d, 1560, WG); d = SK(img, 540, 0.6, fb=1500, mouth='smug'); d.rectangle((40, 1560, 1040, 1920), fill=(60, 60, 70), outline=BK, width=6)
            label(d, "BEHIND THE BENCH...", WHITE, 880, 90)
        else:
            d = SK(img, 260, 0.52, fb=1880, mouth='smug'); d = P(img, 'wr', 800, 0.56, mouth='o' if t >= T(6) else 'smile', eyes='wide' if t >= T(6) else 'normal')
            hx, hy, S = sp(260, 1880, 0.52, 640, 560); throw(d, hx, hy, *chest(800, 0.56), t, T(5) + 2.2, 0.9, 0.7)
            if T(6) <= t < T(7): burst(d, 540, 1050, 1.3, "SPLAT")
            elif t >= T(7): label(d, "RIGHT IN THE CHEST", WHITE, 880, 90)
            else: label(d, "INCOMING", WHITE, 880, 90)
    elif k == 'look':
        d = P(img, 'wr', 540, 0.62, mouth='o', eyes='wide'); splat(d, *chest(540, 0.62), 1.1); stink(d, 540, 1000, t)
        label(d, ["THE GYM GOES SILENT", "HE LOOKS DOWN", "IT WAS POOP.", "KERR'S POOP."][sum(t >= T(i) for i in (9, 10, 11))], WHITE, 880, 84)
    elif k == 'quote':
        d = SK(img, 540, 0.62, mouth='smile'); bubble(d, 540, 990, 560, 120, "VALUE THE\nBASKETBALL.", 56)
    elif k == 'style':
        if t < T(14): board(d, [("THE NEW", WHITE), ("COACHING STYLE", WG)], 960)
        else:
            q = [(14, "TURNOVER?"), (16, "MISSED BOX OUT?"), (18, "BAD SHOT EARLY?")]; cur = [s for i, s in q if t >= T(i)][-1]
            n = sum(t >= T(i) for i in (15, 17, 19)); [splat(d, 260 + (i % 3) * 280, 1450 + (i // 3) * 200, 1.4) for i in range(n + (1 if t >= T(19) + 0.4 else 0))]
            label(d, cur, WHITE, 880, 90)
            if t >= T(19): burst(d, 540, 1150, 1.2, "DOUBLE SPLAT")
            elif any(T(i) <= t < T(i) + 0.9 for i in (15, 17)): burst(d, 540, 1150, 1.1, "SPLAT")
    elif k == 'dg':
        if t < T(21):
            d = P(img, 'dg', 540, 0.62, mouth='yell', arm_up=True); text(d, (540, 880), "TECHNICAL FOUL", F(FA, 76), fill=(255, 120, 100), stroke=8)
            n = int(max(0, t - T(20) - 3.0) / 0.9) + 1 if t > T(20) + 3.0 else 0
            for i in range(min(3, n)): splat(d, 440 + i * 100, 1500 + (i % 2) * 110, 0.9)
            if n: counter(d, f"SPLAT x{min(3, n)}", WG, 1000)
        else:
            d = P(img, 'dg', 540, 0.62, mouth='flat'); [splat(d, 440 + i * 100, 1500 + (i % 2) * 110, 0.9) for i in range(3)]; bubble(d, 540, 990, 600, 120, "FIRST TIME ALL SEASON\nI'VE BEEN QUIET", 44)
    elif k == 'sc':
        d = P(img, 'sc', 760, 0.6, mouth='o' if t < T(24) else 'laugh', eyes='wide' if t < T(24) else 'normal')
        if t < T(23): counter(d, "THREES: 0 FOR 5", (255, 120, 100), 900); throw(d, -40, 1100, *head(760, 0.6), t, T(22) + 2.6, 1.4, 0.6, 450)
        elif t < T(24): splat(d, *head(760, 0.6), 0.8); label(d, "FROM HALF COURT. NOTHING BUT NET.", WHITE, 880, 58)
        else: splat(d, *head(760, 0.6), 0.8); label(d, "BEST SHOT ALL NIGHT", WHITE, 880, 84)
    elif k == 'jb':
        d = P(img, 'jb', 540, 0.6, fb=1790, mouth='laugh', angle=-8 if int(t * 4) % 2 else 8)
        bench(d, 1600, WG); label(d, "STREET CLOTHES. SAFE." if t < T(25) + 3.5 else "LAUGHING SO HARD", WHITE, 880, 80)
    elif k == 'gear':
        for i in range(6): d.rounded_rectangle((260 + (i % 3) * 200, 1500 - (i // 3) * 120, 420 + (i % 3) * 200, 1600 - (i // 3) * 120), 14, fill=WB, outline=BK, width=5)
        label(d, "EXTRA JERSEYS. EVERY GAME.", WHITE, 880, 72)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.42, fb=1900, mouth='smile')
        d = ImageDraw.Draw(img)
        for i, x in enumerate((220, 540, 860)): poncho(d, x, 0.42, [(120, 190, 240), (250, 220, 90), (120, 190, 240)][i])
        label(d, "PONCHOS IN THE FIRST 3 ROWS", WHITE, 880, 70)
    elif k == 'opp':
        d = P(img, 'op', 540, 0.62, mouth='o', eyes='wide'); bubble(d, 540, 990, 560, 120, "WHY DID THEY STOP\nTURNING IT OVER?", 46)
    elif k == 'best':
        if t < T(29) + 3.0: counter(d, "FEWEST TURNOVERS IN THE NBA", WG, 1000)
        else: d = SK(img, 540, 0.62, mouth='laugh', arm_up=True); turd(d, 760, 1060, 0.7); label(d, "KERR: BEST SHOOTER ON THE ROSTER", WHITE, 880, 58)
    elif k == 'outro':
        d = SK(img, 540, 0.6, mouth='smug', arm_up=True); turd(d, 750, 1080, 0.7); vote2(d, "SHOULD HE HAVE STARTED YEARS AGO?", "YES", "NO")
