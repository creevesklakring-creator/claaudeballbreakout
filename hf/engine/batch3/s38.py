T = lambda i: SENT[i][0]
BLK = (22, 22, 22); BOR = (251, 79, 20)
CHARS['jb'] = player('9', (238, 205, 180), BLK, numcol=BOR, stroke=WHITE, hair=(200, 160, 90), style='swoop', beard='stubble')
CHARS['jbf'] = player('9', (238, 205, 180), BLK, numcol=BOR, stroke=WHITE, hair=(200, 160, 90), style='short', beard='stubble')
CHARS['th'] = player('5', (100, 65, 45), BLK, numcol=BOR, stroke=WHITE, beard='stubble')
DREADS['th'] = dict(len=330)
SCENES = [dict(k='intro', t=0.0, title='THE TOENAIL COMB'), dict(k='jb', t=T(1), title='THE QB'), dict(k='th', t=T(5), title='THE TOENAILS'),
 dict(k='madrid', t=T(12), title='MADRID'), dict(k='comb', t=T(16), title='THE COMB'), dict(k='ritual', t=T(25), title='THE RITUAL'),
 dict(k='res', t=T(30), title='THE RESULTS'), dict(k='pedi', t=T(34), title='THE PEDICURE'), dict(k='back', t=T(41), title='THE COMEBACK'), dict(k='outro', t=T(46), title='YOU DECIDE')]
FIELD = stadium(BLK, BOR); LOCK = lockerroom((60, 60, 65))
BG = dict(intro=LOCK, jb=FIELD, th=LOCK, madrid=FIELD, comb=LOCK, ritual=LOCK, res=FIELD, pedi=clinic_bg(), back=LOCK, outro=FIELD)
NAIL = (225, 200, 80)
def foot(d, x, y, s=1.0, nail=1.0, blue=False):
    d.rounded_rectangle((x - 110 * s, y - 60 * s, x + 110 * s, y + 220 * s), int(80 * s), fill=(100, 65, 45), outline=(20, 20, 20), width=max(2, int(5 * s)))
    for i, (tx, r) in enumerate([(-80, 30), (-38, 26), (0, 25), (36, 23), (70, 20)]):
        cx, cy = x + tx * s, y - 70 * s
        d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=(100, 65, 45), outline=(20, 20, 20), width=max(2, int(4 * s)))
        if blue: d.ellipse((cx - r * 0.6 * s, cy - r * 0.9 * s, cx + r * 0.6 * s, cy), fill=(60, 120, 230)); continue
        L = 60 * nail * s
        d.polygon([(cx - r * 0.6 * s, cy - r * 0.5 * s), (cx + r * 0.6 * s, cy - r * 0.5 * s), (cx + r * 0.3 * s + L * 0.4, cy - r * s - L), (cx - r * 0.2 * s + L * 0.3, cy - r * s - L * 0.9)], fill=NAIL, outline=(140, 110, 30))
        d.line((cx - 4 * s, cy - r * s - L * 0.3, cx + 6 * s, cy - r * s - L * 0.5), fill=(150, 120, 30), width=max(1, int(3 * s)))
def comb(d, x, y, s=1.0, brush=False):
    d.rounded_rectangle((x - 140 * s, y - 20 * s, x + 140 * s, y + 20 * s), int(10 * s), fill=(220, 190, 140), outline=(120, 90, 50), width=4)
    for i in range(10 if not brush else 22):
        tx = x - 125 * s + i * (250 * s / (9 if not brush else 21))
        d.polygon([(tx - 9 * s, y + 18 * s), (tx + 9 * s, y + 18 * s), (tx + 4 * s, y + 90 * s), (tx - 5 * s, y + 86 * s)], fill=NAIL, outline=(140, 110, 30))
def shine(d, cx, fb, sc, t):
    hx, hy, S = sp(cx, fb, sc, 450, 120)
    for i in range(5):
        a = t * 2 + i * 1.25; d.line((hx + math.cos(a) * 200 * S, hy + math.sin(a) * 90 * S, hx + math.cos(a) * 260 * S, hy + math.sin(a) * 120 * S), fill=(255, 255, 210), width=6)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jb', 330, 0.62, mouth='smug', arm_up=True)
        x, y, S = sp(330, FB, 0.62, 610, 200); comb(d, x, y - 40, 0.7)
        foot(d, 800, 1450, 0.9, nail=1.4); stink(d, 800, 1280, t)
        label(d, "TOENAIL COMB", NAIL, 960, 84)
    elif k == 'jb':
        d = P(img, 'jb', 760, mouth='smug'); 
        if t >= T(4): shine(d, 760, FB, 0.62, t)
        card(d, t, [(T(1), "JOE BURROW"), (T(2), "BENGALS QB #9"), (T(3), "JOE COOL"), (T(4), "PERFECT HAIR")], hl=BOR)
    elif k == 'th':
        if t < T(8): d = P(img, 'th', 760, mouth='smile'); card(d, t, [(T(5), "TEE HIGGINS"), (T(6), "BENGALS WR"), (T(7), "#5")])
        else:
            foot(d, 540, 1350, 1.9, nail=1.0 + min(0.8, (t - T(8)) * 0.2))
            if t >= T(11):
                for i in range(3): text(d, (200 + i * 340, 1700), "CLICK", F(FL, 50), fill=WHITE, stroke=7)
            label(d, step(t, [(T(8), "THICKEST IN THE AFC NORTH"), (T(9), "THEY CURL"), (T(10), "THEY CRACK"), (T(11), "*CLICK CLICK*")]), NAIL, 830, 66)
    elif k == 'madrid':
        if t < T(15):
            d = P(img, 'jbf', 540, mouth='o', eyes='wide')
            for i in range(5):
                x = 120 + i * 210; d.rectangle((x - 40, 1150, x + 40, 1210), fill=(30, 30, 35)); d.ellipse((x - 18, 1162, x + 18, 1198), fill=(120, 160, 220))
                if int(t * 4 + i) % 3 == 0: d.polygon([(x, 1180), (x - 60, 1100), (x + 60, 1100)], fill=(255, 255, 220))
            label(d, step(t, [(T(12), "MADRID: COMB LOST"), (T(13), "HAIR: A MESS"), (T(14), "CAMERAS EVERYWHERE")]), WHITE, 960, 66)
        else:
            d = P(img, 'jbf', 300, mouth='o', eyes='side_r'); d = P(img, 'th', 790, 0.6, mouth='smile', eyes='side_l')
            foot(d, 790, 1620, 0.5, nail=1.6); bubble(d, 790, 1000, 360, 110, "I GOT YOU.", 54)
    elif k == 'comb':
        if t < T(20):
            foot(d, 540, 1300, 1.8, nail=1.6 if t < T(17) else 0.6)
            d.line((700, 1050, 820, 900), fill=(150, 150, 160), width=24); d.line((720, 1060, 860, 930), fill=(110, 110, 120), width=24)
            if t >= T(17): rip(d, 540, 1150, t)
            label(d, "CLIPPERS" if t < T(17) else "*SNIP*", WHITE, 830, 90)
        else:
            if t < T(21): comb(d, 540, 1350, 2.4); label(d, "10 TOENAILS + A STICK", NAIL, 900, 70)
            else:
                d = P(img, 'jb', 540, 1.6, fb=FB + 870, mouth='smug', eyes='side_r')
                x, y, S = sp(540, FB + 870, 1.6, 450 + 120, 140); comb(d, x + math.sin(t * 5) * 60, y - 60, 1.2)
                if t >= T(24): stink(d, 300, 1000, t, col=(230, 190, 80))
                label(d, step(t, [(T(21), "*COMB COMB*"), (T(22), "PERFECT"), (T(23), "A LITTLE CRUSTY"), (T(24), "CORN CHIPS")]), NAIL, 830, 76)
    elif k == 'ritual':
        bench(d, 1640)
        d = P(img, 'th', 300, 0.58, mouth='yell' if t >= T(28) else 'flat', eyes='sleep' if t >= T(28) else 'normal')
        foot(d, 520, 1560, 0.5, nail=1.4)
        d = P(img, 'jb', 800, 0.6, mouth='smug', eyes='side_l', arm_up=t >= T(27))
        if t >= T(29): x, y, S = sp(800, FB, 0.6, 570, 140); comb(d, x, y - 30, 0.6)
        label(d, step(t, [(T(25), "PREGAME ROUTINE"), (T(26), "FEET UP"), (T(27), "*CLIP*"), (T(28), "AAAAH!"), (T(29), "*COMB*")]), WHITE, 980, 80)
    elif k == 'res':
        if t < T(32):
            d = P(img, 'jb', 540, mouth='laugh', arm_up=True); shine(d, 540, FB, 0.62, t)
            x, y, S = sp(540, FB, 0.62, 600, 290); ball(img, x + 20, y - 130, 1.2, -30); d = ImageDraw.Draw(img)
            n = min(400, int((t - T(31)) * 160)) if t >= T(31) else 0
            counter(d, f"PASS YDS: {n}" if t >= T(31) else "HAIR: 10/10")
        else:
            img = LOCK.copy(); d = P(img, 'jb', 540, mouth='smug', eyes='sleep')
            x, y, S = mouthpt(540, FB, 0.62); d.rounded_rectangle((x + 10, y - 8, x + 110, y + 8), 6, fill=(120, 80, 40)); d.ellipse((x + 104, y - 8, x + 120, y + 8), fill=(255, 120, 40))
            stink(d, x + 120, y - 30, t, col=(200, 200, 200)); label(d, "JOE COOL", WHITE, 980, 90)
    elif k == 'pedi':
        foot(d, 540, 1350, 1.8, blue=True)
        for i in range(4): a = t * 2 + i * 1.57; d.line((540 + math.cos(a) * 260, 1200 + math.sin(a) * 120, 540 + math.cos(a) * 320, 1200 + math.sin(a) * 150), fill=(255, 255, 210), width=6)
        if t < T(38): label(d, step(t, [(T(34), "PEDICURE"), (T(35), "CLEAN"), (T(36), "SHORT"), (T(37), "PAINTED BLUE")]), (90, 150, 240), 830, 84)
        else:
            img = FIELD.copy(); d = P(img, 'jbf', 540, mouth='o', eyes='wide')
            if t < T(40): label(d, "REGULAR COMB" if t < T(39) else "HAIR: FLAT", WHITE, 980, 80)
            else:
                n = min(3, int((t - T(40)) / 0.4) + 1); counter(d, f"INTs: {n}", (255, 80, 80))
    elif k == 'back':
        if t < T(44):
            d = P(img, 'th', 540, mouth='flat', eyes='side_l'); foot(d, 830, 1560, 0.6, nail=1.0 + (t - T(41)) * 0.15)
            if t >= T(43): stink(d, 830, 1380, t)
            if t >= T(42):
                n = min(30, int((t - T(42)) * 12) + 1); d.rounded_rectangle((300, 1100, 780, 1200), 16, fill=WHITE, outline=(20, 20, 20), width=5)
                text(d, (540, 1150), f"DAYS NO CLIPPING: {n}", F(FA, 44), fill=(200, 40, 40), stroke=0)
            label(d, step(t, [(T(41), "TEE FEELS TERRIBLE"), (T(42), "NO CLIPPING"), (T(43), "SAME SOCKS")]), WHITE, 960, 72)
        else:
            if t < T(45): foot(d, 540, 1350, 1.8, nail=2.4); label(d, "LONGER THAN EVER", NAIL, 830, 80)
            else:
                comb(d, 540, 1300, 2.4, brush=True); label(d, "THE TOENAIL BRUSH", NAIL, 900, 80)
    elif k == 'outro':
        d = P(img, 'jb', 330, 0.5, fb=FB + 60, mouth='smug', arm_up=True); x, y, S = sp(330, FB + 60, 0.5, 610, 200); comb(d, x, y - 30, 0.5)
        foot(d, 800, 1600, 0.6, nail=1.4); vote(d, "COMB WITH TEAMMATE TOENAILS?")
