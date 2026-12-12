T = lambda i: SENT[i][0]
TB = (0, 125, 195); TO = (239, 70, 40); BK = (20, 20, 20); SS = (92, 60, 42)
CHARS['sga'] = dict(player('2', SS, TB, numcol=WHITE, stroke=TO, pants=TB, hair=(18, 12, 8), style='short', beard='stubble', big=True), bball=True)
CHARS['sgac'] = civ(SS, hair=(18, 12, 8), style='short', beard='stubble', outfit='suit')
CHARS['bibi'] = civ((235, 200, 180), hair=(225, 225, 228), style='swoop', outfit='suit')
CHARS['chet'] = dict(player('7', (240, 210, 190), TB, numcol=WHITE, stroke=TO, pants=TB, hair=(150, 120, 80), style='short'), bball=True)
CHARS['ref'] = civ((200, 160, 130), hair=(60, 45, 30), style='short', outfit='ref')
SCENES = [dict(k='intro', t=0.0, title='BEST FRIENDS'), dict(k='text', t=T(1), title='A WRONG NUMBER'), dict(k='bff', t=T(5), title='THREE HOURS LATER'),
 dict(k='ladder', t=T(7), title='THE MVP LADDER'), dict(k='ft', t=T(9), title='6 AM PEP TALK'), dict(k='gifts', t=T(14), title='THE GIFTS'),
 dict(k='court', t=T(18), title='COURTSIDE IN OKC'), dict(k='chet', t=T(19), title='CHET HOLMGREN'), dict(k='dinner', t=T(21), title='DINNER'),
 dict(k='score', t=T(23), title='THE RUN'), dict(k='point', t=T(26), title='GAME WINNERS'), dict(k='mvp', t=T(27), title='MVP'),
 dict(k='outro', t=T(29), title='YOU DECIDE')]
CT = court(TB, TO, name='OKLAHOMA CITY'); HB = hotel_bg(); NB = night_bg()
BG = {s['k']: (HB if s['k'] in ('text', 'bff', 'dinner') else CT) for s in SCENES}
def braids(d, cx, fb, sc):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 200)
    for i in range(7): x = hx + (i - 3) * 38 * S; d.line((x, hy - 60 * S, x + 6 * S, hy + 40 * S), fill=(45, 30, 20), width=max(2, int(9 * S)))
def SGA(img, x, sc=0.62, key='sga', **kw):
    d = P(img, key, x, sc, **kw); braids(d, x, FB, sc); return d
def phone(d, x, y, s=1.0, txt=''):
    d.rounded_rectangle((x - 70 * s, y - 130 * s, x + 70 * s, y + 130 * s), int(20 * s), fill=(30, 30, 35), outline=BK, width=4)
    d.rounded_rectangle((x - 60 * s, y - 115 * s, x + 60 * s, y + 115 * s), int(12 * s), fill=(210, 230, 250))
    if txt: text(d, (x, y), txt, F(FA, int(26 * s)), fill=(30, 60, 140), stroke=0)
def bracelet(d, x, y, s=1.0):
    for i in range(8): a = i / 8 * 2 * math.pi; d.ellipse((x + math.cos(a) * 40 * s - 10 * s, y + math.sin(a) * 25 * s - 10 * s, x + math.cos(a) * 40 * s + 10 * s, y + math.sin(a) * 25 * s + 10 * s), fill=[TO, TB, (250, 220, 60), WHITE][i % 4], outline=BK)
def scarf(d, cx, fb, sc, col=TO):
    S = sc * 1.25; hx, hy, _ = sp(cx, fb, sc, 450, 560)
    d.rounded_rectangle((hx - 120 * S, hy - 20 * S, hx + 120 * S, hy + 40 * S), int(20 * S), fill=col, outline=BK, width=3); d.rectangle((hx + 40 * S, hy + 20 * S, hx + 90 * S, hy + 200 * S), fill=col, outline=BK, width=3)
def foam(d, x, y, s=1.0):
    d.polygon([(x - 40 * s, y + 80 * s), (x + 40 * s, y + 80 * s), (x + 40 * s, y - 20 * s), (x + 10 * s, y - 20 * s), (x + 10 * s, y - 130 * s), (x - 20 * s, y - 130 * s), (x - 20 * s, y - 20 * s), (x - 40 * s, y - 20 * s)], fill=TO, outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = SGA(img, 330, 0.58, mouth='smile'); d = P(img, 'bibi', 780, 0.58, mouth='smile'); bracelet(d, 540, 1500, 1.2); label(d, "SHAI + BIBI", WHITE, 880, 84)
    elif k == 'text':
        n = sum(t >= T(i) for i in (2, 3, 4)); d = SGA(img, 330, 0.58, key='sgac', mouth='o' if n == 2 else 'smile'); phone(d, 760, 1380, 1.4, ["NEW TEXT", "TO: BARBER?", "SENT TO BIBI", "BIBI: HELLO!"][n])
        label(d, ["A WRONG NUMBER", "TEXTING HIS BARBER", "IT WENT TO BIBI", "BIBI WROTE BACK"][n], WHITE, 880, 78)
    elif k == 'bff':
        n = int(t >= T(6)); d = SGA(img, 330, 0.58, key='sgac', mouth='laugh'); d = P(img, 'bibi', 780, 0.58, mouth='laugh')
        if n == 0: counter(d, "3 HOURS ABOUT SHOES", (255, 220, 60), 900)
        else: bracelet(d, 540, 1500, 1.2); label(d, "BEST FRIENDS BY MORNING", WHITE, 880, 76)
    elif k == 'ladder':
        n = int(t >= T(8)); d.rectangle((560, 1000, 980, 1600), fill=(25, 25, 30), outline=(80, 80, 90), width=8)
        for i in range(6): text(d, (770, 1060 + i * 90), f"#{i + 7 if i < 5 else 12}  {'SHAI' if i == 5 else '...'}", F(FA, 44), fill=TO if i == 5 else WHITE, stroke=0)
        if n == 0: d = SGA(img, 300, 0.56, mouth='flat'); label(d, "A SLOW START: #12", WHITE, 880, 80)
        else: d = P(img, 'bibi', 300, 0.56, mouth='yell', eyes='angry', arm_up=True); bubble(d, 300, 990, 420, 100, "NOT HAVING IT", 48)
    elif k == 'ft':
        n = sum(t >= T(i) for i in (10, 11, 12, 13))
        if n < 4:
            d = SGA(img, 330, 0.56, mouth='o' if n == 0 else 'smile'); d.rounded_rectangle((600, 1100, 960, 1620), 30, fill=(30, 30, 35), outline=BK, width=6); d.rectangle((620, 1130, 940, 1590), fill=(120, 150, 190))
            d = P(img, 'bibi', 780, 0.3, fb=1590, mouth='yell')
            if n == 0: label(d, "FACETIME AT 6 AM", WHITE, 880, 80)
            else: bubble(d, 780, 990, 400, 100, ["WAKE UP!", "DRINK WATER!", "GET TO THE LINE!"][n - 1], 48)
        else: d = SGA(img, 540, 0.6, eyes='sleep', mouth='smile', arm_up=True); zzz(d, 700, 1150, t); ball(img, 700, 1000, 0.6); d = ImageDraw.Draw(img); label(d, "FREE THROWS IN HIS SLEEP", WHITE, 880, 74)
    elif k == 'gifts':
        n = sum(t >= T(i) for i in (15, 16, 17)); d = SGA(img, 330, 0.56, key='sgac', mouth='laugh'); d = P(img, 'bibi', 780, 0.56, mouth='smile')
        if n >= 1: bracelet(d, 330, 1560, 0.8); bracelet(d, 780, 1560, 0.8)
        if n >= 2: scarf(d, 330, FB, 0.56); scarf(d, 780, FB, 0.56)
        if n >= 3: d.rectangle((0, 1150, 120, 1260), fill=(40, 40, 45)); d.ellipse((20, 1170, 100, 1240), fill=(200, 220, 255)); d.rectangle((960, 1150, W, 1260), fill=(40, 40, 45)); d.ellipse((980, 1170, 1060, 1240), fill=(200, 220, 255))
        label(d, ["THEN THE GIFTS", "FRIENDSHIP BRACELETS", "MATCHING SCARVES", "MATCHING TUNNEL FITS"][n], WHITE, 880, 76)
    elif k == 'court':
        d = P(img, 'bibi', 540, 0.6, mouth='yell' if int(t) % 2 else 'smile', arm_up=True); foam(d, 720, 1120, 1.0)
        label(d, "BIBI COURTSIDE IN OKC" if t < T(18) + 4 else "YELLING AT THE REFS", WHITE, 880, 76)
    elif k == 'chet':
        n = int(t >= T(20)); d = P(img, 'chet', 330, 0.6, mouth='o'); d = SGA(img, 790, 0.58, mouth='smile')
        if n == 0: bubble(d, 330, 990, 420, 100, "WHO'S THE NEW GUY?", 42)
        else: bubble(d, 790, 990, 420, 100, "MY BEST FRIEND", 48)
    elif k == 'dinner':
        n = int(t >= T(22)); d = SGA(img, 300, 0.56, key='sgac', mouth='smile'); d = P(img, 'bibi', 790, 0.56, mouth='yell' if n else 'smile', arm_up=n == 1)
        d.rectangle((380, 1560, 700, 1620), fill=(140, 90, 50), outline=BK, width=4)
        label(d, ["DINNER AFTER EVERY HOME GAME", "BIBI ORDERS FOR THE TABLE"][n], WHITE, 880, 70)
    elif k == 'score':
        n = sum(t >= T(i) for i in (24, 25)); d = SGA(img, 540, 0.62, mouth='laugh', arm_up=True)
        counter(d, ["SHAI: 40 A NIGHT", "SHAI: 45 A NIGHT", "THUNDER: 12 STRAIGHT"][n], TO, 900)
    elif k == 'point':
        d = SGA(img, 330, 0.56, mouth='smug', arm_up=True); d = P(img, 'bibi', 790, 0.52, fb=1880, mouth='laugh', arm_up=True); label(d, "POINT. POINT BACK.", WHITE, 880, 80)
    elif k == 'mvp':
        n = int(t >= T(28)); d = SGA(img, 540, 0.6, key='sgac' if n else 'sga', mouth='laugh', arm_up=n == 0)
        if n == 0:
            d.polygon([(760, 1300), (860, 1300), (840, 1420), (780, 1420)], fill=(240, 200, 60), outline=BK); d.rectangle((770, 1420, 850, 1470), fill=(90, 60, 30)); counter(d, "#12 TO #1: MVP", (255, 220, 60), 900)
        else: podium(d, 540, 1600); label(d, "THANKS TO MY BEST FRIEND", WHITE, 880, 74)
    elif k == 'outro':
        d = SGA(img, 330, 0.56, mouth='smug'); d = P(img, 'bibi', 790, 0.52, mouth='smile'); vote2(d, "IS BIBI THE REAL REASON?", "YES", "NO")
