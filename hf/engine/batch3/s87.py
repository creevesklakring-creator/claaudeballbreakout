T = lambda i: SENT[i][0]
GG = (24, 48, 40); GY = (255, 184, 28); SKL = (150, 100, 70)
CHARS['jl'] = player('10', SKL, GG, numcol=WHITE, stroke=GY, pants=GY, hair=(25, 18, 12), style='short', beard='full', trim=GY)
CHARS['jll'] = coach(SKL, (245, 245, 245), hair=(25, 18, 12), style='short', beard='full', pants=(60, 60, 70))
CHARS['mlf'] = coach((235, 200, 175), GG, hair=(120, 100, 80), style='short')
CHARS['mg'] = player('0', (95, 62, 44), GG, numcol=WHITE, stroke=GY, pants=GY, hair=(20, 15, 10), trim=GY)
SCENES = [dict(k='intro', t=0.0, title='DR. LOVE'), dict(k='walk', t=T(1), title='AFTER PRACTICE'), dict(k='pos', t=T(3), title='BEHIND THE DUMPSTER'),
 dict(k='gag', t=T(4), title='THE DIAGNOSIS'), dict(k='out', t=T(7), title='THE OUTBREAK'), dict(k='mlf', t=T(9), title="LAFLEUR'S OFFICE"),
 dict(k='coat', t=T(10), title='THE CAREER CHANGE'), dict(k='woods', t=T(12), title='THE WOODS'), dict(k='bit', t=T(13), title='THE COST'),
 dict(k='tries', t=T(15), title='THE TRIALS'), dict(k='cure', t=T(18), title='THE CURE'), dict(k='heal', t=T(19), title='HEALED'),
 dict(k='mg', t=T(21), title='MATTHEW GOLDEN'), dict(k='outro', t=T(22), title='YOU DECIDE')]
def alley():
    im = grad((90, 100, 120), (60, 65, 80)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(70, 70, 75))
    d.rectangle((600, 1150, 1040, 1560), fill=(40, 110, 60), outline=(20, 50, 30), width=8); d.rectangle((580, 1100, 1060, 1160), fill=(30, 90, 50)); return im
def woods():
    im = grad((15, 25, 40), (10, 15, 25)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(30, 40, 25))
    for x in (80, 300, 820, 1000): d.rectangle((x - 30, 500, x + 30, 1560), fill=(50, 35, 25)); d.ellipse((x - 150, 300, x + 150, 700), fill=(20, 50, 30))
    return im
def lab():
    im = grad((210, 215, 220), (180, 185, 190)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(150, 150, 155))
    d.rectangle((560, 1300, 1040, 1560), fill=(200, 200, 205), outline=(100, 100, 105), width=6)
    for i, c in enumerate([(120, 220, 120), (240, 120, 200), (120, 180, 255)]): x = 640 + i * 140; d.rectangle((x - 25, 1180, x + 25, 1300), fill=c, outline=(60, 60, 60), width=4)
    return im
ALL = alley(); WDS = woods(); LAB = lab(); FIELD = stadium(GG, GY); OFF = podium_bg(wall=(40, 70, 55))
BG = dict(intro=LAB, walk=ALL, pos=ALL, gag=ALL, out=ALL, mlf=OFF, coat=LAB, woods=WDS, bit=WDS, tries=LAB, cure=LAB, heal=FIELD, mg=FIELD, outro=FIELD)
def possum(d, x, y, s=1.0, t=0, cry=False, cens=True, happy=False):
    d.arc((x - 260 * s, y - 120 * s, x - 60 * s, y + 80 * s), 90, 250, fill=(240, 170, 180), width=max(3, int(16 * s)))
    d.ellipse((x - 150 * s, y - 110 * s, x + 90 * s, y + 40 * s), fill=(150, 150, 160), outline=(70, 70, 80), width=max(2, int(5 * s)))
    hx, hy = x + 100 * s, y - 90 * s
    d.ellipse((hx - 70 * s, hy - 55 * s, hx + 70 * s, hy + 55 * s), fill=(240, 240, 240), outline=(70, 70, 80), width=max(2, int(5 * s)))
    d.polygon([(hx + 60 * s, hy - 10 * s), (hx + 130 * s, hy + 15 * s), (hx + 60 * s, hy + 30 * s)], fill=(240, 240, 240)); d.ellipse((hx + 118 * s, hy + 5 * s, hx + 138 * s, hy + 25 * s), fill=(240, 150, 170))
    for ex in (-30, 20): d.ellipse((hx + ex * s - 28 * s, hy - 85 * s, hx + ex * s + 28 * s, hy - 35 * s), fill=(60, 60, 65))
    for ex in (-10, 35): d.ellipse((hx + ex * s - 12 * s, hy - 15 * s, hx + ex * s + 12 * s, hy + 9 * s), fill=(20, 20, 20))
    if happy: d.arc((hx - 10 * s, hy + 5 * s, hx + 50 * s, hy + 40 * s), 20, 160, fill=(20, 20, 20), width=max(2, int(4 * s)))
    if cry:
        for ex in (-10, 35): d.line((hx + ex * s, hy + 10 * s, hx + ex * s, hy + 50 * s + (t * 80 % 30) * s), fill=(120, 190, 255), width=max(2, int(6 * s)))
    for lx in (-110, -40, 30): d.line((x + lx * s, y + 20 * s, x + lx * s, y + 70 * s), fill=(90, 90, 100), width=max(3, int(16 * s)))
    if cens:
        d.rectangle((x - 200 * s, y - 60 * s, x - 90 * s, y + 10 * s), fill=(20, 20, 20)); text(d, (x - 145 * s, y - 25 * s), "CENSORED", F(FL, max(10, int(18 * s))), fill=WHITE, stroke=0)
def grapes(d, x, y, s=1.0):
    for i, (gx, gy) in enumerate([(0, 0), (-30, -25), (30, -25), (-15, -50), (15, -50), (0, 25)]): d.ellipse((x + gx * s - 22 * s, y + gy * s - 22 * s, x + gx * s + 22 * s, y + gy * s + 22 * s), fill=(140, 60, 170), outline=(80, 30, 100), width=3)
def coat(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 600); d.line((x, y, x, y + 380 * S), fill=(190, 190, 190), width=max(2, int(6 * S)))
def jar(d, x, y, s=1.0):
    d.rounded_rectangle((x - 70 * s, y - 90 * s, x + 70 * s, y + 90 * s), int(16 * s), fill=(250, 230, 140), outline=(120, 100, 40), width=5); d.rectangle((x - 75 * s, y - 110 * s, x + 75 * s, y - 80 * s), fill=GG)
    text(d, (x, y + 10 * s), "CURD\nCREAM", F(FL, int(30 * s)), fill=GG, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        possum(d, 780, 1700, 1.0, t, cry=True); d = P(img, 'jl', 300, 0.62, mouth='o', eyes='wide'); grapes(d, 560, 1100, 1.3)
        label(d, "JORDAN LOVE VS POSSUM HEMORRHOIDS", (190, 120, 220), 880, 58)
    elif k == 'walk':
        d = P(img, 'jl', 200 + (t - T(1)) * 60, 0.6, mouth='flat', eyes='side_l' if t >= T(2) else 'normal')
        if t >= T(2): text(d, (820, 1050), "*SNIFF* *SOB*", F(FL, 64), fill=(150, 200, 255), stroke=8)
    elif k == 'pos':
        possum(d, 600, 1680, 1.5, t, cry=True); label(d, "SITTING VERY CAREFULLY", WHITE, 880, 80)
    elif k == 'gag':
        if t < T(5): d = P(img, 'jl', 540, 1.3, fb=FB + 560, mouth='o', eyes='wide'); label(d, "*GAG*", (170, 220, 120), 900, 120)
        else:
            possum(d, 640, 1700, 1.3, t, cry=True); grapes(d, 300, 1150, 1.8)
            label(d, "HEMORRHOIDS" if t < T(6) else "BIG PURPLE GRAPES", (190, 120, 220), 880, 90)
    elif k == 'out':
        for i in range(6): possum(d, 220 + (i % 3) * 330, 1400 + (i // 3) * 330, 0.65, t, cry=True)
        label(d, "NOT JUST ONE POSSUM" if t < T(8) else "OUTBREAK ACROSS WISCONSIN", (255, 90, 90), 880, 70)
    elif k == 'mlf':
        d = P(img, 'mlf', 780, 0.6, mouth='o', eyes='wide'); d = P(img, 'jl', 320, 0.62, mouth='flat', eyes='sleep')
        if t >= T(9) + 2.8: bubble(d, 380, 960, 640, 140, "\"I HAVE A HIGHER CALLING.\"", 48)
        else: label(d, "LAFLEUR'S OFFICE", WHITE, 880, 90)
    elif k == 'coat':
        if t < T(11):
            d = P(img, 'jll', 540, 0.66, mouth='smile'); coat(d, 540, FB, 0.66); label(d, "JERSEY OUT. LAB COAT IN.", WHITE, 880, 74)
            d.rectangle((90, 1450, 300, 1700), fill=GG, outline=(20, 20, 20), width=5); text(d, (195, 1575), "10", F(FL, 90), fill=WHITE, stroke=0)
        else:
            d = P(img, 'jll', 330, 0.62, mouth='smug'); coat(d, 330, FB, 0.62); label(d, "GARAGE LAB", WHITE, 880, 90)
    elif k == 'woods':
        d.polygon([(560, 1250), (1040, 1100), (1040, 1450)], fill=(255, 250, 180)); possum(d, 860, 1500, 0.7, t, cens=True)
        d = P(img, 'jll', 400, 0.5, fb=1820, angle=-60, mouth='flat', eyes='wide'); label(d, "FLASHLIGHT. RUBBER GLOVES.", WHITE, 880, 70)
    elif k == 'bit':
        if t < T(14):
            d = P(img, 'jll', 540, 0.66, mouth='yell', eyes='wide')
            for i in range(6): x, y = 300 + (i * 97) % 480, 1100 + (i * 131) % 500; d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(220, 60, 60))
            counter(d, "TIMES BITTEN: " + str(min(40, int((t - T(13)) * 18))), (255, 90, 90), 880, 700)
        else:
            d = P(img, 'jll', 540, 0.66, mouth='o', eyes='sleep'); x, y, S = mouthpt(540, FB, 0.66)
            for (px, py) in [sp(540, FB, 0.66, 380, 110)[:2], sp(540, FB, 0.66, 520, 90)[:2], sp(540, FB, 0.66, 360, 1090)[:2], sp(540, FB, 0.66, 540, 1090)[:2], (x - 10, y)]: d.ellipse((px - 18, py - 12, px + 18, py + 12), fill=(90, 60, 30))
            label(d, step(t, [(T(14), "IN HIS HAIR"), (T(14) + 1.2, "IN HIS SHOES"), (T(14) + 2.5, "IN HIS MOUTH")]), (170, 130, 80), 880, 84)
    elif k == 'tries':
        d = P(img, 'jll', 300, 0.6, mouth='flat'); possum(d, 790, 1720, 0.9, t, cry=True)
        if t < T(16): label(d, "CREAMS: FAILED", (255, 90, 90), 880, 80)
        elif t < T(17): label(d, "ICE PACKS: FAILED", (255, 90, 90), 880, 80); d.rectangle((560, 1560, 680, 1640), fill=(180, 220, 255), outline=(90, 130, 180), width=4)
        else:
            d.ellipse((620, 1640, 860, 1760), fill=(240, 140, 180), outline=(150, 60, 100), width=5); d.ellipse((700, 1675, 780, 1725), fill=(150, 150, 155))
            label(d, "TINY DONUT CUSHION", (240, 140, 180), 880, 80)
    elif k == 'cure':
        d = P(img, 'jll', 330, 0.62, mouth='laugh', arm_up=True); x, y, S = sp(330, FB, 0.62, 680, 200); jar(d, x, y + 40, 1.2)
        label(d, "CHEESE CURDS + GATORADE POWDER" if t < T(18) + 3.6 else "IT WORKED", (255, 215, 60), 880, 60 if t < T(18) + 3.6 else 100)
    elif k == 'heal':
        d = P(img, 'jll', 260, 0.55, mouth='smile'); coat(d, 260, FB, 0.55)
        for i in range(4): possum(d, 500 + i * 160, 1820, 0.42, t, cens=False, happy=True)
        label(d, "HEALED" if t < T(20) else "THEY FOLLOW HIM EVERYWHERE", (80, 230, 120), 880, 70 if t >= T(20) else 110)
    elif k == 'mg':
        d = P(img, 'mg', 330, 0.62, mouth='o', eyes='sleep', arm_up=True); x, y, S = sp(330, FB, 0.62, 680, 200)
        d.rounded_rectangle((x - 50, y - 90, x + 50, y + 90), 14, fill=(30, 30, 35)); d.rectangle((x - 40, y - 70, x + 40, y + 70), fill=(140, 200, 255))
        bubble(d, 720, 1150, 560, 200, "\"PLEASE COME\nBACK BRO\"", 50); label(d, "EVERY SUNDAY", WHITE, 880, 90)
    elif k == 'outro':
        d = P(img, 'jl', 360, 0.55, mouth='smile'); possum(d, 800, 1820, 0.5, t, cens=False, happy=True); vote2(d, "WHAT SHOULD JORDAN LOVE DO?", "FOOTBALL", "POSSUMS")
