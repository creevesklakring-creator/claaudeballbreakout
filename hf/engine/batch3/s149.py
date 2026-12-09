T = lambda i: SENT[i][0]
exec(open('/home/claude/batch3/poo.py').read())
SB = (20, 20, 20); SS = (196, 206, 211); BK = (20, 20, 20); VWS = (95, 62, 44); DFS = (112, 74, 52); LINT = (165, 160, 170)
CHARS['vw'] = player('1', VWS, SB, numcol=WHITE, stroke=SS, pants=SB, hair=(20, 15, 10), style='short', big=False, trim=SS)
CHARS['df'] = player('4', DFS, SB, numcol=WHITE, stroke=SS, pants=SB, hair=(20, 15, 10), style='short', beard='stubble', trim=SS)
CHARS['gd'] = civ((200, 150, 110), hair=(30, 25, 20), style='short', outfit='shirt')
for _k in ('vw', 'df'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE LINT SHAKE'), dict(k='lr', t=T(1), title='SPURS LOCKER ROOM'), dict(k='lint', t=T(2), title="DE'AARON FOX"),
 dict(k='pluck', t=T(4), title='VICTOR WEMBANYAMA'), dict(k='shake', t=T(6), title='THE SHAKE'), dict(k='daily', t=T(8), title='EVERY DAY'),
 dict(k='des', t=T(11), title='DESPERATE'), dict(k='labels', t=T(17), title='THE NUTRITION STAFF'), dict(k='guard', t=T(21), title='SECURITY'),
 dict(k='stink', t=T(22), title='PROTECT THE SUPPLY'), dict(k='best', t=T(24), title='BY CHRISTMAS'), dict(k='outro', t=T(25), title='YOU DECIDE')]
CT = court(SB, SS, name='SAN ANTONIO'); LR = lockerroom(SB)
BG = {s['k']: (CT if s['k'] in ('intro', 'best', 'outro', 'des') else LR) for s in SCENES}
def VW(img, x, sc=0.68, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'vw', x, sc, fb=fb, **kw); twists_top(d, x, fb, sc); return d
def belly(d, x, sc, fb=None, lint=True, sparkle=False, t=0):
    fb = FB if fb is None else fb; cx, cy, S = sp(x, fb, sc, 450, 880)
    d.rounded_rectangle((cx - 100 * S, cy - 45 * S, cx + 100 * S, cy + 40 * S), int(22 * S), fill=DFS, outline=BK, width=4)
    d.ellipse((cx - 16 * S, cy - 16 * S, cx + 16 * S, cy + 16 * S), fill=(70, 45, 32))
    if lint:
        rnd = random.Random(3)
        for _ in range(9): a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 12) * S; d.ellipse((cx + math.cos(a) * r - 11 * S, cy + math.sin(a) * r - 11 * S, cx + math.cos(a) * r + 11 * S, cy + math.sin(a) * r + 11 * S), fill=LINT, outline=(120, 115, 125))
    if sparkle:
        for i in range(4):
            a = t * 3 + i * 1.57; px, py = cx + math.cos(a) * 60 * S, cy + math.sin(a) * 40 * S
            d.polygon([(px, py - 18), (px + 6, py), (px, py + 18), (px - 6, py)], fill=(255, 250, 200)); d.polygon([(px - 18, py), (px, py + 6), (px + 18, py), (px, py - 6)], fill=(255, 250, 200))
    return cx, cy
def DF(img, x, sc=0.56, fb=None, lift=True, lint=True, sparkle=False, t=0, **kw):
    d = P(img, 'df', x, sc, fb=fb, **kw)
    if lift: belly(d, x, sc, fb, lint, sparkle, t)
    return d
def cup(d, x, y, s=1.0, txt='', col=(110, 70, 40)):
    d.polygon([(x - 60 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x + 45 * s, y + 80 * s), (x - 45 * s, y + 80 * s)], fill=(230, 235, 240), outline=BK)
    d.polygon([(x - 54 * s, y - 80 * s), (x + 54 * s, y - 80 * s), (x + 45 * s, y + 80 * s), (x - 45 * s, y + 80 * s)], fill=col)
    d.rectangle((x - 66 * s, y - 136 * s, x + 66 * s, y - 116 * s), fill=SB); d.line((x + 20 * s, y - 136 * s, x + 40 * s, y - 200 * s), fill=(220, 40, 60), width=max(3, int(10 * s)))
    if txt: d.rounded_rectangle((x - 70 * s, y - 20 * s, x + 70 * s, y + 30 * s), 8, fill=WHITE, outline=BK, width=3); text(d, (x, y + 5 * s), txt, F(FA, int(32 * s)), fill=BK, stroke=0)
def tweezers(d, x, y, s=1.0):
    d.line((x, y, x + 90 * s, y - 70 * s), fill=(180, 185, 190), width=max(3, int(9 * s))); d.line((x + 8 * s, y + 6 * s, x + 98 * s, y - 60 * s), fill=(150, 155, 160), width=max(3, int(9 * s)))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = VW(img, 300, 0.64, mouth='smile'); cup(d, 470, 1350, 0.9, 'FOX'); d = DF(img, 790, 0.54, mouth='o', eyes='wide')
        label(d, "WEMBY. DE'AARON FOX. LINT.", WHITE, 880, 72)
    elif k == 'lr':
        d = VW(img, 300, 0.64, mouth='smile'); d = DF(img, 790, 0.54, lift=False, mouth='smile'); label(d, "THE SPURS LOCKER ROOM", WHITE, 880, 80)
    elif k == 'lint':
        d = DF(img, 540, 0.64, mouth='flat', lint=t >= T(3))
        if t >= T(3): cx, cy = sp(540, FB, 0.64, 450, 880)[:2]; d.ellipse((cx - 110, cy - 110, cx + 110, cy + 110), outline=(255, 220, 60), width=8)
        label(d, "NUMBER 4 LIFTS HIS JERSEY" if t < T(3) else "A PERFECT BALL OF LINT", WHITE, 880, 78)
    elif k == 'pluck':
        d = VW(img, 330, 0.7, mouth='smug' if t < T(5) else 'smile'); d = DF(img, 800, 0.5, fb=1880, mouth='o' if t >= T(5) else 'flat', eyes='wide' if t >= T(5) else 'normal', lint=t < T(4) + 2.2)
        cx, cy = sp(800, 1880, 0.5, 450, 880)[:2]; tweezers(d, cx - 120, cy + 20, 1.0)
        label(d, "SEVEN FEET AND CHANGE" if t < T(5) else "FOX FROZE", WHITE, 880, 84)
    elif k == 'shake':
        d = VW(img, 400, 0.66, mouth='o' if t < T(6) + 2.5 else 'laugh', arm_up=t >= T(6) + 2.5); cup(d, 760, 1400, 1.1, 'PROTEIN')
        if t < T(6) + 1.5: f = (t - T(6)) / 1.5; d.ellipse((760 - 14, 1150 + f * 120 - 14, 760 + 14, 1150 + f * 120 + 14), fill=LINT, outline=(120, 115, 125))
        if t >= T(7): counter(d, "40 POINTS. 9 BLOCKS.", (80, 230, 120), 900)
        else: label(d, "SHOOK IT. DRANK IT.", WHITE, 880, 90)
    elif k == 'daily':
        if t < T(9): board(d, [("EVERY", WHITE), ("SINGLE DAY", SS)], 960)
        elif t < T(10):
            d = DF(img, 760, 0.54, mouth='flat'); cx, cy = sp(760, FB, 0.54, 450, 880)[:2]; d = VW(img, 300, 0.5, fb=1960, mouth='smile'); d = ImageDraw.Draw(img); tweezers(d, cx - 160, cy + 10, 1.1)
            label(d, "KNEELING. WITH TWEEZERS.", WHITE, 880, 76)
        else: d = DF(img, 540, 0.62, mouth='smug'); label(d, "TIGHTER SHIRTS. MORE LINT.", WHITE, 880, 74)
    elif k == 'des':
        d = VW(img, 540, 0.66, mouth='flat'); sweat(d, 540, FB, 0.66, t)
        if t < T(12): label(d, "FOX RAN LOW", WHITE, 880, 90)
        elif t < T(14): counter(d, "CHAMPAGNIE LINT: 0 BLOCKS", (255, 120, 100), 900)
        elif t < T(16): counter(d, "BARNES LINT: FOULED OUT", (255, 120, 100), 900)
        else: bubble(d, 540, 990, 480, 110, "IT HAS TO BE FOX", 52)
    elif k == 'labels':
        n = sum(t >= T(i) for i in (18, 19, 20))
        for i, (txt, col) in enumerate((("CHOCO", (110, 70, 40)), ("VANILLA", (240, 225, 190)), ("FOX", (160, 155, 165)))):
            if i < n or t < T(18): cup(d, 220 + i * 320, 1500, 1.2, txt if i < n else '', col)
        label(d, "THE NUTRITION STAFF LABELS THEM", WHITE, 880, 62)
    elif k == 'guard':
        d = DF(img, 380, 0.56, mouth='smug'); d = P(img, 'gd', 790, 0.56, mouth='flat'); d = ImageDraw.Draw(img); hx, hy, S = sp(790, FB, 0.56, 450, 250)
        d.rectangle((hx - 120 * S, hy - 30 * S, hx + 120 * S, hy + 20 * S), fill=BK); text(d, sp(790, FB, 0.56, 450, 700)[:2], "SECURITY", F(FA, 40), fill=WHITE, stroke=4)
        label(d, "A GUARD FOR HIS BELLY BUTTON", WHITE, 880, 66)
    elif k == 'stink':
        if t < T(23): d = DF(img, 540, 0.62, mouth='smug'); stink(d, 380, 1620, t); stink(d, 700, 1620, t + 0.5); label(d, "NO MORE SHOWERS", WHITE, 880, 90)
        else: d = DF(img, 220, 0.5, fb=1880, mouth='smile'); stink(d, 340, 1700, t); d = VW(img, 880, 0.5, fb=1880, mouth='o', eyes='wide'); label(d, "TEAMMATES MOVE LOCKERS", WHITE, 880, 80)
    elif k == 'best':
        if t < T(24) + 3.2: d = VW(img, 540, 0.66, mouth='laugh', arm_up=True); counter(d, "BLOCKS LEADER", (80, 230, 120), 900)
        else: d = DF(img, 540, 0.64, mouth='smile', lint=False, sparkle=True, t=t); label(d, "CLEANEST BELLY BUTTON IN TEXAS", WHITE, 880, 64)
    elif k == 'outro':
        d = DF(img, 540, 0.6, mouth='smug'); vote2(d, "SHOULD FOX CHARGE WEMBY?", "YES", "NO")
