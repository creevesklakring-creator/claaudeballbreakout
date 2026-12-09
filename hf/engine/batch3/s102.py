T = lambda i: SENT[i][0]
BBr = (49, 29, 0); BOr = (255, 60, 0)
CHARS['ss'] = player('2', (105, 70, 48), BBr, numcol=BOr, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), style='short', beard='mustache', trim=BOr)
CHARS['ssh'] = coach((105, 70, 48), (90, 90, 95), hair=(20, 15, 10), style='short', beard='mustache', pants=(60, 60, 65))
CHARS['kc'] = player('1', (95, 62, 44), BBr, numcol=BOr, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), style='short', trim=BOr)
CHARS['nut'] = civ((235, 200, 175), hair=(150, 100, 60), style='swoop', outfit='shirt')
CHARS['sci'] = civ((205, 160, 125), hair=(30, 22, 15), style='short', outfit='shirt')
for i, sk in enumerate([(235, 200, 175), (110, 72, 50), (150, 100, 70)]):
    CHARS['bol%d' % i] = player(str(70 + i * 4), sk, BBr, numcol=BOr, stroke=WHITE, pants=WHITE, big=True, beard='full' if i % 2 else 'stubble', trim=BOr)
SCENES = [dict(k='intro', t=0.0, title='THE MAMA BIRD DIET'), dict(k='dare', t=T(1), title='THE DARE'), dict(k='game', t=T(4), title='THAT SUNDAY'),
 dict(k='lab', t=T(5), title='THE LAB'), dict(k='diet', t=T(9), title='THE TEAM DIET'), dict(k='feed', t=T(16), title='FEEDING TIME'),
 dict(k='scale', t=T(20), title='THE NUTRITIONIST'), dict(k='ol', t=T(21), title='THE O-LINE'), dict(k='road', t=T(23), title='ROAD TRIPS'), dict(k='outro', t=T(24), title='YOU DECIDE')]
FIELD = stadium(BBr, BOr); LOCK = lockerroom((60, 35, 10)); LAB = clinic_bg()
def caf():
    im = grad((235, 225, 200), (210, 195, 165)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(170, 150, 120))
    for i in range(6): d.rectangle((i * 180 + 10, 780, i * 180 + 170, 840), fill=(200, 80, 30)); return im
CAF = caf()
BG = dict(intro=CAF, dare=CAF, game=FIELD, lab=LAB, diet=CAF, feed=LOCK, scale=LOCK, ol=LOCK, road=grad((60, 60, 70), (40, 40, 48)), outro=FIELD)
def glob(d, x, y, s=1.0):
    rnd = random.Random(int(x) // 7)
    for i in range(6):
        ox, oy = rnd.uniform(-22, 22) * s, rnd.uniform(-16, 16) * s; r = rnd.uniform(14, 24) * s
        d.ellipse((x + ox - r, y + oy - r, x + ox + r, y + oy + r), fill=rnd.choice([(200, 170, 110), (180, 140, 90), (120, 160, 70)]), outline=(90, 70, 40), width=2)
def plate(d, x, y, items, s=1.0):
    d.ellipse((x - 220 * s, y - 70 * s, x + 220 * s, y + 70 * s), fill=WHITE, outline=(20, 20, 20), width=6)
    cols = dict(chicken=(210, 160, 90), rice=(250, 250, 240), broccoli=(60, 150, 60), mac=(250, 200, 60))
    for i, it in enumerate(items):
        cx = x - 140 * s + i * 95 * s
        for j in range(5): d.ellipse((cx - 30 * s + (j % 3) * 18 * s, y - 30 * s + (j // 3) * 22 * s, cx + (j % 3) * 18 * s, y - 5 * s + (j // 3) * 22 * s), fill=cols[it], outline=(20, 20, 20), width=2)
def recliner(d, x, y):
    d.rounded_rectangle((x - 230, y - 560, x + 230, y - 100), 60, fill=(120, 70, 40), outline=(20, 20, 20), width=7)
    d.rounded_rectangle((x - 280, y - 250, x + 280, y), 40, fill=(140, 85, 50), outline=(20, 20, 20), width=7)
def feed(img, t, t0, sx=300, kx=730, miss=False):
    d = P(img, 'ss', sx, 0.62, mouth='o', eyes='side_r'); mx, my, S = mouthpt(sx, FB, 0.62)
    d = P(img, 'kc', kx, 0.55, mouth='o', eyes='up'); kx2, ky, S2 = mouthpt(kx, FB, 0.55)
    if miss: ky -= 120 * S2
    p = ((t - t0) % 1.6) / 1.2
    if p <= 1:
        x = mx + (kx2 - mx) * p; y = my + (ky - my) * p - math.sin(p * math.pi) * 180; glob(d, x, y, 1.7)
    elif miss: glob(d, kx2, ky, 1.7)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = feed(img, t, 0); label(d, "SHEDEUR CHEWS. KC EATS.", BOr, 880, 80)
    elif k == 'dare':
        if t < T(2): d = P(img, 'ss', 300, 0.62, mouth='smug'); d = P(img, 'kc', 760, 0.6, mouth='flat', eyes='side_l'); label(d, "A DARE IN THE CAFETERIA", WHITE, 880, 76)
        elif t < T(3): d = feed(img, t, T(2)); label(d, "LIKE A MAMA BIRD", WHITE, 880, 84)
        else:
            for i, x in enumerate((180, 540, 900)): d = P(img, 'bol%d' % i, x, 0.5, fb=1880, mouth='o', eyes='sleep'); drip(d, x, 1400, t + i, (150, 200, 80), 1.2)
            label(d, "EVERYBODY GAGGED", (150, 210, 80), 880, 90)
    elif k == 'game':
        d = P(img, 'kc', 540, 0.66, mouth='laugh', arm_up=True); ball(img, 690, 1060, 1.0); d = ImageDraw.Draw(img)
        board(d, [("9 CATCHES", WHITE), ("200 YARDS", BOr)], y0=820, w=600)
    elif k == 'lab':
        d.rectangle((560, 1400, 1040, 1600), fill=(210, 210, 220), outline=(20, 20, 20), width=6); d.rounded_rectangle((720, 1250, 860, 1400), 14, fill=(200, 230, 240), outline=(20, 20, 20), width=5); glob(d, 790, 1340, 1.4)
        d = P(img, 'sci', 300, 0.6, mouth='o' if t >= T(6) else 'flat', eyes='wide' if t >= T(6) else 'side_r')
        if t < T(7): label(d, "SAMPLE SENT TO THE LAB" if t < T(6) else "THE RESULTS ARE IN", WHITE, 880, 76)
        elif t < T(8): counter(d, "ABSORBS 40% FASTER", (80, 230, 120), 860, 720)
        else: board(d, [("ENZYMES", WHITE), ("VITAMINS", WHITE), ("CONFIDENCE", BOr)], y0=800, w=600)
    elif k == 'diet':
        if t < T(10): d = P(img, 'ss', 540, 0.66, mouth='smug'); label(d, "OFFICIAL TEAM DIET", BOr, 880, 90)
        else:
            d.rectangle((60, 1500, 1020, 1560), fill=(140, 100, 60)); items = [it for tt, it in [(T(11), 'chicken'), (T(12), 'rice'), (T(13), 'broccoli'), (T(14), 'mac')] if t >= tt]
            d = P(img, 'ss', 540, 0.62, fb=1600, mouth='smile' if t < T(15) else 'flat'); plate(d, 540, 1520, items, 1.2)
            if t >= T(15): counter(d, "CHEWS: %d" % min(30, int((t - T(15)) * 14)), (80, 230, 120), 860, 520)
            else: label(d, "4 HOURS BEFORE KICKOFF", WHITE, 880, 80)
    elif k == 'feed':
        recliner(d, 760, 1880)
        if t < T(17): d = P(img, 'ss', 300, 0.62, mouth='flat', eyes='side_r'); d = P(img, 'kc', 760, 0.55, mouth='o', eyes='up'); label(d, "KC IN THE RECLINER. MOUTH OPEN.", WHITE, 880, 68)
        elif t < T(18): d = feed(img, t, T(17), 300, 760); label(d, "BOMBS AWAY", BOr, 880, 96)
        else:
            d = feed(img, t, T(18), 300, 760, miss=True)
            label(d, "MISSED. FOREHEAD." if t < T(19) else "HE SCOOPS IT IN", WHITE, 880, 84)
    elif k == 'scale':
        d.rectangle((640, 1460, 940, 1520), fill=(200, 200, 210), outline=(20, 20, 20), width=5); d.rounded_rectangle((700, 1380, 880, 1460), 10, fill=(40, 40, 45)); text(d, (790, 1420), "0.4 OZ", F(FA, 40), fill=(80, 230, 120), stroke=0); glob(d, 790, 1340, 1.2)
        d = P(img, 'nut', 330, 0.6, mouth='flat', eyes='side_r'); label(d, "EVERY BITE WEIGHED", WHITE, 880, 84)
    elif k == 'ol':
        for i, x in enumerate((160, 420, 680)): d = P(img, 'bol%d' % i, x, 0.5, fb=1880, mouth='o', eyes='side_r')
        d = P(img, 'ss', 920, 0.52, fb=1880, mouth='smug', eyes='side_l')
        if t < T(22): label(d, "THE O-LINE WANTS IN", WHITE, 880, 84)
        else: board(d, [("PRICE PER MOUTHFUL", WHITE), ("$$$", (80, 230, 120))], y0=820, w=720)
    elif k == 'road':
        d.rectangle((0, 1560, W, H), fill=(70, 70, 80)); d = P(img, 'ssh', 540, 0.66, mouth='smug')
        x, y, S = sp(540, FB, 0.66, 450, 800); d.rounded_rectangle((x - 90, y - 60, x + 90, y + 50), 14, fill=(230, 240, 245), outline=(20, 20, 20), width=5); d.rectangle((x - 90, y - 60, x + 90, y - 40), fill=(60, 140, 220)); glob(d, x, y, 1.1)
        stink(d, x, y - 120, t, (255, 180, 120)); label(d, "KEPT WARM IN HIS HOODIE", WHITE, 880, 80)
    elif k == 'outro':
        d = P(img, 'ss', 420, 0.55, mouth='smug'); glob(d, 760, 1600, 2.0); vote(d, "LET SHEDEUR PRE-CHEW YOUR FOOD?")
