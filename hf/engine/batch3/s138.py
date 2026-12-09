T = lambda i: SENT[i][0]
BO = (251, 79, 20); BK = (20, 20, 20)
CHARS['jb'] = player('9', (235, 200, 175), BO, numcol=BK, stroke=WHITE, pants=BK, hair=(110, 80, 50), style='short', trim=BK)
CHARS['jbs'] = coach((235, 200, 175), (30, 30, 35), hair=(110, 80, 50), style='short', pants=(30, 30, 35))
CHARS['ch'] = player('1', (85, 55, 38), BO, numcol=BK, stroke=WHITE, pants=BK, hair=(20, 15, 10), style='short', beard='full', trim=BK)
CHARS['zt'] = coach((235, 200, 180), BK, hair=(110, 80, 50), style='short', pants=BK)
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['op'] = player('97', (110, 72, 50), (60, 80, 140), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(20, 15, 10), style='short', big=True)
CHARS['in'] = civ((225, 195, 170), hair=(80, 60, 40), style='short', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((180, 130, 95), (25, 18, 12), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((160, 115, 85), (30, 22, 15), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='THE SOMBRERO'), dict(k='wed', t=T(1), title='THE WEDDING'), dict(k='click', t=T(5), title='IT CLICKED'),
 dict(k='tunnel', t=T(8), title='SUNDAY'), dict(k='zt', t=T(9), title='ZAC TAYLOR'), dict(k='rule', t=T(10), title='THE RULEBOOK'),
 dict(k='game', t=T(12), title='GAME TIME'), dict(k='bounce', t=T(14), title='THE BRIM'), dict(k='sun', t=T(16), title='DEEP BALLS'),
 dict(k='ch', t=T(17), title="JA'MARR CHASE"), dict(k='insp', t=T(18), title='THE LEAGUE'), dict(k='fans', t=T(20), title='THE CELEBRATION'), dict(k='outro', t=T(22), title='YOU DECIDE')]
FLD = stadium(BO, BK)
def hall():
    im = grad((120, 60, 90), (80, 40, 70)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(140, 100, 70))
    cols = [(230, 60, 60), (250, 200, 50), (60, 170, 90), (70, 130, 230), (240, 120, 200)]
    for r in range(2):
        pts = [(x, 980 + r * 120 + (30 if (x // 90) % 2 else 0)) for x in range(-20, W + 100, 90)]; d.line(pts, fill=(240, 240, 240), width=3)
        for i, (x, y) in enumerate(pts[:-1]): d.polygon([(x, y), (x + 60, y + 5), (x + 30, y + 60)], fill=cols[(i + r) % 5])
    return im
HALL = hall()
BG = {s['k']: (HALL if s['k'] in ('wed', 'click') else FLD) for s in SCENES}
def JB(img, x, sc=0.6, fb=None, hat=True, key='jb', **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw)
    if hat: sombrero(d, x, fb, sc)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JB(img, 540, 0.62, mouth='laugh', arm_up=True); label(d, "JOE BURROW", WHITE, 880, 96)
    elif k == 'wed':
        on = t >= T(3) + 0.5
        d = P(img, 'f1', 260, 0.5, fb=1880, mouth='laugh', arm_up=not on); P(img, 'f3', 830, 0.5, fb=1880, mouth='laugh'); JB(img, 540, 0.56, key='jbs', hat=on, mouth='o' if not on else 'smile'); d = ImageDraw.Draw(img)
        if not on: sombrero(d, 330, 1880, 0.32)
        lab = "THE RECEPTION" if t < T(3) else ("A REAL ONE" if t < T(4) else "HUGE BRIM. GOLD STITCHING.")
        label(d, lab, WHITE, 880, 84)
    elif k == 'click':
        d = JB(img, 540, 0.6, key='jbs', mouth='laugh', arm_up=int(t * 2) % 2 == 0)
        for x in (200, 880): P(img, 'f%d' % (0 if x < 500 else 2), x, 0.44, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); label(d, "IT CLICKED" if t < T(6) else ("HE LOVES IT" if t < T(7) else "THE TRADITION. THE MUSIC. ALL OF IT."), WHITE, 880, 70)
    elif k == 'tunnel':
        x = 200 + (t - T(8)) * 70; d = JB(img, x, 0.6, mouth='smug'); label(d, "OUT OF THE TUNNEL, IN THE SOMBRERO", WHITE, 880, 60)
    elif k == 'zt':
        d = P(img, 'zt', 300, 0.6, mouth='o', eyes='wide'); JB(img, 770, 0.58, mouth='smile'); d = ImageDraw.Draw(img); text(d, (300, 1060), "...", F(FA, 120), fill=WHITE, stroke=8); label(d, "ZAC TAYLOR STARES", WHITE, 880, 84)
    elif k == 'rule':
        d = P(img, 'ref', 540, 0.6, mouth='o'); d.rounded_rectangle((600, 1240, 760, 1360), 8, fill=(200, 40, 40), outline=BK, width=5); text(d, (680, 1300), "RULES", F(FA, 32), fill=WHITE, stroke=0)
        label(d, "THE REFS CHECK THE RULEBOOK" if t < T(11) else "NOTHING AGAINST SOMBREROS", WHITE, 880, 70)
    elif k == 'game':
        d = JB(img, 540, 0.6, mouth='laugh', arm_up=True); label(d, "THE WHOLE GAME IN IT" if t < T(13) else "AND IT WORKED", WHITE, 880, 90)
    elif k == 'bounce':
        d = JB(img, 700, 0.58, mouth='smug'); x = 330 - abs(math.sin((t - T(14)) * 3)) * 140
        P(img, 'op', x, 0.56, fb=FB + int(abs(math.sin((t - T(14)) * 3)) * 40), mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        if abs(math.sin((t - T(14)) * 3)) < 0.3: burst(d, 470, 1120, 0.8, "BOING!")
        label(d, "DEFENDERS BOUNCE OFF THE BRIM" if t < T(15) else "PASS RUSHERS FALL OVER", WHITE, 880, 70)
    elif k == 'sun':
        d.ellipse((840, 960, 1000, 1120), fill=(255, 220, 70)); d = JB(img, 540, 0.6, mouth='smug', arm_up=True); label(d, "NO SUN IN HIS EYES", WHITE, 880, 90)
    elif k == 'ch':
        d = P(img, 'ch', 540, 0.6, mouth='laugh', arm_up=True); sombrero(d, 540, FB, 0.6, col=(180, 60, 40)); label(d, "TIPPING THE BRIM", WHITE, 880, 96)
    elif k == 'insp':
        d = P(img, 'in', 300, 0.58, mouth='flat'); JB(img, 760, 0.58, mouth='smile'); d = ImageDraw.Draw(img)
        d.rounded_rectangle((380, 1450, 500, 1580), 8, fill=WHITE, outline=BK, width=4)
        if t >= T(19): stamp(img, "PASSED", 540, 1250, T(19), t, color=(40, 160, 70), size=110); d = ImageDraw.Draw(img)
        label(d, "SAFETY INSPECTION", WHITE, 880, 90)
    elif k == 'fans':
        cols = [(230, 60, 60), (60, 170, 90), (70, 130, 230), (250, 200, 50)]
        for i, x in enumerate((160, 400, 680, 920)): P(img, 'f%d' % i, x, 0.42, fb=1880 - int(abs(math.sin(t * 4 + i)) * 40), mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img)
        for i, x in enumerate((160, 400, 680, 920)): sombrero(d, x, 1880 - int(abs(math.sin(t * 4 + i)) * 40), 0.42, col=cols[i])
        label(d, "SOMBREROS IN THE STANDS" if t < T(21) else "THE FAMILY DANCES AT EVERY GAME", WHITE, 880, 68)
    elif k == 'outro':
        d = JB(img, 540, 0.6, mouth='smug'); vote2(d, "SHOULD THE BENGALS ALL SWITCH?", "YES", "NO")
