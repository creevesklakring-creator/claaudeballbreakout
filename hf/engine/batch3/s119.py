T = lambda i: SENT[i][0]
NR = (170, 0, 0); NG = (173, 153, 93); BK = (20, 20, 20); MSK = (240, 205, 185); MHR = (110, 75, 45)
CHARS['mj'] = player('10', MSK, NR, numcol=WHITE, stroke=BK, pants=NG, hair=MHR, style='short', trim=NG)
CHARS['ks'] = coach((240, 210, 190), BK, hair=(160, 160, 165), style='short', pants=(60, 60, 65))
CHARS['oc'] = coach((200, 150, 110), NR, hair=(40, 30, 20), style='short', pants=(60, 60, 65))
CHARS['qc'] = coach((235, 200, 180), BK, hair=(120, 90, 50), style='swoop', pants=(60, 60, 65))
CHARS['wc'] = coach((150, 100, 70), (90, 140, 200), hair=(20, 15, 10), style='short', pants=(60, 60, 65))
CHARS['bp'] = player('13', (235, 195, 170), NR, numcol=WHITE, stroke=BK, pants=NG, hair=(70, 45, 30), style='short', trim=NG)
SCENES = [dict(k='intro', t=0.0, title='GOOD BOY MAC'), dict(k='film', t=T(1), title='FILM SESSION'), dict(k='ask', t=T(3), title='KYLE SHANAHAN'),
 dict(k='prank', t=T(5), title='JUST A PRANK?'), dict(k='greet', t=T(6), title='THE GREETING'), dict(k='crawl', t=T(10), title='EVERY MORNING'),
 dict(k='fetch', t=T(11), title='BROCK PURDY'), dict(k='bed', t=T(13), title='THE DOG BED'), dict(k='treat', t=T(14), title='GOOD BOY'), dict(k='outro', t=T(15), title='YOU DECIDE')]
FIELD = stadium(NR, NG)
FILM = Image.new('RGBA', (W, H), (45, 45, 55, 255)); _d = ImageDraw.Draw(FILM); _d.rectangle((140, 320, 940, 820), fill=(230, 235, 240), outline=BK, width=10); _d.rectangle((0, 1600, W, H), fill=(70, 50, 45))
for _i in range(6): _d.line((180, 380 + _i * 70, 900, 380 + _i * 70), fill=(60, 140, 70), width=6)
OFF = Image.new('RGBA', (W, H), (200, 190, 170, 255)); _d = ImageDraw.Draw(OFF); _d.rectangle((0, 1600, W, H), fill=(120, 90, 60))
BG = dict(intro=FIELD, film=FILM, ask=FILM, prank=FILM, greet=OFF, crawl=OFF, fetch=FIELD, bed=OFF, treat=FIELD, outro=FIELD)
def mac_dog(d, x, y, s=1.0, face=1, t=0, ball_=False, wag=True, sniff=False):
    # Mac Jones on all fours, side view, facing +1 right or -1 left
    f = face; bw, bh = 260 * s, 120 * s
    for k, lx in enumerate((-0.38, -0.2, 0.22, 0.38)):
        sw = math.sin(t * 8 + k) * 12 * s if wag else 0; xx = x + lx * bw * f + sw
        col = NG if lx < 0 else MSK if False else NR
        d.rounded_rectangle((xx - 20 * s, y, xx + 20 * s, y + 150 * s), int(12 * s), fill=NG if lx * f < 0 else NR, outline=BK, width=int(4 * s))
        d.ellipse((xx - 26 * s, y + 140 * s, xx + 26 * s, y + 170 * s), fill=BK if lx * f < 0 else MSK)
    d.rounded_rectangle((x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2), int(50 * s), fill=NR, outline=BK, width=int(6 * s))
    d.rounded_rectangle((x - bw / 2 * f - (0 if f > 0 else 0), y - bh / 2, x - bw / 2 * f + 90 * s * f, y + bh / 2), int(40 * s), fill=NG) if False else None
    text(d, (x, y), "10", F(FA, int(80 * s)), fill=WHITE, stroke=0)
    hx = x + (bw / 2 + 70 * s) * f; hy = y - 60 * s
    d.ellipse((hx - 80 * s, hy - 80 * s, hx + 80 * s, hy + 80 * s), fill=MSK, outline=BK, width=int(6 * s))
    d.chord((hx - 82 * s, hy - 86 * s, hx + 82 * s, hy + 40 * s), 180, 360, fill=MHR, outline=BK, width=int(4 * s))
    ex = hx + 30 * s * f; d.ellipse((ex - 16 * s, hy - 6 * s, ex + 16 * s, hy + 22 * s), fill=WHITE, outline=BK, width=3); d.ellipse((ex - 6 * s + 6 * s * f, hy + 2 * s, ex + 6 * s + 6 * s * f, hy + 14 * s), fill=BK)
    nx = hx + 78 * s * f; d.ellipse((nx - 14 * s, hy + 18 * s, nx + 14 * s, hy + 42 * s), fill=(220, 150, 140), outline=BK, width=3)
    if ball_: football(d, nx + 20 * s * f, hy + 60 * s, 0.25, s * 0.9) if 'football' in globals() else ball_draw(d, nx, hy, s)
    if sniff and int(t * 6) % 2 == 0:
        for k in range(3): d.arc((nx + (20 + k * 18) * s * f - 14 * s, hy + 10 * s, nx + (20 + k * 18) * s * f + 14 * s, hy + 50 * s), 270 if f > 0 else 90, 90 if f > 0 else 270, fill=WHITE, width=int(5 * s))
    if wag:
        tx = x - bw / 2 * f; a = math.sin(t * 14) * 30
        d.line((tx, y - 30 * s, tx - 50 * s * f, y - 80 * s - a * s), fill=BK, width=int(6 * s)); d.line((tx - 20 * s * f, y - 60 * s, tx - 70 * s * f, y - 100 * s + a * s), fill=BK, width=int(6 * s))
    return d
def ball_draw(d, x, y, s):
    d.ellipse((x - 30 * s, y + 30 * s, x + 50 * s, y + 80 * s), fill=(140, 75, 35), outline=BK, width=4); d.line((x - 5 * s, y + 55 * s, x + 25 * s, y + 55 * s), fill=WHITE, width=4)
def sniff_coach(img, key, x, t):
    backview(img, key, x, FB, 0.6, t); d = ImageDraw.Draw(img)
    return mac_dog(d, x + 330, 1560, 0.8, face=-1, t=t, sniff=True)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = mac_dog(d, 540, 1500, 1.4, face=1, t=t); label(d, "MAC JONES: 49ERS GOOD BOY", WHITE, 880, 76)
    elif k == 'film':
        if t < T(2) + 2.0: d = P(img, 'ks', 300, 0.56, fb=1880, mouth='flat'); d = P(img, 'mj', 790, 0.56, fb=1880, mouth='flat'); label(d, "FILM SESSION IN SAN FRANCISCO", WHITE, 1000, 64)
        else: d = sniff_coach(img, 'ks', 330, t); label(d, "SHANAHAN BENDS DOWN. MAC IS RIGHT THERE.", WHITE, 1000, 52)
    elif k == 'ask':
        if t < T(4): d = P(img, 'ks', 300, 0.56, fb=1880, mouth='o', eyes='side_r'); d = mac_dog(d, 760, 1600, 0.9, face=-1, t=t, wag=False); bubble(d, 360, 1050, 520, 130, "\"WHAT ARE YOU DOING?\"", 46)
        else: d = P(img, 'ks', 300, 0.56, fb=1880, mouth='o', eyes='side_r'); d = mac_dog(d, 760, 1600, 0.9, face=-1, t=t); label(d, "HEAD TILT. WAG.", WHITE, 1000, 84)
    elif k == 'prank':
        d = sniff_coach(img, 'ks', 330, t); label(d, "THE 49ERS THINK IT'S A PRANK", WHITE, 1000, 64)
    elif k == 'greet':
        key = 'ks' if t < T(7) else ('oc' if t < T(8) else ('qc' if t < T(9) else 'wc'))
        d = sniff_coach(img, key, 330, t)
        label(d, step(t, [(T(6), "EVERY COACH GETS GREETED"), (T(7), "THE OFFENSIVE COORDINATOR"), (T(8), "THE QUARTERBACKS COACH"), (T(9), "THE WATER COOLER GUY")]), WHITE, 880, 64)
        if t >= T(9): d.rounded_rectangle((60, 1300, 220, 1600), 30, fill=(120, 180, 240), outline=BK, width=6)
    elif k == 'crawl':
        p = ((t - T(10)) * 0.25) % 1.0; d.rectangle((900, 1000, 1060, 1600), fill=(120, 80, 50), outline=BK, width=8)
        d = mac_dog(d, int(1000 - p * 900), 1500, 0.9, face=-1, t=t); label(d, "BUTT TO BUTT. EVERY MORNING.", WHITE, 880, 66)
    elif k == 'fetch':
        if t < T(12): d = P(img, 'bp', 280, 0.56, mouth='smile', arm_up=True); ball(img, int(400 + (t - T(11)) * 160), 1100, 0.7, 30); d = ImageDraw.Draw(img); d = mac_dog(d, 760, 1600, 0.9, face=-1, t=t); label(d, "PURDY THROWS A FOOTBALL", WHITE, 880, 72)
        else: p = ((t - T(12)) * 0.4) % 1.0; d = P(img, 'bp', 260, 0.52, mouth='o'); d = mac_dog(d, int(900 - p * 450), 1600, 0.9, face=-1, t=t, ball_=True); label(d, "FETCHED. IN HIS MOUTH.", WHITE, 880, 76)
    elif k == 'bed':
        d.ellipse((520, 1560, 1000, 1760), fill=(150, 90, 70), outline=BK, width=8); d.ellipse((570, 1590, 950, 1720), fill=(230, 200, 170))
        d.rectangle((60, 1250, 460, 1600), fill=(120, 80, 50), outline=BK, width=8); d = mac_dog(d, 760, 1560, 0.8, face=-1, t=t, wag=True)
        text(d, (760, 1800), "MAC", F(FL, 60), fill=WHITE, stroke=6); label(d, "A DOG BED NEXT TO SHANAHAN'S DESK", WHITE, 880, 60)
    elif k == 'treat':
        d = P(img, 'ks', 280, 0.56, mouth='smile', arm_up=True); d = mac_dog(d, 760, 1600, 0.9, face=-1, t=t)
        if t >= T(14) + 2.4: d.rounded_rectangle((470, 1380, 560, 1430), 14, fill=(200, 150, 90), outline=BK, width=4)
        label(d, "BELLY RUBS + A TREAT PER COMPLETION", WHITE, 880, 60)
    elif k == 'outro':
        d = mac_dog(d, 540, 1600, 1.0, face=1, t=t); vote2(d, "START HIM OR WALK HIM?", "START", "WALK")
