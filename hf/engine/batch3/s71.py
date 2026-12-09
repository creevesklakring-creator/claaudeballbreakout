T = lambda i: SENT[i][0]
GB = (1, 35, 82); GR = (163, 13, 45); VP = (79, 38, 131); VG = (255, 198, 47); MUS = (225, 175, 30)
CHARS['jj'] = player('18', (238, 205, 180), GB, numcol=WHITE, stroke=GR, pants=(170, 170, 175), hair=(90, 60, 40), style='swoop', beard='stubble', trim=GR)
CHARS['jjv'] = player('9', (238, 205, 180), VP, numcol=WHITE, stroke=VG, pants=WHITE, hair=(90, 60, 40), style='swoop', beard='stubble', trim=VG)
CHARS['ko'] = coach((235, 200, 175), VP, hair=(200, 170, 110), style='swoop', pants=(195, 170, 120))
CHARS['jef'] = player('18', (140, 95, 65), VP, numcol=WHITE, stroke=VG, pants=WHITE, hair=(20, 15, 10), beard='mustache', trim=VG)
CHARS['vol'] = player('70', (200, 160, 125), VP, numcol=WHITE, stroke=VG, pants=WHITE, big=True, beard='full', hair=(90, 60, 35), trim=VG)
CHARS['d1'] = player('54', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['d2'] = player('91', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), big=True)
CHARS['fan'] = civ((235, 200, 175), hair=(170, 120, 60), beard='full')
CHARS['fan2'] = civ((200, 150, 110), hair=(40, 30, 20))
CHARS['vend'] = civ((215, 175, 145), hair=(60, 45, 30), beard='mustache')
SCENES = [dict(k='intro', t=0.0, title='DIJON NIPPLES'), dict(k='bio', t=T(1), title='THE QB'), dict(k='trade', t=T(6), title='THE REAL REASON'),
 dict(k='camp', t=T(8), title='TRAINING CAMP'), dict(k='swell', t=T(12), title='THE SWELLING'), dict(k='taste', t=T(14), title='TASTING NOTES'),
 dict(k='sack', t=T(18), title='THE SACK'), dict(k='lr', t=T(23), title='THE LOCKER ROOM'), dict(k='dap', t=T(25), title='THE DAP'),
 dict(k='ship', t=T(26), title='THE TRADE'), dict(k='nyg', t=T(27), title='NEW YORK'), dict(k='vend', t=T(30), title='THE VENDORS'),
 dict(k='scram', t=T(33), title='THE SCRAMBLE'), dict(k='win', t=T(35), title='FIRST START'), dict(k='deal', t=T(37), title='THE DEAL'), dict(k='outro', t=T(38), title='YOU DECIDE')]
VF = stadium(VP, VG); GF = stadium(GB, GR)
BG = dict(intro=GF, bio=GF, trade=VF, camp=VF, swell=VF, taste=grad((250, 230, 150), (240, 200, 90)), sack=VF, lr=lockerroom((80, 50, 120)), dap=VF, ship=grad((120, 170, 220), (200, 220, 240)), nyg=GF, vend=GF, scram=GF, win=GF, deal=office_bg(), outro=GF)
def nips(d, cx, fb, sc, t, r=55, burst=False):
    for s in (-1, 1):
        x, y, S = sp(cx, fb, sc, 450 + s * 128, 650); R = r * 0.95 * S * (1 + 0.05 * math.sin(t * 8 + s))
        if burst:
            for i in range(8): a = i * 0.785 + s; d.ellipse((x + math.cos(a) * R * 1.4 - 14 * S, y + math.sin(a) * R * 1.4 - 14 * S, x + math.cos(a) * R * 1.4 + 14 * S, y + math.sin(a) * R * 1.4 + 14 * S), fill=MUS)
            d.ellipse((x - R * 0.9, y - R * 0.7, x + R * 0.9, y + R * 0.7), fill=MUS)
        else:
            d.ellipse((x - R, y - R, x + R, y + R), fill=MUS, outline=(150, 110, 10), width=max(2, int(5 * S))); d.ellipse((x - R * 0.5, y - R * 0.6, x - R * 0.15, y - R * 0.25), fill=(255, 235, 150))
            for i in range(5): d.ellipse((x - R * 0.5 + i * R * 0.25, y + (i % 2) * R * 0.3, x - R * 0.5 + i * R * 0.25 + 6 * S, y + (i % 2) * R * 0.3 + 6 * S), fill=(140, 90, 20))
def splat(d, x, y, s=1.0):
    d.ellipse((x - 60 * s, y - 25 * s, x + 60 * s, y + 25 * s), fill=MUS)
    for i in range(5): a = i * 1.25; d.ellipse((x + math.cos(a) * 70 * s - 12 * s, y + math.sin(a) * 30 * s - 10 * s, x + math.cos(a) * 70 * s + 12 * s, y + math.sin(a) * 30 * s + 10 * s), fill=MUS)
def pretzel(d, x, y, s=1.0):
    for a, b in ((-1, 0), (1, 0)): d.ellipse((x + a * 40 * s - 45 * s, y - 40 * s, x + a * 40 * s + 45 * s, y + 40 * s), outline=(170, 110, 50), width=int(18 * s))
    d.arc((x - 90 * s, y - 20 * s, x + 90 * s, y + 90 * s), 200, 340, fill=(170, 110, 50), width=int(18 * s))
def JJ(img, x, sc=0.62, fb=None, t=0, key='jj', r=55, burst=False, mus=True, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw)
    if mus: nips(d, x, fb, sc, t, r, burst)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JJ(img, 400, 0.68, t=t, r=62, mouth='o', eyes='wide'); pretzel(d, 820, 1500, 1.2); label(d, "JJ McCARTHY: DIJON INSIDE", MUS, 880, 76)
    elif k == 'bio':
        d = JJ(img, 770, mus=False, mouth='smile'); card(d, t, [(T(1), "JJ McCARTHY"), (T(2), "GIANTS QB"), (T(3), "#18"), (T(4), "1ST ROUND PICK"), (T(5), "NATTY CHAMP")], hl=GR, size=44, gap=72)
    elif k == 'trade':
        d = P(img, 'ko', 780, 0.62, mouth='flat', eyes='side_l', headset=True); d = JJ(img, 330, 0.6, key='jjv', mus=False, mouth='o')
        label(d, "'FLUNKED QB SCHOOL'" if t < T(7) else "...NOT THE REAL REASON", WHITE, 880, 76)
    elif k == 'camp':
        stp = step(t, [(T(8), 0), (T(9), 1), (T(10), 2), (T(11), 3)])
        d = JJ(img, 540, 0.7, key='jjv', mus=stp >= 2, r=25 if stp == 2 else 40, t=t, mouth="flat" if stp < 2 else "o", eyes="side_l" if stp else "normal")
        if stp >= 1: x, y, S = chestpt(540, FB, 0.7, -1); [d.line((x - 60 + i * 30, y - 40, x - 50 + i * 30, y - 70), fill=WHITE, width=5) for i in range(5)]
        label(d, ["TRAINING CAMP", "ITCHY", "PUFFY", "YELLOW"][stp], MUS if stp == 3 else WHITE, 880, 96)
    elif k == 'swell':
        d = JJ(img, 540, 1.3, fb=FB + 520, key='jjv', t=t, r=40 + min(40, (t - T(12)) * 15), mouth='o', eyes='wide')
        label(d, "2 LITTLE WATER BALLOONS" if t < T(13) else "FULL OF DIJON", MUS, 880, 80)
    elif k == 'taste':
        d.rounded_rectangle((330, 1250, 750, 1750), 40, fill=(240, 230, 210), outline=(20, 20, 20), width=8); d.rectangle((330, 1350, 750, 1650), fill=MUS); text(d, (540, 1500), "DIJON", F(FL, 90), fill=(120, 70, 10), stroke=0)
        label(d, step(t, [(T(14), "SPICY"), (T(15), "GRAINY"), (T(16), "VERY FRENCH"), (T(17), "A LITTLE WINE")]), MUS, 960, 100)
    elif k == 'sack':
        burst = t >= T(18) + 1.2
        d = P(img, 'd2', 760, 0.6, angle=-20, mouth='yell', eyes='angry'); d = JJ(img, 360, 0.6, key='jjv', t=t, burst=burst, angle=0, mouth='o', eyes='wide')
        if burst: text(d, (540, 1050), "SPLURT!", F(FL, 96), fill=MUS, stroke=10)
        if t >= T(20): splat(d, 300, 1840, 1.5)
        if t >= T(22): d = P(img, 'ko', 900, 0.45, fb=FB + 20, mouth='o', eyes='wide'); splat(d, 900, 1720, 0.7)
        label(d, step(t, [(T(18), "EVERY SACK"), (T(19), "THEY BURST"), (T(20), "THE TURF"), (T(21), "THE LINEMEN"), (T(22), "O'CONNELL'S KHAKIS")]), MUS, 880, 76)
    elif k == 'lr':
        d = JJ(img, 360, 0.6, key='jjv', t=t, mouth='flat'); stink(d, 700, 1300, t, MUS)
        if t >= T(24): d.rounded_rectangle((640, 1550, 960, 1680), 40, fill=(220, 170, 100), outline=(120, 80, 30), width=6); text(d, (800, 1615), "BREAD", F(FL, 50), fill=(120, 70, 20), stroke=0)
        label(d, "SMELLS LIKE A SANDWICH SHOP" if t < T(24) else "TRAINERS BRING BREAD", WHITE, 880, 64)
    elif k == 'dap':
        d = JJ(img, 360, 0.6, key='jjv', t=t, mouth='laugh', arm_up=True); splat(d, 700, 1850, 1.2)
        d = P(img, 'jef', 740, 0.6, fb=FB + 40, angle=-40 if t > T(25) + 1.6 else 0, mouth='o', eyes='wide', arm_up=t <= T(25) + 1.6)
        label(d, "JEFFERSON: DAP... SLIP", WHITE, 880, 76)
    elif k == 'ship':
        d.rectangle((0, 1550, W, H), fill=(40, 90, 160)); d.polygon([(200, 1450), (880, 1450), (800, 1600), (280, 1600)], fill=(150, 60, 40), outline=(20, 20, 20))
        d.rectangle((420, 1250, 660, 1450), fill=(200, 160, 90), outline=(20, 20, 20), width=6); text(d, (540, 1350), "TO: NEW\nYORK", F(FL, 40), fill=(20, 20, 20), stroke=0)
        label(d, "SHIPPED TO NEW YORK", WHITE, 880, 84)
    elif k == 'nyg':
        d = JJ(img, 330, 0.6, t=t, mouth='laugh', arm_up=t >= T(29))
        for i, x in enumerate((640, 800, 960)): d = P(img, 'fan' if i % 2 else 'fan2', x, 0.42, fb=FB - 10, mouth='laugh'); x2, y2, S = sp(x, FB - 10, 0.42, 300, 830); pretzel(d, x2, y2, 0.5)
        label(d, "THE GIANTS LOVE IT" if t < T(28) else ("PRETZELS UP" if t < T(29) else "*SQUEEZE*"), MUS, 880, 84)
    elif k == 'vend':
        d.rectangle((560, 1300, 1000, 1700), fill=(220, 40, 40), outline=(20, 20, 20), width=6); text(d, (780, 1360), "HOT DOGS", F(FL, 50), fill=WHITE, stroke=0)
        d = P(img, 'vend', 330, 0.6, mouth='yell', eyes='angry', arm_up=True)
        label(d, step(t, [(T(30), "VENDORS: FURIOUS"), (T(31), "MUSTARD SALES: 0"), (T(32), "COMPLAINT FILED")]), WHITE, 880, 80)
    elif k == 'scram':
        x = 300 + ((t - T(33)) * 150) % 300; d.line([(0, 1800), (x, 1780)], fill=MUS, width=40)
        d = JJ(img, x + 100, 0.55, t=t, mouth='laugh'); speedlines(d, x, 1300, t)
        for i, dx in enumerate((150, 300)): d = P(img, 'd1' if i else 'd2', dx, 0.45, fb=FB + 40, angle=70 if (t + i) % 1 > 0.5 else -70, mouth='o', eyes='wide')
        label(d, "THE DIJON TRAIL" if t < T(34) else "BOWLING PINS", MUS, 880, 90)
    elif k == 'win':
        d = JJ(img, 540, 0.66, t=t, mouth='laugh', arm_up=True); stink(d, 250, 1300, t, MUS); stink(d, 830, 1300, t + 0.5, MUS)
        label(d, "FIRST START: WIN" if t < T(36) else "STADIUM SMELLS LIKE A DELI", MUS, 880, 70)
    elif k == 'deal':
        d = JJ(img, 360, 0.6, t=t, mouth='smug', arm_up=True); d.rectangle((640, 1500, 980, 1700), fill=WHITE, outline=(20, 20, 20), width=5)
        text(d, (810, 1560), "MUSTARD CO.", F(FL, 36), fill=(20, 20, 20), stroke=0); d.line((680, 1660, 940, 1640), fill=(30, 60, 200), width=5)
        label(d, "SIGNED: MUSTARD DEAL", MUS, 880, 84)
    elif k == 'outro':
        d = JJ(img, 360, 0.55, t=t, mouth='smile'); pretzel(d, 800, 1650, 1.1); vote(d, "DIP YOUR PRETZEL IN JJ'S MUSTARD?")
