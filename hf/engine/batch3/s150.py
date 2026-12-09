T = lambda i: SENT[i][0]
HR = (152, 0, 46); HB = (20, 20, 20); HY = (249, 160, 27); BK = (20, 20, 20); GAS = (82, 54, 38)
CHARS['ga'] = player('7', GAS, HR, numcol=WHITE, stroke=BK, pants=HR, hair=(20, 15, 10), style='short', beard='full', big=True, trim=HY)
CHARS['kt'] = player('', (178, 128, 92), HB, numcol=WHITE, stroke=HR, pants=HB, hair=(25, 18, 12), style='short', beard='full', trim=HR)
CHARS['bam'] = player('13', (88, 58, 40), HB, numcol=WHITE, stroke=HR, pants=HB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=HR)
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('ga', 'kt', 'bam'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='NIPPLE CORNROWS'), dict(k='day1', t=T(1), title='DAY ONE IN MIAMI'), dict(k='hair', t=T(3), title='KLAY THOMPSON'),
 dict(k='work', t=T(4), title='THE BRAIDING'), dict(k='done', t=T(6), title='TWENTY MINUTES LATER'), dict(k='rit', t=T(8), title='THE RITUAL'),
 dict(k='menu', t=T(10), title='THE MENU'), dict(k='bam', t=T(16), title='BAM ADEBAYO'), dict(k='sched', t=T(17), title='THE SCHEDULE'),
 dict(k='traffic', t=T(19), title='THE TRAFFIC JAM'), dict(k='never', t=T(22), title='NEVER AGAIN'), dict(k='fans', t=T(25), title='MIAMI'),
 dict(k='jan', t=T(27), title='BY JANUARY'), dict(k='outro', t=T(28), title='YOU DECIDE')]
CT = court(HR, HB, name='MIAMI'); LR = lockerroom(HR)
BG = {s['k']: (CT if s['k'] in ('intro', 'done', 'traffic', 'jan', 'outro') else LR) for s in SCENES}
def braids(d, pts, S, n=2, beads=False, xmas=False):
    for (nx, ny) in pts:
        d.ellipse((nx - 16 * S, ny - 16 * S, nx + 16 * S, ny + 16 * S), fill=(60, 38, 28), outline=BK, width=2)
        for b in range(n):
            ang = math.radians(90 + (b - (n - 1) / 2) * min(26, 140 / max(1, n))); L = 115 * S
            for j in range(6):
                q = (j + 1) / 6; x = nx + math.cos(ang) * L * q; y = ny + 14 * S + math.sin(ang) * L * q
                d.ellipse((x - 10 * S, y - 11 * S, x + 10 * S, y + 11 * S), fill=(30, 22, 15), outline=(5, 5, 5), width=2)
            if beads or xmas:
                x = nx + math.cos(ang) * L * 1.15; y = ny + 14 * S + math.sin(ang) * L * 1.15
                c = [(220, 30, 40), (30, 160, 70)][b % 2] if xmas else [HY, HR, WHITE][b % 3]
                d.ellipse((x - 15 * S, y - 15 * S, x + 15 * S, y + 15 * S), fill=c, outline=BK, width=2)
def loose(d, pts, S, t=0):
    rnd = random.Random(5)
    for (nx, ny) in pts:
        d.ellipse((nx - 16 * S, ny - 16 * S, nx + 16 * S, ny + 16 * S), fill=(60, 38, 28), outline=BK, width=2)
        for _ in range(22):
            a = rnd.uniform(0, 6.28); r = rnd.uniform(16, 70) * S; hx, hy = nx + math.cos(a) * r, ny + math.sin(a) * r
            d.arc((hx - 14 * S, hy - 14 * S, hx + 14 * S, hy + 14 * S), rnd.randint(0, 180), rnd.randint(200, 360), fill=(25, 18, 12), width=max(2, int(5 * S)))
def GA(img, x, sc=0.62, fb=None, bare=True, n=0, beads=False, xmas=False, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'ga', x, sc, fb=fb, **kw)
    if bare:
        pts = chest_skin(d, x, fb, sc, GAS, nips=False); S = sc * 1.25
        if n == 0: loose(d, pts, S, t)
        else: braids(d, pts, S, n, beads, xmas)
    return d
def oil(d, x, y, s=1.0):
    d.rounded_rectangle((x - 40 * s, y - 50 * s, x + 40 * s, y + 50 * s), int(10 * s), fill=(250, 245, 230), outline=BK, width=4); d.rectangle((x - 44 * s, y - 70 * s, x + 44 * s, y - 50 * s), fill=(90, 160, 90), outline=BK)
    text(d, (x, y), "OIL", F(FA, int(26 * s)), fill=BK, stroke=0)
def chair(d, x, y):
    d.rounded_rectangle((x - 110, y - 200, x + 110, y), 20, fill=HR, outline=BK, width=6); d.rectangle((x - 140, y, x + 140, y + 50), fill=HR, outline=BK, width=6); d.rectangle((x - 12, y + 50, x + 12, y + 160), fill=(150, 150, 160), outline=BK, width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = GA(img, 640, 0.62, n=3, beads=True, mouth='laugh'); P(img, 'kt', 230, 0.5, fb=1880, mouth='smug', arm_up=True); d = ImageDraw.Draw(img); comb(d, 380, 1560, 1.1)
        label(d, "KLAY. GIANNIS. NIPPLE BRAIDS.", WHITE, 880, 70)
    elif k == 'day1':
        if t < T(2): d = GA(img, 540, 0.62, bare=False, mouth='smile'); label(d, "GIANNIS IN MIAMI", WHITE, 880, 90)
        else: d = GA(img, 640, 0.62, bare=t >= T(2) + 2.5, mouth='smile'); d = P(img, 'kt', 230, 0.52, fb=1880, mouth='o', eyes='wide'); label(d, "NUMBER 7. SHIRT OFF.", WHITE, 880, 86)
    elif k == 'hair':
        if t < T(4): d = GA(img, 540, 0.8, fb=FB + 180, mouth='smile', t=t); label(d, "LONG. CURLY. BEAUTIFUL.", WHITE, 880, 80)
    elif k == 'work':
        d = GA(img, 680, 0.62, n=0 if t < T(5) + 1 else 1, mouth='smile', t=t); d = P(img, 'kt', 250, 0.56, mouth='smug', arm_up=True); d = ImageDraw.Draw(img)
        cx_, cy_ = sp(680, FB, 0.62, 375, 710)[:2]; comb(d, cx_ - 70 + math.sin(t * 12) * 20, cy_, 1.1); oil(d, 140, 1720, 1.0)
        if t < T(5): bubble(d, 250, 990, 460, 110, "I CAN WORK\nWITH THIS.", 46)
        else: label(d, "A COMB. COCONUT OIL.", WHITE, 880, 84)
    elif k == 'done':
        d = GA(img, 540, 0.62, n=3, mouth='laugh', arm_up=t >= T(7))
        if t >= T(7): counter(d, "35 POINTS. 15 REBOUNDS.", HY, 900)
        else: label(d, "PERFECT CORNROWS", HY, 880, 96)
    elif k == 'rit':
        if t < T(9): d = GA(img, 540, 0.62, n=2, mouth='smile'); label(d, "A PREGAME RITUAL", WHITE, 880, 90)
        else: chair(d, 380, 1500); d = P(img, 'kt', 780, 0.56, mouth='smile', arm_up=True); label(d, "THE SALON CHAIR", WHITE, 880, 90)
    elif k == 'menu':
        if t < T(12): d = GA(img, 540, 0.62, n=3, mouth='smug'); board(d, [("BIG GAME?", WHITE), ("TIGHT BRAIDS", HY)], 900)
        elif t < T(14): d = GA(img, 540, 0.62, n=5, mouth='smug'); board(d, [("BACK TO BACK?", WHITE), ("BOX BRAIDS", HY)], 900)
        else: d = GA(img, 540, 0.62, n=3, xmas=True, mouth='laugh'); board(d, [("CHRISTMAS DAY?", WHITE), ("RED AND GREEN", (60, 200, 90))], 900)
    elif k == 'bam':
        d = GA(img, 720, 0.6, n=3, beads=True, mouth='smug'); P(img, 'bam', 280, 0.56, mouth='smile', arm_up=True); d = ImageDraw.Draw(img); mirror(d, 500, 1480, 1.0)
        label(d, "BAM HOLDS THE MIRROR", WHITE, 880, 84)
    elif k == 'sched':
        d.rounded_rectangle((240, 1000, 840, 1500), 16, fill=WHITE, outline=BK, width=8); text(d, (540, 1060), "HEAT SCHEDULE", F(FA, 56), fill=HR, stroke=0)
        rows = [("10:00", "SHOOTAROUND")] + ([("11:00", "BRAIDS")] if t >= T(18) + 1.3 else [])
        for i, (a, b) in enumerate(rows): text(d, (380, 1180 + i * 110), a, F(FA, 52), fill=BK, stroke=0); text(d, (640, 1180 + i * 110), b, F(FA, 52), fill=HR if b == 'BRAIDS' else BK, stroke=0)
    elif k == 'traffic':
        if t < T(20):
            for i, x in enumerate((180, 540, 900)): d.rounded_rectangle((x - 150, 1550, x + 150, 1700), 30, fill=[(200, 60, 60), (60, 120, 200), (230, 230, 230)][i], outline=BK, width=6); d.ellipse((x - 110, 1660, x - 50, 1720), fill=BK); d.ellipse((x + 50, 1660, x + 110, 1720), fill=BK)
            label(d, "KLAY: STUCK IN TRAFFIC", WHITE, 880, 84)
        else: d = GA(img, 540, 0.62, n=0, mouth='o', eyes='wide', t=t); counter(d, "FREE THROWS: 0 FOR 8", (255, 120, 100), 900)
    elif k == 'never':
        if t < T(23): d = GA(img, 540, 0.62, n=3, mouth='flat'); board(d, [("NEVER", WHITE), ("AGAIN", (255, 120, 100))], 900)
        elif t < T(24): d = P(img, 'f0', 300, 0.52, mouth='smile'); d = GA(img, 760, 0.56, n=3, mouth='yell'); bubble(d, 760, 990, 380, 110, "NO.", 70); label(d, "BACKUP BRAIDER", WHITE, 1150, 60)
        else: d = P(img, 'kt', 540, 0.62, mouth='laugh', arm_up=True); comb(d, 720, 1100, 1.3); label(d, "IT HAD TO BE KLAY", WHITE, 880, 90)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.46, fb=1900, mouth='laugh')
        d = ImageDraw.Draw(img)
        for i, x in enumerate((220, 540, 860)):
            S = 0.46 * 1.25; pts = [sp(x, 1900, 0.46, 450 - 75, 710)[:2], sp(x, 1900, 0.46, 450 + 75, 710)[:2]]; braids(d, pts, S, 2)
        label(d, "FAKE NIPPLE BRAIDS" if t < T(26) else "BARBERSHOPS: \"THE GIANNIS\"", WHITE, 880, 74)
    elif k == 'jan':
        if t < T(27) + 3.5: d = GA(img, 540, 0.62, n=4, beads=True, mouth='laugh', arm_up=True); counter(d, "REBOUNDS LEADER", HY, 900)
        else: d = P(img, 'kt', 540, 0.62, mouth='laugh'); comb(d, 720, 1100, 1.3); board(d, [("BRAIDING: 10/10", HY), ("SHOOTING: 7/10", WHITE)], 900)
    elif k == 'outro':
        d = P(img, 'kt', 540, 0.6, mouth='smug', arm_up=True); comb(d, 720, 1100, 1.3); vote2(d, "SHOULD KLAY OPEN A SALON?", "YES", "NO")
