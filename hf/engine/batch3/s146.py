T = lambda i: SENT[i][0]
MB = (0, 83, 188); MS = (187, 196, 202); BK = (20, 20, 20)
CHARS['tc'] = player('6', (158, 112, 80), MB, numcol=WHITE, stroke=BK, pants=MB, hair=(158, 112, 80), style='bald', beard='full', big=True, trim=MS)
CHARS['dn'] = player('41', (238, 210, 190), MB, numcol=WHITE, stroke=BK, pants=MB, hair=(220, 195, 130), style='short', beard='stubble', big=True, trim=MS)
CHARS['op'] = player('24', (150, 100, 70), (152, 0, 46), numcol=WHITE, stroke=BK, pants=(152, 0, 46), hair=(20, 15, 10), style='short')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('tc', 'dn', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE RODENT PACK'), dict(k='screen', t=T(1), title='DALLAS, 2011'), dict(k='parade', t=T(4), title='THE PARADE'),
 dict(k='dirk', t=T(8), title='DIRK NOWITZKI'), dict(k='rent', t=T(10), title='TYSON CHANDLER'), dict(k='def', t=T(12), title='THE DEFENSE'),
 dict(k='censor', t=T(15), title='THE BROADCAST'), dict(k='cats', t=T(16), title='THE CATS'), dict(k='rings', t=T(21), title='THE FINALS'), dict(k='outro', t=T(25), title='YOU DECIDE')]
CT = court(MB, MS, name='DALLAS'); BG = {s['k']: CT for s in SCENES}
def rodent(d, x, y, s=1.0, kind=0, flip=1):
    col = [(150, 150, 155), (110, 100, 95), (220, 170, 110), (240, 230, 220)][kind % 4]; w = [30, 44, 34, 46][kind % 4] * s
    d.ellipse((x - w, y - 22 * s, x + w, y + 22 * s), fill=col, outline=BK, width=max(2, int(3 * s)))
    hx = x + flip * w; d.ellipse((hx - 16 * s, y - 26 * s, hx + 16 * s, y + 6 * s), fill=col, outline=BK, width=2); d.ellipse((hx - 4 * s + flip * 6 * s, y - 16 * s, hx + 2 * s + flip * 6 * s, y - 10 * s), fill=BK)
    d.ellipse((hx - 18 * s, y - 40 * s, hx - 4 * s, y - 24 * s), fill=(230, 160, 160), outline=BK, width=2)
    if kind in (0, 1): d.line((x - flip * w, y, x - flip * (w + 40 * s), y - 14 * s), fill=(220, 150, 150), width=max(2, int(4 * s)))
    if kind == 3: d.rectangle((hx - 16 * s, y - 30 * s, hx + 16 * s, y - 22 * s), fill=MB)
def bball(d, x, y, r=40):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 120, 40), outline=BK, width=4); d.line((x - r, y, x + r, y), fill=BK, width=3); d.arc((x - r * 0.6, y - r, x + r * 0.6, y + r), 90, 270, fill=BK, width=3)
def ring(d, x, y, s=1.0):
    d.ellipse((x - 30 * s, y - 30 * s, x + 30 * s, y + 30 * s), outline=(250, 200, 50), width=max(3, int(10 * s))); d.polygon([(x - 14 * s, y - 30 * s), (x + 14 * s, y - 30 * s), (x, y - 52 * s)], fill=(200, 230, 255), outline=BK)
def BACKT(img, x, sc=0.6, t=0, n=1):
    d = backview(img, 'tc', x, FB, sc, t=t, sag=1.0, censor=True); bx, by, S = sp(x, FB, sc, 450, 860)
    for i in range(n):
        ph = (t * 1.2 + i * 0.29) % 1.0; f = 1 if i % 2 else -1; rodent(d, bx + f * ph * 380 * S, by + 40 * S + ph * 500 * S, 0.9, i, f)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BACKT(img, 540, 0.62, t=t, n=4); label(d, "TYSON CHANDLER", WHITE, 880, 96)
    elif k == 'screen':
        d = P(img, 'tc', 540, 0.62, mouth='flat'); P(img, 'op', 200, 0.5, fb=1880, mouth='flat'); d = ImageDraw.Draw(img)
        label(d, "NUMBER 6 SETS A SCREEN" if t < T(2) + 2 else ("SQUEAK." if t < T(3) else "WIGGLE."), WHITE, 880, 90)
    elif k == 'parade':
        n = 1 if t < T(5) else (2 if t < T(6) else (3 if t < T(7) else 4)); d = P(img, 'tc', 820, 0.54, mouth='smug')
        for i in range(n): px = 700 - ((t - T(4) - i * 0.8) * 200) % 700; rodent(d, px, 1780, 1.3, i, -1)
        label(d, ["A MOUSE.", "A RAT.", "A HAMSTER.", "A GUINEA PIG IN A HEADBAND."][n - 1], WHITE, 880, 84)
    elif k == 'dirk':
        d = P(img, 'dn', 540, 0.62, mouth='o', eyes='wide'); bball(d, 700, 1450, 44)
        label(d, "THE GAME STOPS" if t < T(9) else "DIRK STARES", WHITE, 880, 90)
    elif k == 'rent':
        d = P(img, 'tc', 540, 0.62, mouth='smug'); rodent(d, 300, 1780, 1.2, 3, 1); rodent(d, 780, 1780, 1.2, 0, -1)
        if t < T(11): bubble(d, 540, 1000, 480, 110, "SINCE COLLEGE.", 50)
        else: bubble(d, 540, 1000, 480, 110, "RENT: CRUMBS.", 54)
    elif k == 'def':
        if t < T(13): d = BACKT(img, 700, 0.56, t=t, n=3); label(d, "BEST DEFENSE IN THE LEAGUE", WHITE, 880, 74)
        elif t < T(14):
            d = P(img, 'op', 540, 0.58, fb=FB - 60, mouth='o', eyes='wide'); [rodent(d, 360 + i * 120, 1800, 1.1, i, 1) for i in range(4)]; label(d, "TRIPPED BY MICE", WHITE, 880, 96)
        else: d = P(img, 'tc', 540, 0.62, mouth='laugh', arm_up=True); rodent(d, 720, 1100, 1.4, 1, -1); bball(d, 620, 1040, 40); label(d, "THE RAT TIPS IT TO HIM", WHITE, 880, 84)
    elif k == 'censor':
        d.rounded_rectangle((60, 940, 1020, 1840), 16, outline=(220, 30, 40), width=10); text(d, (170, 990), "LIVE", F(FA, 50), fill=(220, 30, 40), stroke=0)
        d = BACKT(img, 540, 0.58, t=t, n=2); label(d, "CENSOR BAR FOR EVERY RODENT", WHITE, 880, 70)
    elif k == 'cats':
        for i, x in enumerate((200, 540, 880)):
            cx, cy = x, 1720; d.ellipse((cx - 60, cy - 40, cx + 60, cy + 40), fill=[(240, 150, 60), (60, 60, 65), (230, 230, 230)][i], outline=BK, width=4)
            d.ellipse((cx + 30, cy - 90, cx + 100, cy - 20), fill=[(240, 150, 60), (60, 60, 65), (230, 230, 230)][i], outline=BK, width=4); d.polygon([(cx + 36, cy - 76), (cx + 50, cy - 110), (cx + 62, cy - 82)], fill=[(240, 150, 60), (60, 60, 65), (230, 230, 230)][i], outline=BK)
        if t < T(19): label(d, "CATS. ON THE BENCH. IN THE STANDS.", WHITE, 880, 60)
        else: d = BACKT(img, 540, 0.5, t=t, n=3); label(d, "THE RODENTS DON'T CARE", WHITE, 880, 80)
    elif k == 'rings':
        if t < T(22): d.rectangle((140, 1700, 940, 1760), fill=(120, 90, 60)); [rodent(d, 260 + i * 160, 1680, 1.0, i, 1) for i in range(4)]; [ring(d, 260 + i * 160, 1610, 0.5) for i in range(4)]; label(d, "THEIR OWN SEATS. THEIR OWN RINGS.", WHITE, 880, 62)
        elif t < T(24): d = P(img, 'dn', 300, 0.56, mouth='laugh', arm_up=True); P(img, 'tc', 780, 0.58, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img); ring(d, 300, 1130, 0.9); ring(d, 780, 1130, 0.9); label(d, "DIRK'S RING. CHANDLER'S RING.", WHITE, 880, 66)
        else: rodent(d, 540, 1600, 3.0, 3, 1); ring(d, 540, 1420, 2.0); label(d, "THE GUINEA PIG: BIGGEST RING", (250, 200, 50), 880, 70)
    elif k == 'outro':
        d = BACKT(img, 540, 0.6, t=t, n=4); vote2(d, "HALL OF FAME FOR THE RODENTS?", "YES", "NO")
