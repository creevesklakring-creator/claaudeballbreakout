T = lambda i: SENT[i][0]
NB = (16, 18, 20); NG = (211, 188, 141); BK = (20, 20, 20)
CHARS['ak'] = player('41', (110, 72, 50), NB, numcol=NG, stroke=BK, pants=NG, hair=(25, 18, 12), style='short', beard='full', trim=NG)
CHARS['ts'] = player('6', (240, 210, 190), NB, numcol=NG, stroke=BK, pants=NG, hair=(110, 75, 45), style='short', trim=NG)
CHARS['km'] = coach((238, 205, 185), NB, hair=(120, 85, 50), style='short', pants=(40, 40, 45))
CHARS['tr'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt'); CHARS['tm'] = player('12', (150, 100, 70), NB, numcol=NG, stroke=BK, pants=NG, hair=(20, 15, 10), style='short')
CHARS['op'] = player('24', (200, 150, 110), (0, 60, 120), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(40, 30, 20), style='short')
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='GLOWING NIPPLES'), dict(k='run', t=T(1), title='THE SUPERDOME'), dict(k='glow', t=T(3), title='THE GLOW'),
 dict(k='tm', t=T(6), title='THE SIDELINE'), dict(k='tr', t=T(7), title='THE TRAINERS'), dict(k='km', t=T(11), title='KELLEN MOORE'),
 dict(k='ts', t=T(12), title='TYLER SHOUGH'), dict(k='brush', t=T(14), title='THE CURE'), dict(k='sigh', t=T(17), title='RELIEF'),
 dict(k='rit', t=T(18), title='THE RITUAL'), dict(k='smell', t=T(20), title='THE SIDELINE'), dict(k='fans', t=T(21), title='THE FANS'),
 dict(k='opp', t=T(22), title='THE OPPONENTS'), dict(k='outro', t=T(23), title='YOU DECIDE')]
FLD = stadium(NB, NG); BG = {s['k']: FLD for s in SCENES}
def AK(img, x, sc=0.62, fb=None, glow=0.0, t=0, **kw):
    fb = FB if fb is None else fb; vib = math.sin(t * 60) * 5 * glow
    dread_hair(ImageDraw.Draw(img), x + vib, fb, sc, t, length=330, n=11, col=(30, 22, 14)); d = P(img, 'ak', x + vib, sc, fb=fb, **kw)
    if glow > 0:
        S = sc * 1.25; ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for sx in (-1, 1):
            nx, ny, _ = sp(x + vib, fb, sc, 450 + sx * 75, 710)
            for r, a in ((70, 60), (48, 120), (26, 255)): q = r * S * (1 + 0.12 * math.sin(t * 20)) * glow; od.ellipse((nx - q, ny - q, nx + q, ny + q), fill=(255, 40, 30, int(a * min(1, glow))))
            for j in range(3): od.arc((nx - (40 + j * 18) * S, ny - (40 + j * 18) * S, nx + (40 + j * 18) * S, ny + (40 + j * 18) * S), 300, 60, fill=(255, 230, 120, int(200 * glow)), width=max(2, int(5 * S)))
        img.alpha_composite(ov); d = ImageDraw.Draw(img)
    return d
def jar(d, x, y, s=1.0):
    d.rounded_rectangle((x - 55 * s, y - 70 * s, x + 55 * s, y + 70 * s), int(18 * s), fill=(200, 60, 30), outline=BK, width=5)
    d.rectangle((x - 60 * s, y - 90 * s, x + 60 * s, y - 65 * s), fill=(120, 120, 130), outline=BK, width=4); d.rectangle((x - 45 * s, y - 25 * s, x + 45 * s, y + 25 * s), fill=(250, 235, 200))
    text(d, (x, y), "CAJUN", F(FA, int(26 * s)), fill=(150, 30, 20), stroke=0)
def brush(d, x, y, s=1.0, wet=True):
    d.line((x, y, x + 90 * s, y - 90 * s), fill=(160, 110, 60), width=int(12 * s)); d.polygon([(x - 18 * s, y + 6 * s), (x + 6 * s, y - 18 * s), (x - 20 * s, y - 40 * s), (x - 42 * s, y - 16 * s)], fill=(200, 60, 30) if wet else (230, 210, 170), outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = AK(img, 540, 0.66, glow=1.0, t=t, mouth='o', eyes='wide'); label(d, "ALVIN KAMARA", WHITE, 880, 84)
    elif k == 'run':
        if t < T(2) + 2.5: x = 250 + (t - T(1)) * 70; d = AK(img, x, 0.6, t=t, mouth='laugh'); speedlines(d, x, 1450, t); label(d, "NUMBER 41. LONG RUN.", WHITE, 880, 80)
        else: d = AK(img, 540, 0.62, glow=0.3, t=t, mouth='o', eyes='wide'); text(d, (540, 1060), "BZZZZZ", F(FA, 90), fill=(255, 200, 60), stroke=8); label(d, "HIS CHEST STARTS BUZZING", WHITE, 880, 74)
    elif k == 'glow':
        d = AK(img, 540, 0.64, glow=1.0, t=t, mouth='o', eyes='wide')
        label(d, "THEN IT GLOWS" if t < T(4) else ("BRIGHT RED." if t < T(5) else "RIGHT THROUGH THE JERSEY"), (255, 90, 80) if T(4) <= t < T(5) else WHITE, 880, 86)
    elif k == 'tm':
        d = AK(img, 680, 0.6, glow=1.0, t=t, mouth='flat'); P(img, 'tm', 280, 0.56, mouth='o', arm_up=True); d = ImageDraw.Draw(img); d.rounded_rectangle((330, 1120, 390, 1220), 10, fill=BK)
        bubble(d, 280, 990, 440, 130, "YOUR PHONE\nIS RINGING", 46)
    elif k == 'tr':
        d = AK(img, 680, 0.6, glow=1.0, t=t, mouth='flat'); P(img, 'tr', 280, 0.56, mouth='o', arm_up=True); d = ImageDraw.Draw(img)
        if t < T(9):
            m = t >= T(8); d.rounded_rectangle((420, 1240, 520, 1330), 14, fill=(200, 235, 255) if not m else (120, 190, 240), outline=BK, width=4)
            if m: drip(d, 470, 1330, t, (120, 190, 240))
            label(d, "ICE" if not m else "THE ICE MELTED", WHITE, 880, 90)
        else:
            d.rectangle((410, 1220, 540, 1320), fill=WHITE, outline=BK, width=4)
            if t >= T(10):
                for i in range(3): yy = 1200 - ((t * 120 + i * 50) % 150); d.ellipse((460 + i * 12 - 18, yy - 18, 460 + i * 12 + 18, yy + 18), fill=(160, 160, 165))
            label(d, "A TOWEL" if t < T(10) else "THE TOWEL STARTS SMOKING", WHITE, 880, 80)
    elif k == 'km':
        d = P(img, 'km', 540, 0.62, mouth='o', eyes='wide', arm_up=True); text(d, (540, 1050), "???", F(FA, 130), fill=(255, 200, 60), stroke=8); label(d, "NO IDEA WHAT TO DO", WHITE, 880, 80)
    elif k == 'ts':
        d = P(img, 'ts', 540, 0.62, mouth='smug'); jar(d, 780, 1330, 1.1)
        label(d, "NUMBER 6 HAS A JAR" if t < T(13) else "GRANDMA'S SECRET CAJUN SAUCE", WHITE, 880, 74)
    elif k == 'brush':
        g = 1.0 if t < T(15) else max(0.0, 1 - (t - T(15)) / 1.0)
        d = AK(img, 680, 0.6, glow=g, t=t, mouth='flat' if g > 0.5 else 'smile'); P(img, 'ts', 260, 0.54, mouth='smile'); d = ImageDraw.Draw(img); jar(d, 420, 1690, 0.7)
        bx, by, S = sp(680, FB, 0.6, 375, 710); brush(d, bx + math.sin(t * 8) * 15, by, 1.2)
        if t < T(15): label(d, "KAMARA BRUSHES IT ON", WHITE, 880, 80)
        elif t < T(16): label(d, "THE GLOW FADES", WHITE, 880, 90)
        else: label(d, "THE BUZZING STOPS", WHITE, 880, 90)
    elif k == 'sigh':
        d = AK(img, 540, 0.64, t=t, mouth='smile', eyes='sleep'); text(d, (800, 1100), "AHHHH", F(FA, 90), fill=WHITE, stroke=8); label(d, "HEARD IN THE UPPER DECK", WHITE, 880, 80)
    elif k == 'rit':
        if t < T(19): d = AK(img, 540, 0.56, fb=1900, t=t, mouth='smug'); board(d, [("SAINTS RITUAL", NG), ("TOUCHDOWN = SAUCE", WHITE)], 900)
        else:
            d = AK(img, 700, 0.6, glow=1.0, t=t, mouth='laugh', arm_up=True); x = 160 + ((t - T(19)) * 160) % 220
            P(img, 'ts', x, 0.54, mouth='yell'); d = ImageDraw.Draw(img); jar(d, x + 120, 1400, 0.7); speedlines(d, x, 1500, t); label(d, "TOUCHDOWN. LIGHTS ON. SHOUGH RUNS.", WHITE, 880, 60)
    elif k == 'smell':
        d = AK(img, 540, 0.62, t=t, mouth='smile')
        for i in range(5): x = 180 + i * 180; y = 1150 + math.sin(t * 3 + i) * 30; d.arc((x - 40, y - 60, x + 40, y + 60), 200, 340, fill=(240, 150, 80), width=8)
        board(d, [("SMELLS LIKE A", WHITE), ("CRAWFISH BOIL", (240, 120, 70))], 920)
    elif k == 'fans':
        for x, key in ((230, 'f1'), (540, 'f2'), (850, 'f1')): P(img, key, x, 0.48, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img)
        for x in (330, 640, 950): d.rounded_rectangle((x - 25, 1170, x + 25, 1290), 10, fill=(200, 30, 30), outline=BK, width=4); d.rectangle((x - 12, 1145, x + 12, 1172), fill=WHITE, outline=BK)
        label(d, "BRING YOUR OWN HOT SAUCE", WHITE, 880, 76)
    elif k == 'opp':
        d = AK(img, 820, 0.42, fb=1700, glow=1.0, t=t, mouth='smug'); P(img, 'op', 300, 0.62, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
        label(d, "THEY CAN SEE IT FROM ACROSS THE FIELD", WHITE, 880, 58)
    elif k == 'outro':
        d = AK(img, 540, 0.6, glow=1.0, t=t, mouth='o', eyes='wide'); jar(d, 860, 1650, 0.8); vote2(d, "WHAT IF SHOUGH RUNS OUT?", "MELTDOWN", "USE RANCH")
