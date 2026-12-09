T = lambda i: SENT[i][0]
AR = (167, 25, 48); BK = (20, 20, 20); PS = (108, 70, 50)
CHARS['mp'] = player('9', PS, AR, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='bald', beard='full', trim=BK)
CHARS['ks'] = coach((238, 205, 182), BK, hair=(110, 78, 50), style='short', pants=(40, 40, 45))
CHARS['kp'] = player('8', (100, 65, 46), AR, numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=BK)
CHARS['lb'] = player('54', (200, 150, 110), (0, 50, 110), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(40, 30, 20), style='short', beard='full', big=True)
CHARS['lb2'] = player('31', (110, 72, 50), (0, 50, 110), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(20, 15, 10), style='short', big=True)
CHARS['tr'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='STEEL NIPPLES'), dict(k='hit', t=T(1), title='FALCONS PRACTICE'), dict(k='down', t=T(4), title='THE DAMAGE'),
 dict(k='ks', t=T(9), title='KEVIN STEFANSKI'), dict(k='reveal', t=T(10), title='THE REVEAL'), dict(k='bell', t=T(12), title='THE KNOCK'),
 dict(k='off', t=T(13), title='THE NEW OFFENSE'), dict(k='low', t=T(17), title='TACKLE HIM LOW'), dict(k='league', t=T(18), title='THE LEAGUE'),
 dict(k='kp', t=T(21), title='KYLE PITTS'), dict(k='nob', t=T(22), title='NO BLITZ'), dict(k='outro', t=T(23), title='YOU DECIDE')]
FLD = stadium(AR, BK); BG = {s['k']: FLD for s in SCENES}
def MP(img, x, sc=0.62, fb=None, bare=False, t=0, lean=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'mp', x, sc, fb=fb, **kw); durag(d, x, fb, sc, t)
    if bare:
        pts = chest_skin(d, x, fb, sc, PS, nips=False); S = sc * 1.25
        for (nx, ny) in pts:
            d.ellipse((nx - 34 * S, ny - 34 * S, nx + 34 * S, ny + 34 * S), fill=(150, 155, 165), outline=BK, width=max(2, int(4 * S)))
            d.line((nx - 20 * S, ny, nx + 20 * S, ny), fill=(80, 80, 90), width=max(2, int(4 * S))); d.line((nx, ny - 20 * S, nx, ny + 20 * S), fill=(80, 80, 90), width=max(2, int(4 * S)))
    return d
def stars(d, x, y, t, s=1.0):
    for i in range(5):
        a = t * 4 + i * 1.256; sx, sy = x + math.cos(a) * 90 * s, y + math.sin(a) * 30 * s
        pts = [(sx + math.cos(math.radians(j * 36 - 90)) * (22 if j % 2 == 0 else 9) * s, sy + math.sin(math.radians(j * 36 - 90)) * (22 if j % 2 == 0 else 9) * s) for j in range(10)]
        d.polygon(pts, fill=(255, 220, 60), outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = MP(img, 540, 0.66, bare=True, t=t, mouth='smug'); label(d, "MICHAEL PENIX JUNIOR", WHITE, 880, 76)
    elif k == 'hit':
        if t < T(3):
            x = 260 + (t - T(1)) * 50; d = MP(img, 700, 0.6, t=t, mouth='smile'); P(img, 'lb', min(520, x), 0.6, mouth='angry'); d = ImageDraw.Draw(img)
            label(d, "NUMBER 9 SCRAMBLES" if t < T(2) + 2 else "CHEST FIRST", WHITE, 880, 84)
        else: d = MP(img, 700, 0.6, t=t, mouth='flat'); P(img, 'lb', 470, 0.6, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); burst(d, 590, 1350, 1.3, "CLANK!", (220, 220, 230)); label(d, "LIKE A FRYING PAN ON A WALL", WHITE, 880, 68)
    elif k == 'down':
        d = MP(img, 760, 0.56, t=t, mouth='smug'); d.ellipse((100, 1640, 560, 1760), fill=(40, 110, 50))
        P(img, 'lb', 330, 0.5, fb=1830, mouth='o', eyes='sleep'); d = ImageDraw.Draw(img); stars(d, 330, 1180, t)
        if t >= T(5): P(img, 'tr', 130, 0.42, fb=1850, mouth='o'); d = ImageDraw.Draw(img)
        if t < T(6): label(d, "COUNTING STARS", WHITE, 880, 96)
        elif t < T(7): label(d, "CONCUSSION.", (255, 90, 80), 880, 110)
        else: counter(d, f"CONCUSSIONS: {1 + int((t - T(7)) / 1.2)}", (255, 90, 80), 1000)
    elif k == 'ks':
        d = P(img, 'ks', 330, 0.6, mouth='o', arm_up=True); MP(img, 760, 0.6, t=t, mouth='flat'); d = ImageDraw.Draw(img); bubble(d, 330, 980, 460, 130, "WHAT'S UNDER\nTHAT JERSEY?", 46)
    elif k == 'reveal':
        z = t >= T(11); d = MP(img, 540, 0.8 if z else 0.64, fb=FB + (180 if z else 0), bare=True, t=t, mouth='smug')
        label(d, "HARD AS TWO STEEL BOLTS" if z else "HE LIFTS IT UP", WHITE, 880, 76)
    elif k == 'bell':
        d = MP(img, 680, 0.62, bare=True, t=t, mouth='smug'); P(img, 'ks', 280, 0.58, mouth='o', eyes='wide', arm_up=True); d = ImageDraw.Draw(img)
        if (t - T(12)) % 1.0 < 0.5: burst(d, 560, 1300, 1.0, "DING!", (255, 220, 60))
        label(d, "IT RINGS LIKE A BELL", WHITE, 880, 84)
    elif k == 'off':
        if t < T(14): d = MP(img, 540, 0.58, fb=1900, t=t, mouth='laugh', arm_up=True); board(d, [("NEW PLAYBOOK", WHITE), ("CHEST FIRST", (255, 200, 60))], 900)
        elif t < T(16): x = 280 + (t - T(14)) * 90; d = MP(img, x, 0.6, t=t, mouth='angry'); speedlines(d, x, 1450, t); label(d, "NO SLIDING. STRAIGHT AHEAD.", WHITE, 880, 72)
        else:
            d = MP(img, 540, 0.6, t=t, mouth='smug')
            for i, (key, x) in enumerate((('lb', 200), ('lb2', 880))): yy = FB - abs(math.sin(t * 5 + i)) * 160; P(img, key, x, 0.48, fb=int(yy), mouth='o', eyes='wide')
            d = ImageDraw.Draw(img); label(d, "PINBALLS", (255, 200, 60), 880, 110)
    elif k == 'low':
        d = MP(img, 640, 0.62, t=t, mouth='smug'); P(img, 'lb', 290, 0.56, fb=FB + 60, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        burst(d, 470, 1350, 0.9, "CLANK!", (220, 220, 230)); label(d, "\"TACKLE HIM LOW!\" HE LEANS FORWARD.", WHITE, 880, 60)
    elif k == 'league':
        if t < T(19):
            for x in (200, 420, 640, 860): P(img, 'tr', x, 0.42, fb=1850, mouth='o')
            d = ImageDraw.Draw(img); label(d, "EXTRA TRAINERS ON EVERY SIDELINE", WHITE, 880, 64)
        elif t < T(20):
            d = P(img, 'lb2', 540, 0.6, mouth='o', eyes='wide'); hx, hy, S = sp(540, FB, 0.6, 450, 260); d.chord((hx - 190 * S, hy - 200 * S, hx + 190 * S, hy + 120 * S), 180, 360, fill=(0, 50, 110), outline=BK, width=6)
            label(d, "TWO HELMETS", WHITE, 880, 100)
        else:
            d = P(img, 'lb', 540, 0.62, mouth='flat'); cx, cy, S = sp(540, FB, 0.62, 450, 720); d.ellipse((cx - 150 * S, cy - 130 * S, cx + 150 * S, cy + 130 * S), fill=(0, 50, 110), outline=BK, width=6)
            d.rectangle((cx - 120 * S, cy + 40 * S, cx + 120 * S, cy + 60 * S), fill=(200, 200, 205)); label(d, "A HELMET ON HIS CHEST", WHITE, 880, 84)
    elif k == 'kp':
        d = P(img, 'kp', 300, 0.6, mouth='laugh', arm_up=True); twists_top(d, 300, FB, 0.6); MP(img, 760, 0.6, bare=True, t=t, mouth='smug'); d = ImageDraw.Draw(img)
        bubble(d, 300, 980, 440, 120, "THE TWIN TOWERS", 46)
    elif k == 'nob':
        d = MP(img, 540, 0.6, t=t, mouth='smug'); P(img, 'lb', 150, 0.46, fb=1880, mouth='o'); P(img, 'lb2', 930, 0.46, fb=1880, mouth='o'); d = ImageDraw.Draw(img)
        board(d, [("BLITZES THIS YEAR", WHITE), ("0", (255, 200, 60))], 900)
    elif k == 'outro':
        d = MP(img, 540, 0.62, bare=True, t=t, mouth='smug'); vote2(d, "SHOULD HE WEAR A NIPPLE HELMET?", "YES", "NO")
