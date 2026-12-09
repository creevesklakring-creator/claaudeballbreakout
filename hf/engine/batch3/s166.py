T = lambda i: SENT[i][0]
HT = (0, 120, 140); HP = (29, 17, 96); BK = (20, 20, 20); RKS = (240, 210, 190)
CHARS['rk'] = player('', RKS, HT, numcol=WHITE, stroke=HP, pants=HT, hair=(130, 95, 60), style='short', big=True, trim=HP)
CHARS['rks'] = coach(RKS, (30, 40, 70), hair=(130, 95, 60), style='short', pants=(30, 40, 70))
CHARS['bm'] = player('24', (120, 80, 56), HT, numcol=WHITE, stroke=HP, pants=HT, hair=(20, 15, 10), style='short', beard='mustache', trim=HP)
CHARS['kk'] = player('7', (240, 210, 190), HT, numcol=WHITE, stroke=HP, pants=HT, hair=(150, 110, 70), style='short', trim=HP)
CHARS['oc'] = coach((230, 200, 180), (90, 90, 95), hair=(120, 120, 125), style='swoop', pants=(60, 60, 65))
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('rk', 'bm', 'kk'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='KALK FOR PRESIDENT'), dict(k='bench', t=T(1), title='THE HORNETS BENCH'), dict(k='announce', t=T(3), title='THE ANNOUNCEMENT'),
 dict(k='plat', t=T(4), title='THE PLATFORM'), dict(k='crowd', t=T(8), title='THE CROWD'), dict(k='trail', t=T(9), title='THE CAMPAIGN TRAIL'),
 dict(k='staff', t=T(13), title='THE STAFF'), dict(k='bus', t=T(16), title='THE BUS TOUR'), dict(k='rally', t=T(17), title='THE RALLIES'),
 dict(k='couch', t=T(18), title='CONGRESS'), dict(k='debate', t=T(19), title='THE DEBATE'), dict(k='elect', t=T(20), title='ELECTION NIGHT'),
 dict(k='speech', t=T(22), title='VICTORY SPEECH'), dict(k='wh', t=T(23), title='THE WHITE HOUSE'), dict(k='eo', t=T(24), title='EXECUTIVE ORDER'), dict(k='outro', t=T(25), title='YOU DECIDE')]
CT = court(HT, HP, name='CHARLOTTE')
def outdoor(sky=(140, 190, 240), ground=(90, 160, 80)):
    im = grad(sky, (200, 225, 245)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=ground); return im
def stage():
    im = grad((20, 30, 70), (60, 20, 40)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(70, 40, 40))
    for i in range(10): d.polygon([(100 + i * 100, 1000), (60 + i * 100, 960), (140 + i * 100, 960)], fill=(250, 250, 250))
    return im
OUT = outdoor(); STG = stage()
BG = {s['k']: (OUT if s['k'] in ('trail', 'bus', 'rally', 'wh') else STG if s['k'] in ('debate', 'elect', 'speech', 'couch', 'eo') else CT) for s in SCENES}
def podium(d, x, y=1560, txt='KALK'):
    d.polygon([(x - 140, y - 260), (x + 140, y - 260), (x + 110, y + 100), (x - 110, y + 100)], fill=(120, 80, 50), outline=BK); d.rounded_rectangle((x - 110, y - 200, x + 110, y - 120), 10, fill=(30, 60, 140), outline=WHITE, width=4)
    text(d, (x, y - 160), txt, F(FA, 44), fill=WHITE, stroke=0)
def yard(d, x, y, s=1.0):
    d.line((x - 60 * s, y, x - 60 * s, y + 180 * s), fill=(120, 120, 120), width=6); d.line((x + 60 * s, y, x + 60 * s, y + 180 * s), fill=(120, 120, 120), width=6)
    d.rectangle((x - 140 * s, y - 100 * s, x + 140 * s, y + 40 * s), fill=WHITE, outline=(30, 60, 140), width=6); text(d, (x, y - 50 * s), "KALK FOR", F(FA, int(40 * s)), fill=(30, 60, 140), stroke=0); text(d, (x, y), "THE PEOPLE", F(FA, int(36 * s)), fill=(200, 30, 40), stroke=0)
def RK(img, x, sc=0.62, fb=None, suit=False, **kw): return P(img, 'rks' if suit else 'rk', x, sc, fb=fb, **kw)
def whitehouse(d, cx=540, y=1560, tall=False):
    hgt = 420 if tall else 300; d.rectangle((cx - 360, y - hgt, cx + 360, y), fill=(245, 245, 240), outline=BK, width=5)
    d.polygon([(cx - 160, y - hgt), (cx, y - hgt - 110), (cx + 160, y - hgt)], fill=(235, 235, 230), outline=BK)
    for i in range(6): d.rectangle((cx - 150 + i * 60, y - hgt + 20, cx - 130 + i * 60, y), fill=(225, 225, 220), outline=(150, 150, 150))
    d.rectangle((cx - 40, y - (240 if tall else 120), cx + 40, y), fill=(90, 60, 40), outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = RK(img, 540, 0.62, mouth='yell', arm_up=True); podium(d, 540, 1720); yard(d, 880, 1700, 0.8); label(d, "PRESIDENT KALKBRENNER", WHITE, 880, 80)
    elif k == 'bench':
        d.rectangle((60, 1700, 1020, 1760), fill=HP, outline=BK, width=6); d = RK(img, 540, 0.58, fb=1800, mouth='flat'); label(d, "7 FOOT 1. HIP SORENESS. BORED." if t >= T(2) else "THE HORNETS BENCH", WHITE, 880, 72)
    elif k == 'announce':
        d = RK(img, 540, 0.62, mouth='yell', arm_up=True); d.rounded_rectangle((720, 1150, 780, 1280), 20, fill=(60, 60, 70), outline=BK, width=4); label(d, "HALFTIME ANNOUNCEMENT", WHITE, 880, 84)
    elif k == 'plat':
        d = RK(img, 300, 0.56, mouth='smile', arm_up=True); d.rounded_rectangle((540, 1100, 1020, 1650), 16, fill=WHITE, outline=BK, width=6); text(d, (780, 1160), "PLATFORM", F(FA, 52), fill=(30, 60, 140), stroke=0)
        for i, (n, txt) in enumerate(((5, "FREE HEALTHCARE"), (6, "FREE COLLEGE"), (7, "FREE HORNETS TIX"))):
            if t >= T(n): text(d, (780, 1280 + i * 110), txt, F(FA, 42), fill=BK, stroke=0)
    elif k == 'crowd':
        for i, x in enumerate((220, 540, 860)): P(img, 'f%d' % i, x, 0.44, fb=1900, mouth='yell', arm_up=True)
        d = ImageDraw.Draw(img); label(d, "THE CROWD GOES WILD", WHITE, 880, 90)
    elif k == 'trail':
        yard(d, 820, 1650, 1.0); d = RK(img, 320, 0.6, mouth='smile', arm_up=True)
        label(d, ["EVERY CITY", "SPEECHES FROM THE FREE THROW LINE", "HANDSHAKES IN THE FRONT ROW", "YARD SIGNS"][sum(t >= T(i) for i in (10, 11, 12))], WHITE, 880, 66)
    elif k == 'staff':
        if t < T(14): d = P(img, 'bm', 540, 0.62, mouth='smug'); label(d, "MILLER: CAMPAIGN MANAGER", WHITE, 880, 76)
        elif t < T(15): d = P(img, 'kk', 540, 0.62, mouth='smile'); d.rounded_rectangle((720, 1250, 820, 1430), 12, fill=BK); label(d, "KNUEPPEL: SOCIAL MEDIA", WHITE, 880, 78)
        else: d.ellipse((380, 1150, 700, 1470), fill=(40, 170, 190), outline=BK, width=8); d.rectangle((430, 1470, 650, 1800), fill=HP, outline=BK, width=6); d.rectangle((460, 1290, 620, 1330), fill=BK); text(d, (540, 1600), "SECURITY", F(FA, 40), fill=WHITE, stroke=3); label(d, "THE MASCOT: SECURITY", WHITE, 880, 78)
    elif k == 'bus':
        x = 540 + math.sin(t) * 40; d.rounded_rectangle((x - 360, 1420, x + 360, 1720), 30, fill=(240, 240, 240), outline=BK, width=6); text(d, (x, 1600), "KALK FOR THE PEOPLE", F(FA, 44), fill=(30, 60, 140), stroke=0)
        for wx in (-240, 240): d.ellipse((x + wx - 60, 1680, x + wx + 60, 1800), fill=BK)
        tmp = img.copy(); P(tmp, 'rk', x, 0.5, fb=1700, mouth='laugh', arm_up=True); box = (int(x - 200), 950, int(x + 120), 1420); img.paste(tmp.crop(box), box[:2]); d = ImageDraw.Draw(img)
        d.rectangle((x - 140, 1400, x + 140, 1430), fill=(60, 60, 60)); label(d, "HEAD OUT THE SUNROOF", WHITE, 880, 84)
    elif k == 'rally':
        for i, x in enumerate((220, 860)): P(img, 'f%d' % i, x, 0.42, fb=1900, mouth='laugh', arm_up=True)
        d = RK(img, 540, 0.58, mouth='smile', arm_up=True); d.rounded_rectangle((640, 1200, 760, 1260), 20, fill=(230, 190, 120), outline=BK, width=4); label(d, "FREE SANDWICHES", WHITE, 880, 90)
    elif k == 'couch':
        d.rounded_rectangle((180, 1480, 900, 1700), 40, fill=(120, 60, 140), outline=BK, width=6); d.rounded_rectangle((180, 1380, 900, 1500), 40, fill=(140, 75, 160), outline=BK, width=6)
        d = RK(img, 540, 0.5, suit=True, fb=1700, mouth='smile'); label(d, "CONGRESS: COMFY COUCHES", WHITE, 880, 80)
    elif k == 'debate':
        podium(d, 300); podium(d, 800, txt='OTHER GUY'); d = RK(img, 300, 0.55, suit=True, fb=1350, mouth='yell', arm_up=True); d = P(img, 'oc', 800, 0.48, fb=1350, mouth='o', eyes='wide')
        for i in range(3): px = 650 + i * 120 + (t - T(19)) * 80; py = 1150 - i * 50; d.rectangle((px - 40, py - 30, px + 40, py + 30), fill=WHITE, outline=BK, width=3)
        burst(d, 540, 1050, 1.1, "REJECTED")
    elif k == 'elect':
        if t < T(21): label(d, "VOTERS LOVED HIM", WHITE, 880, 90); d = RK(img, 540, 0.62, suit=True, mouth='laugh')
        else: board(d, [("ELECTION NIGHT", WHITE), ("KALK WINS ALL 50 STATES", (120, 220, 255))], 1000)
    elif k == 'speech':
        d = RK(img, 540, 0.62, mouth='laugh', arm_up=True); podium(d, 540, 1720, txt='PRESIDENT'); label(d, "VICTORY SPEECH IN A HORNETS JERSEY", WHITE, 880, 60)
    elif k == 'wh':
        whitehouse(d, tall=True); d = RK(img, 820, 0.42, fb=1700, suit=True, mouth='smile'); label(d, "EVERY DOORWAY: 2 FEET TALLER", WHITE, 880, 72)
    elif k == 'eo':
        d = RK(img, 320, 0.58, suit=True, mouth='smug', arm_up=True); d.rounded_rectangle((560, 1150, 1000, 1650), 10, fill=(250, 245, 230), outline=BK, width=6); text(d, (780, 1220), "EXECUTIVE ORDER", F(FA, 40), fill=BK, stroke=0)
        text(d, (780, 1380), "HORNETS OPENER =", F(FA, 36), fill=BK, stroke=0); text(d, (780, 1460), "NATIONAL HOLIDAY", F(FA, 40), fill=(200, 30, 40), stroke=0)
    elif k == 'outro':
        d = RK(img, 540, 0.6, mouth='smug', arm_up=True); vote2(d, "BUILD A TALLER WHITE HOUSE?", "YES", "NO")
