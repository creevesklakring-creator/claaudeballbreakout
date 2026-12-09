T = lambda i: SENT[i][0]
RP = (36, 23, 115); RG = (158, 124, 12); OIL = (25, 20, 15)
CHARS['dh'] = player('22', (80, 52, 36), RP, numcol=WHITE, stroke=RG, pants=WHITE, hair=(20, 15, 10), beard='full', big=True, trim=RG)
DREADS['dh'] = dict(len=380)
CHARS['lj'] = player('8', (110, 70, 48), RP, numcol=WHITE, stroke=RG, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=RG)
CHARS['mech'] = civ((215, 175, 145), hair=(80, 60, 40), beard='mustache')
CHARS['d1'] = player('54', (200, 160, 125), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['d2'] = player('31', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
SCENES = [dict(k='intro', t=0.0, title='THE LEAK'), dict(k='bio', t=T(1), title='KING HENRY'), dict(k='warm', t=T(7), title='WARMUPS'),
 dict(k='oil', t=T(10), title='THE OIL'), dict(k='cork', t=T(12), title='THE CORK'), dict(k='pit', t=T(14), title='THE PIT STOP'),
 dict(k='quarts', t=T(16), title='THE SIDELINE'), dict(k='smooth', t=T(20), title='THE RESULTS'), dict(k='play', t=T(24), title='THE PLAYOFFS'),
 dict(k='machine', t=T(28), title='THE KING'), dict(k='outro', t=T(29), title='YOU DECIDE')]
FIELD = stadium(RP, (20, 20, 20))
BG = dict(intro=FIELD, bio=FIELD, warm=FIELD, oil=grad((60, 60, 70), (30, 30, 35)), cork=FIELD, pit=FIELD, quarts=FIELD, smooth=FIELD, play=FIELD, machine=FIELD, outro=FIELD)
def navel(cx, fb, sc): return sp(cx, fb, sc, 450, 860)
def leak(d, cx, fb, sc, t, stain=True, ground=True):
    x, y, S = navel(cx, fb, sc)
    if stain: d.ellipse((x - 70 * S, y - 60 * S, x + 70 * S, y + 50 * S), fill=OIL)
    d.ellipse((x - 14 * S, y - 10 * S, x + 14 * S, y + 10 * S), fill=(10, 8, 5))
    for i in range(4):
        ph = (t * 1.5 + i / 4) % 1; d.ellipse((x - 10 * S, y + ph * 300 * S, x + 10 * S, y + ph * 300 * S + 26 * S), fill=OIL)
    if ground: d.ellipse((x - 160 * S, fb - 20, x + 160 * S, fb + 20), fill=OIL)
def pan(d, x, y, s=1.0):
    d.polygon([(x - 120 * s, y - 30 * s), (x + 120 * s, y - 30 * s), (x + 95 * s, y + 20 * s), (x - 95 * s, y + 20 * s)], fill=(60, 60, 70), outline=(20, 20, 20)); d.ellipse((x - 110 * s, y - 40 * s, x + 110 * s, y - 20 * s), fill=OIL)
def crown(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 100)
    d.polygon([(x - 130 * S, y + 30 * S), (x - 130 * S, y - 60 * S), (x - 65 * S, y - 10 * S), (x, y - 80 * S), (x + 65 * S, y - 10 * S), (x + 130 * S, y - 60 * S), (x + 130 * S, y + 30 * S)], fill=(250, 200, 40), outline=(20, 20, 20))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'dh', 400, 0.62, mouth='o', eyes='wide'); leak(d, 400, FB, 0.62, t); pan(d, 400, 1870, 1.0)
        if t > 2.8: d = P(img, 'mech', 830, 0.5, mouth='smug', arm_up=True)
        label(d, "BELLY BUTTON: MOTOR OIL", (200, 180, 120), 960, 76)
    elif k == 'bio':
        d = P(img, 'dh', 770, mouth='smug'); 
        if t >= T(4): crown(d, 770, FB, 0.62)
        card(d, t, [(T(1), "DERRICK HENRY"), (T(2), "RAVENS RB"), (T(3), "#22"), (T(4), "KING HENRY"), (T(5), "11TH SEASON"), (T(6), "STILL STIFF-ARMING")], hl=RG, size=42, gap=64)
    elif k == 'warm':
        d = P(img, 'dh', 540, 0.66, mouth='o' if t >= T(9) else 'flat', eyes='wide' if t >= T(8) else 'normal', arm_up=t >= T(8))
        if t >= T(7) + 0.8: x, y, S = navel(540, FB, 0.66); r = min(1, (t - T(7)) / 2) * 140 * S; d.ellipse((x - r, y - r * 0.9, x + r, y + r * 0.7), fill=OIL)
        if t >= T(9): leak(d, 540, FB, 0.66, t, stain=False)
        label(d, step(t, [(T(7), "WARMUPS"), (T(7) + 0.8, "JERSEY TURNS BLACK"), (T(8), "LIFTS IT UP"), (T(9), "IT'S LEAKING")]), WHITE, 960, 80)
    elif k == 'oil':
        x, y = 540, 1300; d.ellipse((x - 120, y - 120, x + 120, y + 120), fill=(80, 52, 36), outline=(20, 20, 20), width=8); d.ellipse((x - 30, y - 20, x + 30, y + 20), fill=(10, 8, 5))
        for i in range(5): ph = (t * 1.2 + i / 5) % 1; d.ellipse((x - 22, y + ph * 500, x + 22, y + ph * 500 + 60), fill=OIL)
        if t >= T(11): stink(d, 380, 1200, t, (120, 120, 120)); stink(d, 700, 1200, t + 0.4, (120, 120, 120)); flies(d, 540, 1050, t, 5)
        label(d, "THICK. DARK. MOTOR OIL." if t < T(11) else "GAS STATION BATHROOM", (200, 180, 120), 900, 76)
    elif k == 'cork':
        d = P(img, 'dh', 420, 0.62, mouth='o', eyes='wide'); x, y, S = navel(420, FB, 0.62)
        if t < T(13): d.rounded_rectangle((x - 18, y - 14, x + 18, y + 14), 5, fill=(190, 140, 80), outline=(20, 20, 20), width=3); label(d, "TRY A CORK", WHITE, 960, 90)
        else:
            f = min(1, (t - T(13)) * 1.5); cx2 = x + f * 520; cy2 = y - math.sin(f * 3.14) * 600 - f * 300
            d.rounded_rectangle((cx2 - 18, cy2 - 14, cx2 + 18, cy2 + 14), 5, fill=(190, 140, 80), outline=(20, 20, 20), width=3); leak(d, 420, FB, 0.62, t, stain=False)
            text(d, (760, 1150), "POP!", F(FL, 100), fill=(255, 220, 0), stroke=10); label(d, "LIKE CHAMPAGNE", WHITE, 960, 84)
    elif k == 'pit':
        d = P(img, 'dh', 560, 0.55, fb=1900, angle=90, mouth='smug', eyes='sleep'); d.rectangle((300, 1880, 820, 1910), fill=(200, 60, 40))
        if t >= T(15): d = P(img, 'mech', 420, 0.45, fb=1870, angle=90, mouth='flat'); pan(d, 600, 1880, 0.8); x0 = 560; d.line((540, 1780, 620, 1720), fill=(150, 150, 160), width=14)
        label(d, "EVERY DRIVE: PIT STOP" if t < T(15) else "OIL PAN + WRENCH", WHITE, 960, 80)
    elif k == 'quarts':
        if t < T(19):
            bench(d, 1640); d.ellipse((60, 1660, 1020, 1760), fill=OIL)
            board(d, [("10 QUARTS", (200, 180, 120))] + ([("EVERY DRIVE", WHITE)] if t >= T(17) else []), y0=860, w=560)
            d = P(img, 'dh', 540, 0.55, fb=1680, mouth='smug'); leak(d, 540, 1680, 0.55, t, ground=False)
            if t >= T(18): label(d, "BENCH: SLIPPERY", WHITE, 1150, 70)
        else:
            d.ellipse((60, 1760, 1020, 1880), fill=OIL); a = 70 if int((t - T(19)) * 1.5) % 2 else -70
            d = P(img, 'lj', 540, 0.62, fb=FB + 40, angle=a, mouth='o', eyes='wide'); text(d, (540, 1150), "WHOA!", F(FL, 80), fill=WHITE, stroke=8); label(d, "LAMAR: SLIPS. TWICE.", WHITE, 960, 76)
    elif k == 'smooth':
        x = 300 + ((t - T(20)) * 150) % 400; d = P(img, 'dh', x, 0.6, mouth='laugh', eyes='angry'); speedlines(d, x - 100, 1300, t)
        lines = [("SMOOTHER", (120, 220, 120))]
        if t >= T(22): lines.append(("SQUEAKS: 0", WHITE))
        if t >= T(23): lines.append(("MPG: 41", RG))
        board(d, lines, y0=860, w=520)
    elif k == 'play':
        d.rectangle((0, 1250, W, 1500), fill=RP); text(d, (540, 1375), "END ZONE", F(FL, 90), fill=RG, stroke=8)
        if t < T(25): d = P(img, 'dh', 540, 0.62, mouth='o', eyes='side_l'); leak(d, 540, FB, 0.62, t, ground=False); label(d, "THEY FORGOT TO DRAIN HIM", WHITE, 960, 70)
        else:
            d.ellipse((40, 1620, 1040, 1880), fill=OIL)
            for i, (x, kk) in enumerate(((180, 'd1'), (900, 'd2'))): d = P(img, kk, x, 0.5, fb=FB + 30, angle=80 if (t + i) % 1.2 > 0.6 else -80, mouth='o', eyes='wide')
            d = P(img, 'dh', 540, 0.62, mouth='smug', eyes='sleep' if t >= T(27) else 'normal')
            label(d, "DEFENDERS: SLIPPING" if t < T(27) else "WALKS IN UNTOUCHED", WHITE, 960, 76)
    elif k == 'machine':
        d = P(img, 'dh', 540, 0.66, mouth='smug'); crown(d, 540, FB, 0.66)
        for i, (gx, gy) in enumerate(((220, 1300), (860, 1300))):
            for j in range(8): a = j * 0.785 + t * (2 if i else -2); d.line((gx, gy, gx + math.cos(a) * 80, gy + math.sin(a) * 80), fill=(150, 150, 160), width=24)
            d.ellipse((gx - 60, gy - 60, gx + 60, gy + 60), fill=(150, 150, 160), outline=(20, 20, 20), width=5); d.ellipse((gx - 20, gy - 20, gx + 20, gy + 20), fill=(60, 60, 70))
        label(d, "THE KING: A MACHINE", RG, 870, 84)
    elif k == 'outro':
        d = P(img, 'dh', 360, 0.55, mouth='smug'); leak(d, 360, FB, 0.55, t); pan(d, 800, 1830, 1.0)
        vote(d, "CHANGE HENRY'S OIL FOR A RING?")
