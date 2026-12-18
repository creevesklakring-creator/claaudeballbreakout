T = lambda i: SENT[i][0]
BL = (0, 107, 182); OR = (245, 132, 38); BK = (20, 20, 20); KS = (150, 102, 72); HR = (24, 17, 12); PO = (110, 70, 35)
def bp(num, skin, **kw): return dict(player(num, skin, (245, 245, 248), numcol=BL, stroke=OR, pants=(245, 245, 248), trim=OR, **kw), bball=True)
CHARS['kt'] = bp('32', KS, hair=HR, style='short', beard='full', big=True)
CHARS['jb'] = bp('11', (142, 96, 68), hair=HR, style='short', beard='full'); CHARS['jh'] = bp('3', (176, 126, 92), hair=HR, style='short', beard='stubble')
CHARS['op'] = dict(player('8', (226, 186, 158), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=(110, 72, 40), beard='stubble'), bball=True); CHARS['op2'] = dict(player('21', (120, 80, 58), (200, 40, 50), numcol=WHITE, stroke=BK, pants=(200, 40, 50), hair=HR), bball=True)
CHARS['rf'] = civ((224, 180, 150), hair=(90, 70, 50), style='short', outfit='ref'); CHARS['lg'] = dict(civ((232, 194, 170), hair=(90, 90, 94), style='short', outfit='suit'), glasses=True)
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=BL, pants=(50, 56, 80), trim=OR)
SCENES = [dict(k='intro', t=0.0, title='THE BROWN BALL'), dict(k='prank', t=T(1), title='THE DARE'), dict(k='swish', t=T(3), title='THE FIRST SHOT'), dict(k='look', t=T(5), title='THE IDEA'), dict(k='bath', t=T(8), title='THE RITUAL'),
 dict(k='guard', t=T(9), title='NOBODY GUARDS HIM'), dict(k='reb', t=T(11), title='LOOSE BALLS'), dict(k='refs', t=T(12), title='THE REFS'), dict(k='jb', t=T(13), title='JALEN BRUNSON'), dict(k='hart', t=T(15), title='JOSH HART'),
 dict(k='twelve', t=T(17), title='THE LEAGUE'), dict(k='msg', t=T(19), title='THE GARDEN'), dict(k='forty', t=T(21), title='FORTY A NIGHT'), dict(k='outro', t=T(22), title='YOU DECIDE')]
CT = court(BL, OR, name='NEW YORK'); LR = lockerroom(BL); OF = office_bg()
BG = {s['k']: (LR if s['k'] in ('prank', 'look', 'bath', 'hart') else OF if s['k'] == 'twelve' else CT) for s in SCENES}
def KT(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'kt', x, sc, fb=fb, **kw); hx, hy, S = sp(x, fb, sc, 450, 330)
    for i in range(16): a = math.radians(200 + i * 9.3); X, Y = hx + math.cos(a) * 206 * S, hy + math.sin(a) * 206 * S; q = 24 * S; d.ellipse((X - q, Y - q, X + q, Y + q), fill=HR)
    return d
def JB(img, x, sc=0.6, **kw):
    d = P(img, 'jb', x, sc, **kw); hx, hy, S = sp(x, FB, sc, 450, 330)
    d.chord((hx - 200 * S, hy - 215 * S, hx + 200 * S, hy + 60 * S), 185, 355, fill=HR)
    for s_ in (-1, 1):
        for j in range(3): X = hx + s_ * (190 + j * 14) * S; d.line((X, hy - 60 * S, X + s_ * 10 * S, hy + 200 * S), fill=HR, width=max(4, int(15 * S)))
    return d
def JH(img, x, sc=0.6, **kw):
    d = P(img, 'jh', x, sc, **kw); hx, hy, S = sp(x, FB, sc, 450, 200); d.rounded_rectangle((hx - 200 * S, hy - 30 * S, hx + 200 * S, hy + 40 * S), int(20 * S), fill=WHITE, outline=BK, width=4); return d
def bb(d, x, y, r=50, dirty=True):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=max(2, r // 14)); d.line((x, y - r, x, y + r), fill=BK, width=max(2, r // 14))
    if dirty: [d.ellipse((x + a * r - b * r, y + c * r - b * r, x + a * r + b * r, y + c * r + b * r), fill=PO) for a, b, c in ((-.4, .28, -.3), (.35, .22, .2), (-.1, .18, .5), (.3, .15, -.5))]
def flies(d, x, y, t):
    for i in range(4): a = t * 5 + i * 1.6; fx, fy = x + math.cos(a) * 80, y + math.sin(a * 1.3) * 46; d.ellipse((fx - 7, fy - 7, fx + 7, fy + 7), fill=BK); d.ellipse((fx - 12, fy - 14, fx, fy - 2), fill=(220, 230, 240))
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12); [d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5) for i in range(6)]
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = KT(img, 360, 0.62, mouth='smug'); bb(d, 800, 1500, 90); stink(d, 800, 1380, t); flies(d, 800, 1460, t); label(d, "THE BROWN BALL" if t > 2 else "KARL-ANTHONY TOWNS", WHITE, 880, 86)
    elif k == 'prank': n = int(t >= T(2)); d = KT(img, 380, 0.6, mouth='laugh' if n else 'smug', eyes='side_r'); d.rounded_rectangle((700, 1160, 980, 1700), 12, fill=(240, 240, 245), outline=BK, width=8); text(d, (840, 1230), "WC", F(FA, 80), fill=BK, stroke=0); label(d, ["A LOCKER ROOM PRANK", "JUST ONE TIME"][n], WHITE, 880, 86)
    elif k == 'swish': n = int(t >= T(4)); hoop(d, 780, 1200, 1.1); d = KT(img, 300, 0.58, mouth='o' if not n else 'laugh', arm_up=not n); q = min(1, u / 1.6); bb(d, 360 + 420 * q, 1080 - math.sin(q * 3.14) * 260 + 160 * q, 46); burst(d, 780, 1450, 1.2, "SWISH") if n else None; label(d, ["THEN HE SHOT A THREE", "SWISH"][n], WHITE, 880, 90)
    elif k == 'look':
        n = sum(t >= T(i) for i in (6, 7)); d = KT(img, 400, 0.62, mouth=['o', 'o', 'smug'][n], eyes=['side_r', 'down' if False else 'wide', 'angry'][n])
        if n == 0: bb(d, 820, 1500, 80)
        elif n == 1: d.ellipse((700, 1380, 920, 1600), fill=KS, outline=BK, width=8); [d.ellipse((740 + i * 40, 1440 + (i % 2) * 40, 770 + i * 40, 1470 + (i % 2) * 40), fill=PO) for i in range(4)]
        else: d.ellipse((760, 1000, 900, 1140), fill=(255, 235, 90), outline=BK, width=6); d.rectangle((800, 1140, 860, 1200), fill=(170, 170, 180), outline=BK, width=4)
        label(d, ["HE LOOKED AT THE BALL", "HE LOOKED AT HIS HAND", "A TERRIBLE IDEA"][n], WHITE, 880, 84)
    elif k == 'bath': n = u > 2.6; d.rounded_rectangle((640, 1100, 980, 1720), 12, fill=(240, 240, 245), outline=BK, width=8); d.rectangle((640, 1100, 980, 1180), fill=BL); text(d, (810, 1140), "RESTROOM", F(FA, 50), fill=WHITE, stroke=0); d = KT(img, 330 if n else 760 - 60 * u, 0.58, mouth='laugh' if n else 'smug'); bb(d, 520 if n else 900, 1580, 52, dirty=n); stink(d, 520, 1470, t) if n else None; label(d, "BACK WITH A BIG SMILE" if n else "EVERY GAME, BEFORE TIP OFF", WHITE, 880, 80)
    elif k == 'guard':
        n = int(t >= T(10)); d = KT(img, 330, 0.58, mouth='smug'); bb(d, 470, 1520, 48); flies(d, 470, 1500, t); d = P(img, 'op', 820 + 40 * u, 0.54, angle=8, mouth='yell', eyes='wide', arm_up=bool(n)); label(d, ["NOBODY WANTS TO GUARD HIM", "NO STEALS. EVER."][n], WHITE, 880, 82)
    elif k == 'reb': P(img, 'op', 250, 0.5, mouth='o', eyes='down' if False else 'wide'); d = JH(img, 830, 0.5, mouth='o', eyes='wide'); bb(d, 540, 1740 - abs(math.sin(t * 5)) * 220, 50); flies(d, 540, 1600, t); label(d, "BOTH TEAMS JUST STARE", WHITE, 880, 84)
    elif k == 'refs':
        n = min(2, int(u / 1.4)); d = P(img, 'rf', 540, 0.68, mouth='o', eyes='wide'); a, b, S = sp(540, FB, .68, 450, 820)
        for s_ in (-1, 1):
            hx = a + s_ * 200 * S
            if n == 0: d.ellipse((hx - 40, b - 40, hx + 40, b + 40), fill=(80, 140, 240), outline=BK, width=5)
            elif n == 1: d.rounded_rectangle((hx - 55, b - 60, hx + 55, b + 50), 26, fill=(220, 60, 50), outline=BK, width=6)
        if n == 2: x0, y0, _ = sp(540, FB, .68, 250, 540); x1, y1, _ = sp(540, FB, .68, 650, 1100); d.rounded_rectangle((x0, y0, x1, y1), 60, fill=(250, 210, 40), outline=BK, width=8); text(d, (540, (y0 + y1) / 2), "HAZMAT", F(FA, 80), fill=BK, stroke=0)
        label(d, ["GLOVES", "OVEN MITTS", "HAZMAT SUITS"][n], WHITE, 880, 96)
    elif k == 'jb': n = int(t >= T(14)); d = JB(img, 330, 0.6, mouth='flat', eyes='side_r'); bb(d, 470, 1640, 52, False); d = KT(img, 820, 0.56, mouth='smile', arm_up=True); label(d, ["NO PASSES TO KAT", "NO PASSES AT ALL"][n], WHITE, 880, 88)
    elif k == 'hart': n = int(t >= T(16)); d = JH(img, 280, 0.56, mouth='yell', arm_up=not n); d.rectangle((430, 1100, 760, 1420), fill=WHITE, outline=BK, width=8); text(d, (595, 1180), "TEAM RULE:", F(FA, 52), fill=BK, stroke=0); text(d, (595, 1300), "NO BROWN BALL", F(FA, 50), fill=(200, 40, 50), stroke=0); d = KT(img, 880, 0.5, mouth='smug', arm_up=bool(n)); label(d, ["JOSH HART'S RULE", "KAT VOTED NO"][n], WHITE, 880, 86)
    elif k == 'twelve':
        n = int(t >= T(18)); d = P(img, 'lg', 230, 0.52, mouth='flat' if not n else 'o', eyes='normal' if not n else 'wide')
        for i in range(12): bb(d, 470 + (i % 4) * 150, 1200 + (i // 4) * 150, 56, dirty=n)
        label(d, ["TWELVE BALLS PER TEAM", "HE GOT TO ALL TWELVE"][n], WHITE, 880, 86)
    elif k == 'msg': n = int(t >= T(20)); [P(img, 'fan', x, 0.46, mouth='o', eyes='wide') for x in (180, 540, 900)]; d = ImageDraw.Draw(img); stink(d, 540, 1100, t, (150, 190, 80)); [d.rectangle((x - 40, 1310, x + 40, 1340), fill=WHITE, outline=BK, width=4) for x in ((180, 540, 900) if n else ())]; label(d, ["SMELLS LIKE A FARM", "NOSE PLUGS: SOLD OUT"][n], WHITE, 880, 86)
    elif k == 'forty': d = KT(img, 540, 0.6, mouth='laugh', arm_up=True); bb(d, 760, 1020, 46); counter(d, "40 POINTS A NIGHT", (120, 230, 120), 860, 740)
    elif k == 'outro': d = KT(img, 330, 0.54, mouth='smug'); bb(d, 760, 1620, 70); stink(d, 760, 1520, t); vote2(d, "WOULD YOU GUARD HIM?", "YES", "NO")
