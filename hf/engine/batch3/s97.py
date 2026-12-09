T = lambda i: SENT[i][0]
JGn = (18, 87, 64)
CHARS['mt'] = player('85', (200, 150, 110), JGn, numcol=WHITE, stroke=JGn, pants=WHITE, hair=(30, 20, 12), style='short', trim=WHITE)
CHARS['ag'] = coach((110, 72, 50), JGn, hair=(25, 18, 12), style='short', beard='mustache', pants=(40, 40, 45))
CHARS['jan'] = civ((235, 200, 175), hair=(150, 150, 150), style='balding', outfit='shirt')
for i, sk in enumerate([(110, 72, 50), (235, 200, 175), (150, 100, 70)]):
    CHARS['jt%d' % i] = player(str(50 + i * 7), sk, JGn, numcol=WHITE, stroke=JGn, pants=WHITE, beard='stubble' if i else 'none', trim=WHITE)
SCENES = [dict(k='intro', t=0.0, title='THE HUMAN FLAGPOLE'), dict(k='rack', t=T(1), title='THE WEIGHT ROOM'), dict(k='all', t=T(6), title='EVERYWHERE'),
 dict(k='fix', t=T(10), title='THE FIX'), dict(k='meet', t=T(15), title='TEAM MEETING'), dict(k='jan', t=T(17), title='THE JANITOR'),
 dict(k='flag', t=T(18), title='THE COMPROMISE'), dict(k='rec', t=T(19), title='THE RECORD'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FIELD = stadium(JGn, WHITE); LOCK = lockerroom((20, 70, 55))
def room():
    im = grad((60, 60, 70), (35, 35, 42)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(60, 55, 50)); return im
RM = room()
BG = dict(intro=FIELD, rack=LOCK, all=LOCK, fix=LOCK, meet=RM, jan=LOCK, flag=FIELD, rec=FIELD, outro=FIELD)
_FC = {}
def flagbody(img, px, py, f=0.6, t=0, key='mt'):
    if key not in _FC:
        tmp = Image.new('RGBA', (1000, 1000), (0, 0, 0, 0)); backview(tmp, key, 500, 990, 0.7, sag=1.0, censor=True)
        _FC[key] = tmp.rotate(90, resample=Image.BICUBIC)
    sp_ = _FC[key].resize((int(1000 * f), int(1000 * f)), Image.BILINEAR)
    wob = math.sin(t * 6) * 4 * f
    cx, cy = px + 330 * f, py + wob; img.alpha_composite(sp_, (int(cx - 500 * f), int(cy - 500 * f)))
    d = ImageDraw.Draw(img); c = CHARS[key]
    for k, hy in ((-1, py - 215 * f), (1, py + 215 * f)):
        sx, sy = cx + 36 * f, cy + k * 122 * f
        d.line((sx, sy, px + 20 * f, hy), fill=(20, 20, 20), width=int(74 * f)); d.line((sx, sy, px + 20 * f, hy), fill=c['shirt'], width=int(60 * f))
        d.ellipse((px - 22 * f, hy - 30 * f, px + 38 * f, hy + 30 * f), fill=c['skin'], outline=(20, 20, 20), width=max(2, int(5 * f)))
    return d
def pole(d, x, y0, y1, col=(180, 180, 190), w=34):
    d.rectangle((x - w / 2, y0, x + w / 2, y1), fill=col, outline=(20, 20, 20), width=4)
def rack(d, x):
    pole(d, x, 1000, 1560, (70, 70, 80), 40); pole(d, x + 360, 1000, 1560, (70, 70, 80), 40); d.rectangle((x - 30, 990, x + 390, 1030), fill=(70, 70, 80), outline=(20, 20, 20), width=4)
def fridge(d, x):
    d.rounded_rectangle((x - 140, 950, x + 140, 1560), 20, fill=(225, 225, 230), outline=(20, 20, 20), width=6); d.rectangle((x + 100, 1100, x + 120, 1300), fill=(150, 150, 160))
def salad(d, x):
    d.rectangle((x - 200, 1300, x + 200, 1560), fill=(170, 130, 90), outline=(20, 20, 20), width=6); d.rectangle((x - 200, 1180, x + 200, 1200), fill=(160, 200, 230))
    for i in range(4): d.ellipse((x - 180 + i * 95, 1250, x - 110 + i * 95, 1310), fill=[(80, 170, 60), (230, 60, 50), (240, 200, 60), (90, 150, 60)][i], outline=(20, 20, 20), width=3)
def coffee(d, x):
    d.rounded_rectangle((x - 120, 1050, x + 120, 1560), 16, fill=(40, 40, 45), outline=(20, 20, 20), width=6); d.rectangle((x - 60, 1300, x + 60, 1400), fill=(20, 20, 20)); d.rectangle((x - 30, 1420, x + 30, 1500), fill=WHITE, outline=(20, 20, 20), width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        pole(d, 200, 900, 1620, (240, 210, 40), 40); d = flagbody(img, 200, 1250, 1.0, t); label(d, "MASON TAYLOR: HUMAN FLAGPOLE", WHITE, 880, 70)
    elif k == 'rack':
        rack(d, 160)
        if t < T(2): d = P(img, 'mt', 760, 0.6, mouth='smug')
        else: d = flagbody(img, 160, 1250, 1.0, t)
        if t >= T(3):
            for i, (key, x) in enumerate([('jt0', 820), ('jt1', 980)]): d = P(img, key, x, 0.4, fb=1880, mouth='yell', eyes='wide')
        label(d, step(t, [(T(1), "THE WEIGHT ROOM"), (T(2), "THE SHORTS SLID DOWN"), (T(3), "EVERYBODY SCREAMED"), (T(4), "HE DIDN'T COME DOWN")]), WHITE, 880, 76)
        if t >= T(5): counter(d, "HOLD TIME: 2:00", (80, 230, 120), 980, 600)
    elif k == 'all':
        if t < T(8): img = FIELD.copy(); d = ImageDraw.Draw(img); pole(d, 200, 900, 1620, (240, 210, 40), 40); d = flagbody(img, 200, 1250, 0.95, t)
        elif t < T(9): salad(d, 380); pole(d, 200, 1000, 1310, (190, 190, 200), 24); d = flagbody(img, 200, 1100, 0.9, t)
        else: fridge(d, 160); d = flagbody(img, 290, 1200, 0.85, t)
        label(d, step(t, [(T(6), "EVERYWHERE"), (T(7), "THE GOAL POST"), (T(8), "THE SALAD BAR"), (T(9), "THE FILM ROOM FRIDGE")]), WHITE, 880, 80)
    elif k == 'fix':
        rack(d, 160); d = flagbody(img, 160, 1250, 1.0, t)
        if t < T(11): label(d, "SHORTS FELL DOWN EVERY TIME", WHITE, 880, 72)
        elif t < T(14):
            rows = [(T(11), "BELTS"), (T(12), "SUSPENDERS"), (T(13), "DUCT TAPE")]
            board(d, [(s_ + "  X", (230, 70, 70)) for tt, s_ in rows if t >= tt], y0=1430, w=560)
        else: label(d, "HORIZONTAL = BUNS OUT", (240, 200, 90), 880, 84)
    elif k == 'meet':
        d.rectangle((120, 820, 960, 1300), fill=WHITE, outline=(20, 20, 20), width=8); text(d, (540, 900), "DEFENSIVE GAME PLAN", F(FL, 56), fill=(20, 20, 20), stroke=0)
        for i in range(5): d.line((220, 980 + i * 60, 860, 980 + i * 60), fill=(150, 150, 160), width=8)
        d.ellipse((560, 1000, 860, 1260), fill=(70, 70, 80))
        pole(d, 120, 1300, 1560, (40, 40, 45), 40); d.rectangle((60, 1300, 220, 1360), fill=(40, 40, 45))
        d = flagbody(img, 150, 1430, 0.7, t); d = P(img, 'ag', 860, 0.5, fb=1880, mouth='o' if t < T(16) else 'flat', eyes='wide' if t < T(16) else 'side_l')
        label(d, "BUNS AIMED AT THE SCREEN" if t < T(16) else "MEETING HELD AROUND THE BUNS", WHITE, 760, 66)
    elif k == 'jan':
        coffee(d, 200); d = flagbody(img, 230, 1200, 0.8, t); d = P(img, 'jan', 860, 0.5, fb=1880, mouth='yell' if t > T(17) + 2.5 else 'o', eyes='wide')
        d.line((960, 1350, 1010, 1870), fill=(140, 100, 60), width=14)
        if t > T(17) + 2.5: bubble(d, 820, 960, 420, 150, "\"I QUIT.\"", 60)
        else: label(d, "OFF THE COFFEE MACHINE", WHITE, 880, 76)
    elif k == 'flag':
        pole(d, 200, 900, 1620, (190, 190, 200), 34); d = flagbody(img, 200, 1350, 0.75, t)
        pole(d, 880, 800, 1620, (190, 190, 200), 30); w = math.sin(t * 5) * 20
        for i in range(5): d.polygon([(895, 820 + i * 50), (1060 + w, 820 + i * 50 + w * 0.3), (1060 + w, 870 + i * 50 + w * 0.3), (895, 870 + i * 50)], fill=JGn if i % 2 == 0 else WHITE, outline=(20, 20, 20))
        label(d, "NOW IT LOOKS PATRIOTIC", WHITE, 880, 76)
    elif k == 'rec':
        pole(d, 200, 900, 1620, (240, 210, 40), 40); d = flagbody(img, 200, 1300, 1.0, t); counter(d, "JETS RECORD: 7:00", (80, 230, 120), 860, 640)
    elif k == 'outro':
        d = P(img, 'mt', 420, 0.55, mouth='smug'); vote(d, "MASON ON THE FLAG FOOTBALL TEAM?")
