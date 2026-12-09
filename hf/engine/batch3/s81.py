T = lambda i: SENT[i][0]
BO = (251, 79, 20); BK = (25, 25, 25); 
CHARS['th'] = player('5', (95, 62, 44), BO, numcol=BK, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=BK)
DREADS['th'] = dict(len=380)
CHARS['jb'] = player('9', (238, 205, 180), BK, numcol=WHITE, stroke=BO, pants=WHITE, hair=(150, 110, 60), style='swoop', beard='mustache', trim=BO)
CHARS['jc'] = player('1', (100, 66, 46), BK, numcol=WHITE, stroke=BO, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=BO)

EM = (120, 100, 80); EMD = (70, 55, 40)
def emu(d, x, y, s=1.0, t=0, plucked=0.0, mouth='closed', shake=0, scream=False):
    # original cartoon emu with round glasses; (x, y) = feet on ground
    x += math.sin(t * 40) * shake; rnd = random.Random(7)
    by = y - 330 * s
    for lx in (-40, 40): d.line((x + lx * s, by + 60 * s, x + lx * s * 1.2, y), fill=(90, 80, 70), width=max(3, int(16 * s)))
    d.ellipse((x - 150 * s, by - 110 * s, x + 150 * s, by + 110 * s), fill=EM, outline=EMD, width=max(2, int(6 * s)))
    for i in range(36):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(0.75, 1.15); px, py = x + math.cos(a) * 150 * s * r, by + math.sin(a) * 110 * s * r
        if rnd.random() >= plucked:
            d.polygon([(px - 22 * s, py - 10 * s), (px + 22 * s, py - 10 * s), (px + 4 * s, py + 50 * s)], fill=EM if i % 2 else (100, 82, 64), outline=EMD)
    for i in range(55):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(0.1, 0.85); px, py = x + math.cos(a) * 140 * s * r, by + math.sin(a) * 100 * s * r
        if rnd.random() < plucked: d.ellipse((px - 24 * s, py - 17 * s, px + 24 * s, py + 17 * s), fill=(245, 175, 175))
        else: d.line((px, py - 22 * s, px + rnd.uniform(-10, 10) * s, py + 26 * s), fill=EMD, width=max(2, int(6 * s)))
    nx = x + 90 * s; d.line((nx, by - 60 * s, nx + 10 * s, by - 330 * s), fill=(80, 105, 140), width=max(4, int(34 * s)))
    for i in range(14):
        fy = by - 70 * s - i * 19 * s; fx = nx + 10 * s * i / 13
        for sd in (-1, 1): d.line((fx, fy, fx + sd * 34 * s, fy + 16 * s), fill=(60, 80, 110), width=max(2, int(6 * s)))
    hx, hy = nx + 15 * s, by - 370 * s
    d.ellipse((hx - 85 * s, hy - 70 * s, hx + 85 * s, hy + 70 * s), fill=(80, 105, 140), outline=EMD, width=max(2, int(5 * s)))
    if scream: d.polygon([(hx + 70 * s, hy - 5 * s), (hx + 180 * s, hy - 40 * s), (hx + 85 * s, hy + 10 * s)], fill=(60, 50, 40)); d.polygon([(hx + 70 * s, hy + 15 * s), (hx + 180 * s, hy + 50 * s), (hx + 85 * s, hy + 25 * s)], fill=(60, 50, 40))
    else: d.polygon([(hx + 70 * s, hy - 5 * s), (hx + 160 * s, hy + 10 * s), (hx + 70 * s, hy + 25 * s)], fill=(60, 50, 40))
    for gx in (-32, 32):
        d.ellipse((hx + gx * s - 32 * s, hy - 38 * s, hx + gx * s + 32 * s, hy + 26 * s), fill=WHITE, outline=(20, 20, 20), width=max(2, int(8 * s)))
        d.ellipse((hx + gx * s - 9 * s, hy - 15 * s, hx + gx * s + 9 * s, hy + 3 * s), fill=(20, 20, 20))
    for i in range(4): d.line((hx - 20 * s + i * 12 * s, hy - 45 * s, hx - 30 * s + i * 14 * s, hy - 75 * s), fill=EMD, width=max(2, int(5 * s)))
def feathers(d, t, n=30, seed=5, y0=300, y1=1850, fall=True):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(40, 1040); y = y0 + ((rnd.uniform(0, 1) * (y1 - y0) + (t * 140 if fall else 0)) % (y1 - y0)); s = rnd.uniform(14, 30); a = math.sin(t * 3 + i) * 0.6
        dx, dy = math.cos(a) * s, math.sin(a) * s
        d.line((x - dx, y - dy, x + dx, y + dy), fill=EMD, width=10); d.line((x - dx, y - dy, x + dx, y + dy), fill=EM, width=6)
def feather(d, x, y, s=1.0):
    d.ellipse((x - 50 * s, y - 14 * s, x + 50 * s, y + 14 * s), fill=EM, outline=EMD, width=3); d.line((x - 60 * s, y, x + 50 * s, y), fill=EMD, width=3)
SCENES = [dict(k='intro', t=0.0, title='TEE SNAPPED'), dict(k='couch', t=T(1), title='THE COUCH'), dict(k='tv', t=T(3), title='THE COMMERCIAL'),
 dict(k='count', t=T(4), title='ONE SUNDAY'), dict(k='twitch', t=T(5), title='THE TWITCH'), dict(k='chant', t=T(6), title='4TH QUARTER'),
 dict(k='door', t=T(7), title='MONDAY'), dict(k='talk', t=T(8), title='THE STUDIO'), dict(k='tear', t=T(10), title='THE PLUCKING'),
 dict(k='fuzz', t=T(11), title='FEATHERS EVERYWHERE'), dict(k='scream', t=T(13), title='THE SCREAM'), dict(k='stuff', t=T(14), title='THE TAIL'),
 dict(k='cough', t=T(15), title='THE AFTERMATH'), dict(k='jb', t=T(16), title='JOE BURROW'), dict(k='jc', t=T(17), title="JA'MARR CHASE"),
 dict(k='knuck', t=T(18), title='NOW'), dict(k='outro', t=T(19), title='YOU DECIDE')]
def room():
    im = grad((70, 60, 80), (40, 35, 45)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(90, 70, 55)); return im
def studio():
    im = grad((30, 30, 40), (15, 15, 20)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(60, 60, 70))
    for x in (150, 930):
        d.line((x, 400, x, 1550), fill=(80, 80, 90), width=12); d.polygon([(x - 70, 400), (x + 70, 400), (x + 40, 500), (x - 40, 500)], fill=(200, 200, 210))
    d.rounded_rectangle((260, 1150, 820, 1550), 20, fill=(120, 180, 230))
    return im
ROOM = room(); STU = studio(); FIELD = stadium(BO, BK)
def tv(d, x, y, w, h, t, inner=True, banner=None):
    d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 20, fill=(15, 15, 20), outline=(60, 60, 70), width=14)
    d.rectangle((x - w / 2 + 20, y - h / 2 + 20, x + w / 2 - 20, y + h / 2 - 20), fill=(110, 190, 240))
    if inner: emu(d, x - 30, y + h * 0.45, h * 0.0012, t, plucked=0)
    if banner: d.rectangle((x - w / 2 + 20, y + h / 2 - 90, x + w / 2 - 20, y + h / 2 - 20), fill=(20, 20, 20)); text(d, (x, y + h / 2 - 55), banner, F(FL, 40), fill=WHITE, stroke=0)

BG = dict(intro=STU, couch=ROOM, tv=grad((60, 60, 70), (30, 30, 35)), count=ROOM, twitch=ROOM, chant=ROOM, door=STU, talk=STU, tear=STU, fuzz=STU,
          scream=STU, stuff=STU, cough=FIELD, jb=lockerroom((200, 70, 20)), jc=lockerroom((200, 70, 20)), knuck=ROOM, outro=FIELD)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        emu(d, 760, 1800, 0.95, t, plucked=0.5, shake=6, scream=True); d = P(img, 'th', 300, 0.64, mouth='yell', eyes='angry', arm_up=True); feathers(d, t, 35)
        label(d, "TEE HIGGINS VS THE EMU", (255, 140, 60), 880, 76)
    elif k == 'couch':
        tv(d, 540, 1080, 620, 400, t, banner="TIMEOUT" if T(2) <= t < T(2) + 1.3 else ("REPLAY" if t >= T(2) + 1.3 else None))
        d = P(img, 'th', 540, 0.5, fb=1800, mouth='flat', eyes='sleep'); couch(d, 540, 1720, 820)
    elif k == 'tv':
        tv(d, 540, 1350, 900, 760, t, inner=False); emu(d, 500, 1720, 0.85, t)
        label(d, "SAVE MONEY ON CAR INSURANCE", (255, 230, 80), 880, 70)
    elif k == 'count':
        tv(d, 540, 1300, 520, 340, t); couch(d, 540, 1720, 820); d = P(img, 'th', 540, 0.42, fb=1800, mouth='flat', eyes='angry')
        counter(d, "TIMES WATCHED: " + str(min(47, int(1 + (t - T(4)) * 16))), (255, 140, 60), 880, 700)
    elif k == 'twitch':
        sh = math.sin(t * 60) * 8 if int(t * 4) % 2 else 0
        d = P(img, 'th', 540 + sh, 1.35, fb=FB + 600, mouth='flat', eyes='angry'); label(d, "*TWITCH* *TWITCH*", (255, 90, 90), 900, 84)
    elif k == 'chant':
        d = P(img, 'th', 540, 1.35, fb=FB + 600, mouth='o', eyes='wide'); label(d, "WORD FOR WORD. AGAINST HIS WILL.", WHITE, 900, 60)
    elif k == 'door':
        if t < T(7) + 3.0:
            d.rounded_rectangle((340, 700, 740, 1560), 10, fill=(120, 80, 50), outline=(20, 20, 20), width=8); label(d, "SKIPS PRACTICE. DRIVES TO THE STUDIO.", WHITE, 880, 58)
        else:
            d.polygon([(200, 1600), (650, 1500), (700, 1640), (240, 1760)], fill=(120, 80, 50), outline=(20, 20, 20)); text(d, (540, 1000), "BOOM!", F(FL, 120), fill=(255, 220, 60), stroke=10)
            d = P(img, 'th', 540, 0.66, mouth='yell', eyes='angry')
    elif k == 'talk':
        emu(d, 780, 1800, 0.9, t); d = P(img, 'th', 300, 0.62, mouth='flat', eyes='angry')
        if t < T(9): bubble(d, 700, 900, 700, 140, "\"ONLY PAY FOR WHAT YOU NEED.\"", 46)
        else: bubble(d, 340, 960, 520, 140, "\"I NEED SILENCE.\"", 56)
    elif k == 'tear':
        emu(d, 760, 1800, 0.9, t, plucked=0.2 + (t - T(10)) * 0.4, shake=10, scream=True); d = P(img, 'th', 380, 0.64, mouth='yell', eyes='angry', arm_up=True); feathers(d, t, 12, seed=9)
        text(d, (540, 1000), "*PLUCK* *PLUCK*", F(FL, 84), fill=(255, 220, 60), stroke=10)
    elif k == 'fuzz':
        d = P(img, 'th', 540, 0.66 if t < T(12) else 1.3, fb=FB if t < T(12) else FB + 560, mouth='yell', eyes='angry'); feathers(d, t, 50, seed=11)
        if t >= T(12):
            for i in range(4): hx, hy, S = sp(540, FB + 560, 1.3, 330 + i * 70, 230 + (i % 2) * 20); feather(d, hx, hy, 0.6)
            label(d, step(t, [(T(12), "IN THE LIGHTS"), (T(12) + 1.0, "IN THE CAMERAS"), (T(12) + 2.0, "STUCK TO HIS SWEAT")]), WHITE, 900, 80)
    elif k == 'scream':
        emu(d, 560, 1850, 1.0, t, plucked=0.7, shake=8, scream=True); feathers(d, t, 20, seed=3)
        text(d, (540, 1000), "WEE-OO WEE-OO", F(FL, 90), fill=(255, 80, 80), stroke=10)
    elif k == 'stuff':
        d = P(img, 'th', 540, 1.3, fb=FB + 560, mouth='flat', eyes='angry')
        for i in range(4): feather(d, 800, 1640 + i * 40, 1.6)
        for i in range(3): stink(d, 720 + i * 80, 1560, t + i * 0.5, (170, 200, 110))
        label(d, "SMELLS LIKE A WET PETTING ZOO", (190, 220, 120), 900, 62)
    elif k == 'cough':
        d = P(img, 'th', 540, 0.66, mouth='o', eyes='sleep'); x, y, S = mouthpt(540, FB, 0.66)
        feather(d, x + 80 + (t * 300 % 300), y + 40 + (t * 300 % 300) * 0.6, 1.2)
        label(d, step(t, [(T(15), "*HACK*"), (T(15) + 0.8, "DAY 1"), (T(15) + 1.6, "DAY 2"), (T(15) + 2.4, "DAY 3")]), WHITE, 880, 90)
    elif k == 'jb':
        d = P(img, 'jb', 330, 0.62, mouth='o', eyes='wide', arm_up=True); x, y, S = sp(330, FB, 0.62, 680, 200)
        d.chord((x - 90, y - 80, x + 90, y + 80), 180, 360, fill=BO, outline=BK, width=6); feather(d, x, y - 20, 1.2); label(d, "IN HIS HELMET", WHITE, 880, 84)
    elif k == 'jc':
        d = P(img, 'jc', 330, 0.62, mouth='o', eyes='wide'); d.chord((560, 1350, 900, 1560), 0, 180, fill=WHITE, outline=BK, width=8)
        for i in range(6): d.ellipse((590 + i * 50, 1430, 620 + i * 50, 1460), fill=(220, 170, 80))
        feather(d, 730, 1420, 1.3); label(d, "IN HIS CEREAL", WHITE, 880, 84)
    elif k == 'knuck':
        tv(d, 540, 1150, 620, 420, t); d = P(img, 'th', 540, 0.5, fb=1850, mouth='smug', eyes='angry')
        if int(t * 3) % 2: text(d, (540, 1500), "*CRACK*", F(FL, 80), fill=(255, 220, 60), stroke=8)
        label(d, "WAITING FOR THE NEXT BREAK", WHITE, 880, 70)
    elif k == 'outro':
        d = P(img, 'th', 420, 0.55, mouth='smug', eyes='angry'); feathers(d, t, 20, seed=4)
        d.rounded_rectangle((60, 860, 1020, 1080), 30, fill=WHITE, outline=(20, 20, 20), width=6); text(d, (540, 970), "WHO SHOULD TEE PLUCK NEXT?", F(FL, 58), fill=BK, stroke=0)
