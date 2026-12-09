T = lambda i: SENT[i][0]
BO = (251, 79, 20); BK = (25, 25, 25); FZ = (170, 60, 200); FZD = (110, 30, 140)
CHARS['th'] = player('5', (95, 62, 44), BO, numcol=BK, stroke=WHITE, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=BK)
DREADS['th'] = dict(len=380)
CHARS['jb'] = player('9', (238, 205, 180), BK, numcol=WHITE, stroke=BO, pants=WHITE, hair=(150, 110, 60), style='swoop', beard='mustache', trim=BO)
CHARS['jc'] = player('1', (100, 66, 46), BK, numcol=WHITE, stroke=BO, pants=WHITE, hair=(20, 15, 10), beard='stubble', trim=BO)
SCENES = [dict(k='intro', t=0.0, title='TEE SNAPPED'), dict(k='couch', t=T(1), title='THE COUCH'), dict(k='tv', t=T(3), title='THE COMMERCIAL'),
 dict(k='count', t=T(4), title='ONE SUNDAY'), dict(k='twitch', t=T(5), title='THE TWITCH'), dict(k='chant', t=T(6), title='4TH QUARTER'),
 dict(k='door', t=T(9), title='MONDAY'), dict(k='talk', t=T(10), title='THE STUDIO'), dict(k='tear', t=T(12), title='THE SHRED'),
 dict(k='fuzz', t=T(13), title='FUZZ EVERYWHERE'), dict(k='stuff', t=T(15), title='THE STUFFING'), dict(k='emu', t=T(16), title='THE WITNESS'),
 dict(k='cough', t=T(17), title='THE AFTERMATH'), dict(k='jb', t=T(18), title='JOE BURROW'), dict(k='jc', t=T(19), title="JA'MARR CHASE"),
 dict(k='knuck', t=T(20), title='NOW'), dict(k='outro', t=T(21), title='YOU DECIDE')]
def room():
    im = grad((70, 60, 80), (40, 35, 45)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(90, 70, 55)); return im
def studio():
    im = grad((30, 30, 40), (15, 15, 20)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(60, 60, 70))
    for x in (150, 930):
        d.line((x, 400, x, 1550), fill=(80, 80, 90), width=12); d.polygon([(x - 70, 400), (x + 70, 400), (x + 40, 500), (x - 40, 500)], fill=(200, 200, 210))
    d.rounded_rectangle((260, 1150, 820, 1550), 20, fill=(120, 180, 230))
    return im
ROOM = room(); STU = studio(); FIELD = stadium(BO, BK)
BG = dict(intro=STU, couch=ROOM, tv=grad((60, 60, 70), (30, 30, 35)), count=ROOM, twitch=ROOM, chant=ROOM, door=STU, talk=STU, tear=STU, fuzz=STU,
          stuff=STU, emu=STU, cough=FIELD, jb=lockerroom((200, 70, 20)), jc=lockerroom((200, 70, 20)), knuck=ROOM, outro=FIELD)
def fuzzball(d, x, y, r, t=0, mouth='grin', torn=0.0, shake=0):
    x += math.sin(t * 40) * shake; rnd = random.Random(3)
    n = 40
    pts = []
    for i in range(n):
        a = i * 2 * math.pi / n; rr = r * (1.0 + (0.18 if i % 2 else 0.0) + 0.04 * math.sin(t * 6 + i)) * (1 - (0.35 if torn and rnd.random() < torn else 0))
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=FZ, outline=FZD)
    for i in range(18):
        a = rnd.uniform(0, 6.28); rr = rnd.uniform(0.2, 0.8) * r; px, py = x + math.cos(a) * rr, y + math.sin(a) * rr
        d.arc((px - 18 * r / 150, py - 10 * r / 150, px + 18 * r / 150, py + 10 * r / 150), 200, 340, fill=FZD, width=max(2, int(4 * r / 150)))
    for s in (-1, 1):
        ex = x + s * r * 0.33; ey = y - r * 0.2
        d.ellipse((ex - r * 0.22, ey - r * 0.22, ex + r * 0.22, ey + r * 0.22), fill=WHITE, outline=(20, 20, 20), width=max(2, int(r / 40)))
        d.ellipse((ex - r * 0.09 + s * r * 0.04, ey - r * 0.05, ex + r * 0.09 + s * r * 0.04, ey + r * 0.13), fill=(20, 20, 20))
    if mouth == 'grin':
        d.chord((x - r * 0.5, y - r * 0.1, x + r * 0.5, y + r * 0.6), 0, 180, fill=(60, 10, 30)); d.rectangle((x - r * 0.4, y + r * 0.2, x + r * 0.4, y + r * 0.3), fill=WHITE)
    else: d.ellipse((x - r * 0.2, y + r * 0.15, x + r * 0.2, y + r * 0.5), fill=(60, 10, 30))
    d.line((x, y - r * 1.05, x + r * 0.1, y - r * 1.45), fill=FZD, width=max(3, int(r / 25))); d.ellipse((x + r * 0.03, y - r * 1.55, x + r * 0.2, y - r * 1.38), fill=(255, 200, 60))
def tufts(d, t, n=30, seed=5, y0=300, y1=1850, fall=True):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(40, 1040); y = y0 + ((rnd.uniform(0, 1) * (y1 - y0) + (t * 120 if fall else 0)) % (y1 - y0)); s = rnd.uniform(10, 24)
        d.ellipse((x - s, y - s * 0.6, x + s, y + s * 0.6), fill=FZ, outline=FZD, width=2)
def tv(d, x, y, w, h, t, inner=True, banner=None):
    d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 20, fill=(15, 15, 20), outline=(60, 60, 70), width=14)
    d.rectangle((x - w / 2 + 20, y - h / 2 + 20, x + w / 2 - 20, y + h / 2 - 20), fill=(110, 190, 240))
    if inner: fuzzball(d, x, y + 10, h * 0.28, t)
    if banner: d.rectangle((x - w / 2 + 20, y + h / 2 - 90, x + w / 2 - 20, y + h / 2 - 20), fill=(20, 20, 20)); text(d, (x, y + h / 2 - 55), banner, F(FL, 40), fill=WHITE, stroke=0)
def emu_sil(d, x, y, s=1.0):
    d.ellipse((x - 90 * s, y - 60 * s, x + 90 * s, y + 70 * s), fill=(35, 30, 30))
    d.line((x + 50 * s, y - 20 * s, x + 70 * s, y - 220 * s), fill=(35, 30, 30), width=int(26 * s)); d.ellipse((x + 45 * s, y - 270 * s, x + 105 * s, y - 210 * s), fill=(35, 30, 30))
    d.polygon([(x + 100 * s, y - 245 * s), (x + 140 * s, y - 238 * s), (x + 100 * s, y - 230 * s)], fill=(35, 30, 30))
    for s2 in (-1, 1): d.line((x + s2 * 30 * s, y + 60 * s, x + s2 * 35 * s, y + 230 * s), fill=(35, 30, 30), width=int(14 * s))
    d.ellipse((x + 75 * s, y - 252 * s, x + 91 * s, y - 236 * s), fill=WHITE); d.ellipse((x + 80 * s, y - 247 * s, x + 88 * s, y - 239 * s), fill=BK)
def hairball(d, x, y, s=1.0):
    d.ellipse((x - 30 * s, y - 22 * s, x + 30 * s, y + 22 * s), fill=FZ, outline=FZD, width=3)
    for i in range(5): d.line((x - 25 * s + i * 12 * s, y - 15 * s, x - 20 * s + i * 12 * s, y + 15 * s), fill=FZD, width=3)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        fuzzball(d, 760, 1380, 150, t, mouth='o', torn=0.4, shake=6); d = P(img, 'th', 330, 0.64, mouth='yell', eyes='angry', arm_up=True); tufts(d, t, 35)
        label(d, "TEE HIGGINS VS LIBERTY BIBERTY", (255, 140, 60), 880, 64)
    elif k == 'couch':
        tv(d, 540, 1080, 620, 400, t, banner="TIMEOUT" if T(2) <= t < T(2) + 1.3 else ("REPLAY" if t >= T(2) + 1.3 else None))
        d = P(img, 'th', 540, 0.5, fb=1800, mouth='flat', eyes='sleep'); couch(d, 540, 1720, 820)
    elif k == 'tv':
        tv(d, 540, 1350, 900, 760, t, inner=False); fuzzball(d, 540, 1360, 220, t)
        label(d, "SAVE MONEY ON CAR INSURANCE!", (255, 230, 80), 880, 70)
    elif k == 'count':
        tv(d, 540, 1300, 520, 340, t); couch(d, 540, 1720, 820); d = P(img, 'th', 540, 0.42, fb=1800, mouth='flat', eyes='angry')
        counter(d, "TIMES WATCHED: " + str(min(47, int(1 + (t - T(4)) * 16))), (255, 140, 60), 880, 700)
    elif k == 'twitch':
        sh = math.sin(t * 60) * 8 if int(t * 4) % 2 else 0
        d = P(img, 'th', 540 + sh, 1.35, fb=FB + 600, mouth='flat', eyes='angry'); label(d, "*TWITCH* *TWITCH*", (255, 90, 90), 900, 84)
    elif k == 'chant':
        d = P(img, 'th', 540, 1.35, fb=FB + 600, mouth='o', eyes='wide')
        if t < T(7): label(d, "SAYING IT ALONG... AGAINST HIS WILL", WHITE, 900, 62)
        else: bubble(d, 540, 960, 760, 160, "\"LIBERTY BIBERTY.\"", 70)
    elif k == 'door':
        x = 540; d.rounded_rectangle((340, 700, 740, 1560), 10, fill=(120, 80, 50), outline=(20, 20, 20), width=8) if t < T(9) + 3.2 else None
        if t >= T(9) + 3.2:
            d.polygon([(200, 1600), (650, 1500), (700, 1640), (240, 1760)], fill=(120, 80, 50), outline=(20, 20, 20)); text(d, (540, 1000), "BOOM!", F(FL, 120), fill=(255, 220, 60), stroke=10)
            d = P(img, 'th', 540, 0.66, mouth='yell', eyes='angry')
        else: label(d, "SKIPS PRACTICE. DRIVES TO THE STUDIO.", WHITE, 880, 58)
    elif k == 'talk':
        fuzzball(d, 760, 1400, 150, t); d = P(img, 'th', 320, 0.62, mouth='flat', eyes='angry')
        if t < T(11): bubble(d, 700, 1080, 700, 140, "\"ONLY PAY FOR WHAT YOU NEED!\"", 48)
        else: bubble(d, 340, 960, 520, 140, "\"I NEED SILENCE.\"", 56)
    elif k == 'tear':
        d = P(img, 'th', 400, 0.64, mouth='yell', eyes='angry', arm_up=True); fuzzball(d, 720, 1250, 150, t, mouth='o', torn=0.3 + (t - T(12)), shake=10); tufts(d, t, 12, seed=9)
        text(d, (540, 1000), "*RRRIIIP*", F(FL, 100), fill=(255, 220, 60), stroke=10)
    elif k == 'fuzz':
        d = P(img, 'th', 540, 0.66 if t < T(14) else 1.3, fb=FB if t < T(14) else FB + 560, mouth='yell', eyes='angry'); tufts(d, t, 60, seed=11)
        if t >= T(14):
            for i in range(6): hx, hy, S = sp(540, FB + 560, 1.3, 330 + i * 45, 230 + (i % 2) * 20); d.ellipse((hx - 12, hy - 8, hx + 12, hy + 8), fill=FZ, outline=FZD, width=2)
            label(d, step(t, [(T(14), "IN THE LIGHTS"), (T(14) + 1.0, "IN THE CAMERAS"), (T(14) + 2.0, "STUCK TO HIS SWEAT")]), WHITE, 900, 80)
    elif k == 'stuff':
        d = P(img, 'th', 540, 1.3, fb=FB + 560, mouth='flat', eyes='angry')
        d.ellipse((680, 1600, 980, 1840), fill=(245, 240, 225), outline=(150, 140, 120), width=6)
        for i in range(3): stink(d, 770 + i * 70, 1560, t + i * 0.5, (200, 170, 120))
        label(d, "FISTFUL OF STUFFING" if t < T(15) + 1.5 else "SMELLS LIKE A 40 YEAR OLD COUCH", (255, 230, 150), 900, 62)
    elif k == 'emu':
        tufts(d, t, 30, seed=11, fall=False); emu_sil(d, 860, 1450, 1.3); d = P(img, 'th', 330, 0.6, mouth='smug', eyes='side_l')
        label(d, "THE EMU JUST WATCHED", WHITE, 880, 80)
    elif k == 'cough':
        d = P(img, 'th', 540, 0.66, mouth='o', eyes='sleep'); x, y, S = mouthpt(540, FB, 0.66)
        hairball(d, x + 60 + (t * 300 % 300), y + 40 + (t * 300 % 300) * 0.6, 1.3)
        label(d, step(t, [(T(17), "*HACK*"), (T(17) + 0.8, "DAY 1"), (T(17) + 1.6, "DAY 2"), (T(17) + 2.4, "DAY 3")]), FZ, 880, 90)
    elif k == 'jb':
        d = P(img, 'jb', 330, 0.62, mouth='o', eyes='wide', arm_up=True); x, y, S = sp(330, FB, 0.62, 680, 200)
        d.chord((x - 90, y - 80, x + 90, y + 80), 180, 360, fill=BO, outline=BK, width=6); hairball(d, x, y - 20, 1.4); label(d, "IN HIS HELMET", WHITE, 880, 84)
    elif k == 'jc':
        d = P(img, 'jc', 330, 0.62, mouth='o', eyes='wide'); d.chord((560, 1350, 900, 1560), 0, 180, fill=WHITE, outline=BK, width=8)
        for i in range(6): d.ellipse((590 + i * 50, 1430, 620 + i * 50, 1460), fill=(220, 170, 80))
        hairball(d, 730, 1430, 1.6); label(d, "IN HIS CEREAL", WHITE, 880, 84)
    elif k == 'knuck':
        tv(d, 540, 1150, 620, 420, t); d = P(img, 'th', 540, 0.5, fb=1850, mouth='smug', eyes='angry')
        if int(t * 3) % 2: text(d, (540, 1500), "*CRACK*", F(FL, 80), fill=(255, 220, 60), stroke=8)
        label(d, "WAITING FOR THE NEXT BREAK", WHITE, 880, 70)
    elif k == 'outro':
        d = P(img, 'th', 420, 0.55, mouth='smug', eyes='angry'); tufts(d, t, 20, seed=4)
        d.rounded_rectangle((60, 860, 1020, 1080), 30, fill=WHITE, outline=(20, 20, 20), width=6); text(d, (540, 970), "WHO SHOULD TEE SHRED NEXT?", F(FL, 56), fill=BK, stroke=0)
