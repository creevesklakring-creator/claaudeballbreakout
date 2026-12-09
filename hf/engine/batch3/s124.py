T = lambda i: SENT[i][0]
KB = (0, 107, 182); KO = (245, 132, 38); BK = (20, 20, 20)
CHARS['jb'] = player('11', (125, 84, 58), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(20, 15, 10), style='short', beard='full', trim=KO)
CHARS['kat'] = player('32', (140, 95, 65), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=KO)
CHARS['mb'] = coach((92, 62, 44), (30, 30, 35), hair=(92, 62, 44), style='bald', beard='stubble', pants=(30, 30, 35))
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='shirt')
CHARS['dv'] = player('7', (120, 80, 55), (0, 60, 50), numcol=WHITE, stroke=BK, pants=(0, 60, 50), hair=(20, 15, 10), style='short')
SCENES = [dict(k='intro', t=0.0, title='THE WATER BROKE'), dict(k='q4', t=T(1), title='FOURTH QUARTER'), dict(k='break', t=T(3), title='IT HAPPENED'),
 dict(k='spread', t=T(6), title='THE SPREAD'), dict(k='mb', t=T(7), title='MIKE BROWN'), dict(k='flood', t=T(8), title='ONE FOOT DEEP'),
 dict(k='kat', t=T(9), title='KARL-ANTHONY TOWNS'), dict(k='pool', t=T(10), title='COURTSIDE'), dict(k='refs', t=T(12), title='THE REFS'),
 dict(k='play', t=T(13), title='BRUNSON'), dict(k='champs', t=T(15), title='NEW YORK'), dict(k='outro', t=T(17), title='YOU DECIDE')]
CT = court(KB, KO, name='MADISON SQUARE GARDEN')
BG = {s['k']: CT for s in SCENES}
def water(img, y, t, a=150):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    pts = [(x, y + math.sin(x / 70 + t * 4) * 12) for x in range(0, W + 40, 40)] + [(W, H), (0, H)]
    d.polygon(pts, fill=(60, 150, 230, a)); d.line(pts[:-2], fill=(200, 235, 255, 230), width=8); img.alpha_composite(ov); return ImageDraw.Draw(img)
def gush(d, x, y, t, n=14, s=1.0):
    for i in range(n):
        ph = (t * 1.6 + i / n) % 1; a = math.radians(200 + i * (140 / n)); r = ph * 380 * s
        px, py = x + math.cos(a) * r, y + math.sin(a) * r * 0.5 + ph * ph * 400 * s; q = 16 * s * (1 - ph * 0.5)
        d.ellipse((px - q, py - q, px + q, py + q), fill=(90, 170, 240), outline=(30, 90, 160), width=2)
def popcorn(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y - 70 * s), (x + 50 * s, y - 70 * s), (x + 36 * s, y + 30 * s), (x - 36 * s, y + 30 * s)], fill=(230, 40, 40), outline=BK)
    for i in range(5): d.line((x - 36 * s + i * 18 * s, y - 70 * s, x - 28 * s + i * 14 * s, y + 30 * s), fill=WHITE, width=int(6 * s))
    for i in range(7): px = x - 45 * s + i * 15 * s; d.ellipse((px - 14 * s, y - 95 * s, px + 14 * s, y - 67 * s), fill=(255, 245, 200), outline=(200, 170, 80))
def floaty(d, x, y, s=1.0):
    d.ellipse((x - 34 * s, y - 22 * s, x + 34 * s, y + 22 * s), fill=(255, 140, 40), outline=BK, width=3); d.ellipse((x - 14 * s, y - 8 * s, x + 14 * s, y + 8 * s), fill=(220, 220, 220))
WL = 1620
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jb', 540, 0.64, mouth='o', eyes='wide'); d = water(img, WL, t); label(d, "JALEN BRUNSON", WHITE, 880, 84)
    elif k == 'q4':
        if t < T(2): d = P(img, 'jb', 540, 0.64, mouth='smug'); board(d, [("4TH QUARTER", WHITE), ("NYK 98  BOS 97", (255, 200, 60))], 920)
        else:
            stop = t >= T(2) + 2.2; x = 540 if stop else 300 + (t - T(2)) * 110
            d = P(img, 'jb', x, 0.64, mouth='o' if stop else 'smile', eyes='wide' if stop else 'normal')
            if not stop: speedlines(d, x, 1400, t)
            label(d, "NUMBER 11 DRIVES..." if not stop else "...AND GRABS HIS STOMACH", WHITE, 880, 72)
    elif k == 'break':
        d = P(img, 'jb', 540, 0.64, mouth='o', eyes='wide')
        if t >= T(4): gx, gy, _ = sp(540, FB, 0.64, 450, 1010); gush(d, gx, gy, t, s=1.0 if t < T(5) else 1.5)
        if t < T(4): label(d, "THEN IT HAPPENED", WHITE, 880, 84)
        elif t < T(5): label(d, "WATER.", (120, 190, 255), 880, 130)
        else: label(d, "A LOT OF WATER.", (120, 190, 255), 880, 110)
    elif k == 'spread':
        p = min(1, (t - T(6)) / 3.5); d = P(img, 'jb', 540, 0.6, mouth='o'); gx, gy, _ = sp(540, FB, 0.6, 450, 1010); gush(d, gx, gy, t, s=1.4); d = water(img, 1880 - p * 200, t)
        label(d, ["THE COURT", "THE BASELINE", "THE FIRST ROW"][min(2, int((t - T(6)) / 1.3))], (120, 190, 255), 880, 96)
    elif k == 'mb':
        d = P(img, 'mb', 540, 0.62, mouth='yell', arm_up=True); d.rectangle((850, 1120, 900, 1260), fill=WHITE, outline=BK, width=4); d.rectangle((780, 1100, 970, 1140), fill=WHITE, outline=BK, width=4); d = water(img, 1680, t)
        label(d, "TIMEOUT!" if t < T(7) + 1.4 else "TOO LATE.", WHITE, 880, 100)
    elif k == 'flood':
        p = min(1, (t - T(8)) / 2.5); d = P(img, 'jb', 540, 0.62, mouth='flat'); d = water(img, 1680 - p * 230, t); counter(d, "1 FOOT OF WATER", (120, 190, 255), 1000)
    elif k == 'kat':
        d.rounded_rectangle((260, 1500, 820, 1640), 10, fill=(40, 40, 50), outline=WHITE, width=5); text(d, (540, 1570), "SCORER'S TABLE", F(FA, 40), fill=WHITE, stroke=0)
        d = P(img, 'kat', 540, 0.5, fb=1510, mouth='o', eyes='wide', arm_up=True); d = water(img, 1450, t); label(d, "KAT CLIMBS THE SCORER'S TABLE", WHITE, 880, 64)
    elif k == 'pool':
        for x, key in ((260, 'f1'), (540, 'f2'), (820, 'f1')): P(img, key, x, 0.46, fb=1850, mouth='laugh' if key == 'f2' else 'o')
        d = water(img, 1500, t)
        if t >= T(11): bx = 1150 - (t - T(11)) * 260; popcorn(d, bx, 1500 + math.sin(t * 4) * 8, 0.9)
        label(d, "COURTSIDE SEATS = A POOL" if t < T(11) else "POPCORN, SETTING SAIL", WHITE, 880, 70)
    elif k == 'refs':
        d = P(img, 'ref', 540, 0.62, mouth='flat', arm_up=True)
        for sx in (-1, 1): ax, ay, S = sp(540, FB, 0.62, 450 + sx * 140, 640); floaty(d, ax, ay, 2.2 * S / 0.775)
        d = water(img, 1450, t); label(d, "REFS PUT ON FLOATIES", WHITE, 880, 80)
    elif k == 'play':
        if t < T(14): d = P(img, 'jb', 540, 0.62, mouth='smug'); d = water(img, 1450, t); label(d, "BRUNSON DOES NOT CARE", WHITE, 880, 76)
        elif t < T(14) + 2.6: d = P(img, 'jb', 380, 0.58, mouth='smile'); P(img, 'kat', 720, 0.6, mouth='smile'); d = water(img, 1500, t); label(d, "PICK AND ROLL. ANKLE DEEP.", WHITE, 880, 72)
        else:
            d = P(img, 'jb', 540, 0.6, mouth='laugh', arm_up=True); d = water(img, 1500, t)
            bx = 540 + (t - T(14) - 2.6) * 200; d.ellipse((bx + 80, 1020, bx + 160, 1100), fill=(230, 110, 30), outline=BK, width=5)
            if t >= T(14) + 4: stamp(img, "GAME WINNER", 540, 1150, T(14) + 4, t, color=(240, 140, 30), size=96); d = ImageDraw.Draw(img)
            label(d, "FROM THE DEEP END", (120, 190, 255), 880, 84)
    elif k == 'champs':
        if t < T(16): d = P(img, 'jb', 540, 0.56, fb=1900, mouth='smug'); d = water(img, 1500, t); board(d, [("DEFENDING CHAMPS", (255, 200, 60)), ("NO QUESTIONS ASKED", WHITE)], 920)
        else:
            d.rounded_rectangle((200, 960, 880, 1460), 20, fill=(240, 240, 245), outline=BK, width=8); text(d, (540, 1030), "KNICKS TEAM STORE", F(FA, 54), fill=KB, stroke=0)
            for i in range(3):
                x = 320 + i * 220; d.polygon([(x - 60, 1150), (x + 60, 1150), (x + 45, 1350), (x - 45, 1350)], fill=[KB, KO, KB][i], outline=BK); text(d, (x, 1250), "NY", F(FA, 50), fill=WHITE, stroke=3)
            label(d, "NOW SELLING SWIMSUITS", WHITE, 880, 80)
    elif k == 'outro':
        d = P(img, 'jb', 540, 0.6, mouth='smug'); d = water(img, 1500, t); vote2(d, "WHAT DOES THE GARDEN DELIVER NEXT?", "A TITLE", "TWINS")
