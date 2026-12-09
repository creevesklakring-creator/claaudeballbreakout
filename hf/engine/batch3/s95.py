T = lambda i: SENT[i][0]
GB = (1, 35, 82); GR = (163, 13, 45); GGr = (165, 165, 170); PO = (110, 70, 35)
CHARS['jw'] = player('19', (100, 66, 46), GB, numcol=WHITE, stroke=GR, pants=GGr, hair=(20, 15, 10), style='short', beard='full', trim=GR)
CHARS['jwc'] = coach((100, 66, 46), (60, 100, 60), hair=(20, 15, 10), style='short', beard='full', pants=(110, 90, 60))
CHARS['jd'] = civ((238, 205, 180), hair=(120, 85, 50), style='swoop', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE POOP SOMMELIER'), dict(k='camp', t=T(1), title='THE CAMPING TRIP'), dict(k='rac', t=T(3), title='THE VERDICT'),
 dict(k='spoon', t=T(7), title='THE HABIT'), dict(k='bush', t=T(9), title='PRACTICE'), dict(k='notes', t=T(14), title='TASTING NOTES'),
 dict(k='car', t=T(16), title='THE PARKING LOT'), dict(k='bear', t=T(19), title='THE BEAR TEST'), dict(k='nobody', t=T(25), title='THE MYSTERY'),
 dict(k='tv', t=T(26), title='PREGAME SHOW'), dict(k='teeth', t=T(27), title='HYGIENE'), dict(k='outro', t=T(28), title='YOU DECIDE')]
def forest():
    im = grad((140, 190, 220), (200, 225, 235)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(90, 120, 60))
    for x in (60, 300, 860, 1040): d.rectangle((x - 30, 700, x + 30, 1560), fill=(100, 70, 45)); d.ellipse((x - 160, 450, x + 160, 850), fill=(50, 110, 60))
    d.polygon([(560, 1300), (420, 1560), (700, 1560)], fill=(200, 120, 50), outline=(120, 70, 30)); return im
def lot():
    im = grad((150, 190, 230), (210, 230, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(80, 80, 85))
    for x in range(60, 1080, 260): d.rectangle((x, 1500, x + 10, 1900), fill=(240, 240, 240))
    return im
FOR = forest(); LOT = lot(); FIELD = stadium(GB, GR); LOCK = lockerroom((20, 45, 90)); STUDIO = grad((30, 40, 70), (15, 20, 35))
BG = dict(intro=FOR, camp=FOR, rac=FOR, spoon=LOCK, bush=FIELD, notes=LOCK, car=LOT, bear=FIELD, nobody=FIELD, tv=STUDIO, teeth=LOCK, outro=FIELD)
def poop(d, x, y, s=1.0, col=PO):
    for i, (w, h) in enumerate([(70, 26), (54, 22), (36, 18)]):
        yy = y - i * 20 * s; d.ellipse((x - w * s, yy - h * s, x + w * s, yy + h * s), fill=col, outline=(60, 35, 15), width=max(2, int(4 * s)))
def pellets(d, x, y, s=1.0):
    for i in range(6): d.ellipse((x - 60 * s + (i % 3) * 40 * s, y - 15 * s + (i // 3) * 22 * s, x - 40 * s + (i % 3) * 40 * s, y + 5 * s + (i // 3) * 22 * s), fill=(70, 45, 25))
def spoon(d, x, y, s=1.0, a=-0.6):
    d.line((x, y, x + math.cos(a) * 140 * s, y + math.sin(a) * 140 * s), fill=(200, 200, 210), width=int(12 * s)); d.ellipse((x - 26 * s, y - 18 * s, x + 26 * s, y + 18 * s), fill=(220, 220, 230), outline=(150, 150, 160), width=3)
def bear(d, x, y, s=1.0, blind=True):
    d.ellipse((x - 200 * s, y - 260 * s, x + 200 * s, y + 40 * s), fill=(40, 30, 25))
    hx, hy = x, y - 330 * s; d.ellipse((hx - 120 * s, hy - 110 * s, hx + 120 * s, hy + 110 * s), fill=(40, 30, 25))
    for k in (-1, 1): d.ellipse((hx + k * 90 * s - 40 * s, hy - 130 * s, hx + k * 90 * s + 40 * s, hy - 50 * s), fill=(40, 30, 25))
    d.ellipse((hx - 55 * s, hy + 10 * s, hx + 55 * s, hy + 90 * s), fill=(120, 90, 60)); d.ellipse((hx - 18 * s, hy + 20 * s, hx + 18 * s, hy + 45 * s), fill=(15, 10, 10))
    if blind: d.rectangle((hx - 125 * s, hy - 45 * s, hx + 125 * s, hy + 5 * s), fill=(200, 30, 40))
    else:
        for k in (-1, 1): d.ellipse((hx + k * 45 * s - 12 * s, hy - 30 * s, hx + k * 45 * s + 12 * s, hy - 6 * s), fill=WHITE)
def honeybun(d, x, y, s=1.0):
    d.ellipse((x - 80 * s, y - 40 * s, x + 80 * s, y + 40 * s), fill=(210, 150, 80), outline=(140, 90, 40), width=4)
    for r in (55, 35, 15): d.arc((x - r * s, y - r * 0.5 * s, x + r * s, y + r * 0.5 * s), 0, 300, fill=(150, 90, 40), width=4)
def notebook(d, x, y, s=1.0, lines=()):
    d.rounded_rectangle((x - 260 * s, y - 180 * s, x + 260 * s, y + 180 * s), 14, fill=(250, 245, 215), outline=(140, 130, 90), width=6)
    for i, (ln, c) in enumerate(lines): text(d, (x, y - 120 * s + i * 70 * s), ln, F(FL, int(40 * s)), fill=c, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        poop(d, 820, 1800, 1.2); d = P(img, 'jw', 380, 0.64, mouth='smug', eyes='side_l', arm_up=True); x, y, S = sp(380, FB, 0.64, 680, 200); spoon(d, x, y - 40, 1.0, 2.3)
        label(d, "JAMEIS TASTES ANIMAL POOP", (160, 110, 60), 880, 70)
    elif k == 'camp':
        poop(d, 760, 1800, 1.0); d = P(img, 'jwc', 420, 0.62, mouth='o' if t < T(2) + 3 else 'smile', eyes='wide', arm_up=t >= T(2))
        if t >= T(2): x, y, S = sp(420, FB, 0.62, 680, 200); poop(d, x, y + 10, 0.5)
        label(d, step(t, [(T(1), "A CAMPING TRIP"), (T(2), "PICKED IT UP"), (T(2) + 2.0, "SNIFFED IT"), (T(2) + 3.3, "*LICK*")]), WHITE, 880, 84)
    elif k == 'rac':
        d = P(img, 'jwc', 540, 1.2, fb=FB + 480, mouth='smug', eyes='side_l')
        if t < T(6): bubble(d, 540, 960, 800, 170, step(t, [(T(3), "\"RACCOON.\""), (T(4), "\"RACCOON. ATE A CRAWFISH.\""), (T(5), "\"...MAYBE TUESDAY.\"")]), 54)
        else: label(d, "HE WAS RIGHT", (80, 230, 120), 900, 90)
    elif k == 'spoon':
        d = P(img, 'jw', 540, 0.66, mouth='smile', arm_up=t >= T(8)); x, y, S = sp(540, FB, 0.66, 680, 200)
        if t >= T(8): spoon(d, x, y - 40, 1.2, 2.3); label(d, "A SILVER SPOON IN HIS HELMET", WHITE, 880, 66)
        else: label(d, "HE COULDN'T STOP", WHITE, 880, 84)
    elif k == 'bush':
        for i in range(4): d.ellipse((60 + i * 260, 1400, 320 + i * 260, 1700), fill=(40, 110, 50))
        d = P(img, 'jw', 540, 0.6, mouth='smile', eyes='side_l', arm_up=True); x, y, S = sp(540, FB, 0.6, 680, 200); spoon(d, x, y - 40, 1.0, 2.3)
        names = [(T(9), "TO THE BUSHES"), (T(10), "DEER"), (T(11), "GOOSE"), (T(12), "SQUIRREL"), (T(13), "POSSUM WITH A COLD")]; label(d, step(t, names), (200, 160, 90), 880, 80)
        if t >= T(10): pellets(d, 800, 1800, 1.0)
        if t >= T(11): poop(d, 240, 1800, 0.7, (120, 110, 60))
    elif k == 'notes':
        d = P(img, 'jw', 230, 0.5, fb=1900, mouth='smug', eyes='side_l')
        notebook(d, 640, 1300, 0.95, [("TASTING NOTES", GR), ("DEER: NUTTY", (40, 40, 40)), ("GOOSE: BRIGHT", (40, 40, 40)), ("\"EARTHY, HINT OF", (100, 70, 35)), ("BIRDSEED\"", (100, 70, 35))][:2 + (2 if t >= T(15) else 1)] if t < T(15) else [("TASTING NOTES", GR), ("DEER: NUTTY", (40, 40, 40)), ("GOOSE: BRIGHT", (40, 40, 40)), ("\"EARTHY, HINT OF", (100, 70, 35)), ("BIRDSEED\"", (100, 70, 35))])
        d.rectangle((90, 1180, 190, 1320), fill=(230, 230, 235), outline=(120, 120, 130), width=5); text(d, (140, 1250), "SPIT", F(FL, 32), fill=(80, 80, 90), stroke=0)
    elif k == 'car':
        car(d, 760, 1650, (200, 60, 60), 2.0); d = P(img, 'jd', 980, 0.42, fb=1880, mouth='o', eyes='wide'); d = P(img, 'jwc', 420, 0.62, mouth='o', eyes='side_l')
        if t < T(17): label(d, "JAXSON DART CAUGHT HIM", WHITE, 880, 76)
        else: bubble(d, 420, 960, 760, 150, "\"PIGEON.\"" if t < T(18) else "\"VERY CONFIDENT PIGEON.\"", 54)
    elif k == 'bear':
        bear(d, 760, 1800, 1.0); d = P(img, 'jw', 300, 0.6, mouth='smug', eyes='side_l')
        lab = step(t, [(T(19), "THE BEAR TEST"), (T(20), "BLINDFOLDED"), (T(21), "ONE LICK"), (T(22), "\"BLACK BEAR.\""), (T(23), "\"MALE.\""), (T(24), "\"ATE A HONEY BUN.\"")])
        label(d, lab, (200, 160, 90), 880, 80)
        if t >= T(24): honeybun(d, 560, 1080, 1.3)
    elif k == 'nobody':
        bear(d, 540, 1820, 1.0, blind=False); honeybun(d, 760, 1350, 1.2); text(d, (540, 1000), "???", F(FL, 140), fill=WHITE, stroke=10)
    elif k == 'tv':
        d.rectangle((80, 760, 1000, 1500), fill=(15, 15, 20), outline=(80, 80, 90), width=14); d.rectangle((110, 790, 970, 1470), fill=(90, 150, 70))
        P(img, 'jw', 540, 0.5, fb=1470, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img); x, y, S = sp(540, 1470, 0.5, 680, 200); spoon(d, x, y - 30, 0.9, 2.3)
        d.rectangle((110, 1380, 970, 1470), fill=GR); text(d, (540, 1425), "JAMEIS TASTES THE TURF", F(FL, 50), fill=WHITE, stroke=0)
    elif k == 'teeth':
        d = P(img, 'jw', 540, 1.2, fb=FB + 480, mouth='laugh', eyes='side_l'); x, y, S = mouthpt(540, FB + 480, 1.2)
        for i in range(4): d.rectangle((x - 50 + i * 26, y - 10, x - 32 + i * 26, y + 8), fill=(170, 140, 70))
        for i in range(3): stink(d, x - 80 + i * 80, y + 120, t + i * 0.3, (160, 130, 70))
        label(d, "WON'T BRUSH. RUINS HIS PALATE.", (160, 130, 70), 900, 64)
    elif k == 'outro':
        d = P(img, 'jw', 420, 0.55, mouth='smug'); poop(d, 820, 1850, 0.7); vote(d, "PROFESSIONAL POOP SOMMELIER?")
