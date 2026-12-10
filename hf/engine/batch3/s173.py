T = lambda i: SENT[i][0]
VP = (79, 38, 131); VG = (255, 198, 47); BK = (20, 20, 20); HKS = (238, 205, 182); JJS = (120, 80, 56); HON = (235, 165, 30)
CHARS['tj'] = player('87', HKS, VP, numcol=VG, stroke=WHITE, pants=WHITE, hair=(165, 112, 60), style='swoop', beard='full', big=True)
CHARS['jj'] = player('18', JJS, VP, numcol=VG, stroke=WHITE, pants=WHITE, hair=(18, 14, 10), style='short', beard='mustache')
CHARS['jjf'] = player('18', JJS, VP, numcol=VG, stroke=WHITE, pants=WHITE, hair=(18, 14, 10), style='short', beard='mustache', big=True)
CHARS['ol'] = player('', (90, 60, 42), VP, numcol=VG, stroke=WHITE, pants=WHITE, hair=(18, 14, 10), style='short', beard='full', big=True)
CHARS['ol2'] = player('', (230, 195, 170), VP, numcol=VG, stroke=WHITE, pants=WHITE, hair=(120, 85, 50), style='short', beard='full', big=True)
SCENES = [dict(k='intro', t=0.0, title='NIPPLE HONEY'), dict(k='lr', t=T(1), title='THE LOCKER ROOM'), dict(k='sniff', t=T(4), title='JUSTIN JEFFERSON'),
 dict(k='taste', t=T(5), title='THE TASTE TEST'), dict(k='cereal', t=T(12), title='BREAKFAST'), dict(k='tenders', t=T(18), title='PRACTICE'),
 dict(k='line', t=T(24), title='THE O-LINE'), dict(k='jar', t=T(26), title='THE JAR'), dict(k='game', t=T(28), title='GAME DAY'),
 dict(k='end', t=T(30), title='END OF THE SEASON'), dict(k='outro', t=T(31), title='YOU DECIDE')]
LR = lockerroom(VP); ST = stadium(VP, VG)
def KIT():
    im = grad((250, 235, 205), (240, 215, 175)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(170, 120, 80))
    d.rectangle((640, 900, 1000, 1560), fill=(120, 70, 40), outline=BK, width=6); d.ellipse((680, 1220, 710, 1250), fill=VG); return im
KT = KIT()
BG = {s['k']: (KT if s['k'] == 'cereal' else ST if s['k'] in ('tenders', 'game') else LR) for s in SCENES}
def TJ(img, x, sc=0.62, fb=None, bare=True, drip=0.0, t=0, bib=False, **kw):
    fb = FB if fb is None else fb
    d0 = ImageDraw.Draw(img); hx, hy, S = sp(x, fb, sc, 450, 200); HC = (168, 114, 62); HD = (128, 82, 42)
    top, bot, w = hy - 130 * S, hy + 420 * S, 250 * S
    d0.ellipse((hx - w, top, hx + w, hy + 260 * S), fill=HC)
    d0.rectangle((hx - w, hy + 60 * S, hx + w, bot), fill=HC)
    n = 9
    for i in range(n):
        cx = hx - w + 30 * S + i * (2 * w - 60 * S) / (n - 1); r = 42 * S
        d0.ellipse((cx - r, bot - r, cx + r, bot + r * 0.9), fill=HC)
        d0.arc((cx - r, bot - r * 0.4, cx + r, bot + r * 0.9), 20, 160, fill=HD, width=max(2, int(4 * S)))
    for side in (-1, 1):
        for k in range(3):
            x0 = hx + side * (w - 35 * S - k * 45 * S)
            pts = [(x0 + math.sin(q * 6 + k) * 10 * S, hy + 40 * S + q * (bot - hy - 70 * S)) for q in [j / 10 for j in range(11)]]
            d0.line(pts, fill=HD, width=max(2, int(5 * S)))
    d = P(img, 'tj', x, sc, fb=fb, **kw); pts = None
    if bare:
        pts = chest_skin(d, x, fb, sc, HKS, nips=True)
        for (nx, ny) in pts:
            S = sc * 1.25; L = (40 + 120 * drip) * S
            d.line((nx, ny, nx, ny + L), fill=HON, width=max(4, int(16 * S))); d.ellipse((nx - 12 * S, ny + L - 6 * S, nx + 12 * S, ny + L + 18 * S), fill=HON)
            for j in range(2): a = t * 5 + j * 3; d.line((nx + 30 * S, ny - 20 * S + j * 25 * S, nx + 45 * S, ny - 30 * S + j * 25 * S), fill=(255, 255, 230), width=3) if int(t * 3 + j) % 2 else None
    if bib:
        cx, cy, S = sp(x, fb, sc, 450, 700); d.rounded_rectangle((cx - 170 * S, cy - 160 * S, cx + 170 * S, cy + 170 * S), int(40 * S), fill=WHITE, outline=BK, width=4); text(d, (cx, cy), "BIB", F(FA, int(70 * S)), fill=VP, stroke=0)
    return d, pts
def drop(d, x, y, s=1.0): d.ellipse((x - 14 * s, y - 14 * s, x + 14 * s, y + 18 * s), fill=HON, outline=(180, 110, 10), width=2)
def bowl(d, x, y, s=1.0, full=0.0):
    d.chord((x - 110 * s, y - 70 * s, x + 110 * s, y + 90 * s), 0, 180, fill=(240, 240, 250), outline=BK, width=5)
    for i in range(7): d.ellipse((x - 80 * s + i * 25 * s, y - 8 * s, x - 60 * s + i * 25 * s, y + 12 * s), outline=(180, 120, 40), width=4)
    if full: d.ellipse((x - 90 * s, y - 6 * s, x + 90 * s, y + 14 * s), fill=HON)
def tender(d, x, y, s=1.0, dipped=False):
    d.rounded_rectangle((x - 22 * s, y - 70 * s, x + 22 * s, y + 70 * s), int(20 * s), fill=(205, 150, 70), outline=(140, 90, 30), width=3)
    if dipped: d.rounded_rectangle((x - 22 * s, y - 70 * s, x + 22 * s, y - 20 * s), int(20 * s), fill=HON)
def wing(d, x, y, s=1.0): d.ellipse((x - 40 * s, y - 24 * s, x + 40 * s, y + 24 * s), fill=(190, 60, 30), outline=BK, width=3); d.ellipse((x + 30 * s, y - 10 * s, x + 50 * s, y + 10 * s), fill=(245, 230, 210))
def jar(d, x, y):
    d.rounded_rectangle((x - 110, y - 150, x + 110, y + 150), 30, fill=HON, outline=BK, width=6); d.rectangle((x - 120, y - 190, x + 120, y - 140), fill=VP, outline=BK, width=5)
    d.rectangle((x - 90, y - 70, x + 90, y + 80), fill=WHITE, outline=BK, width=3); text(d, (x, y - 30), "TJ'S HONEY", F(FA, 30), fill=BK, stroke=0); text(d, (x, y + 30), "DO NOT TOUCH", F(FA, 26), fill=(200, 30, 40), stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, pts = TJ(img, 330, 0.6, drip=0.6 + 0.4 * math.sin(t * 2), t=t, mouth='o'); d = P(img, 'jj', 800, 0.56, mouth='laugh', arm_up=True); bowl(d, 880, 1450, 0.8, 1)
        label(d, "TJ HOCKENSON'S NIPPLE HONEY", WHITE, 880, 70)
    elif k == 'lr':
        bare = t >= T(2); dr = min(1, max(0, (t - T(3)) / 3)) if bare else 0
        d, pts = TJ(img, 540, 0.64, bare=bare, drip=dr, t=t, mouth='flat' if t < T(3) else 'o', eyes='wide' if t >= T(3) else None)
        label(d, ["A FREEZING COLD PRACTICE", "PADS OFF. GLISTENING.", "TWO GOLDEN DROPS"][sum(t >= T(i) for i in (2, 3))], WHITE, 880, 74)
    elif k == 'sniff':
        d, pts = TJ(img, 300, 0.58, drip=1, t=t, mouth='o'); d = P(img, 'jj', 800, 0.58, mouth='o')
        for i in range(3): yy = 1150 - ((t * 60 + i * 40) % 120); d.arc((660 + i * 30, yy, 720 + i * 30, yy + 60), 200, 340, fill=(255, 220, 120), width=6)
        if t > T(4) + 1.5: bubble(d, 760, 990, 520, 110, "BRO, WHY DO YOU SMELL\nLIKE A WAFFLE HOUSE?", 40)
    elif k == 'taste':
        d, pts = TJ(img, 300, 0.58, drip=1, t=t, mouth='o'); roll = t >= T(7)
        d = P(img, 'jj', 760, 0.6, mouth='laugh' if roll else 'o', eyes='closed' if roll and False else ('wide' if not roll else None))
        if roll:
            hx, hy, S = sp(760, FB, 0.6, 450, 300)
            for sx in (-1, 1): d.ellipse((hx + sx * 70 * S - 30 * S, hy - 20 * S, hx + sx * 70 * S + 30 * S, hy + 40 * S), fill=WHITE, outline=BK, width=3)
        if T(5) <= t < T(7): drop(d, 640, 1300, 1.4)
        lab = ["ONE FINGER", "HE TASTED IT", "EYES IN THE BACK OF HIS HEAD", "WARM", "SWEET", "A LITTLE SALTY", "PERFECT."][sum(t >= T(i) for i in (6, 7, 8, 9, 10, 11))]
        label(d, lab, WHITE if t < T(11) else VG, 880, 84)
    elif k == 'cereal':
        if t < T(13):
            d = P(img, 'jj', 400, 0.6, mouth='smile'); bowl(d, 560, 1450, 1.0); d.rectangle((520, 1180, 600, 1330), fill=(240, 200, 60), outline=BK, width=4); text(d, (560, 1255), "O's", F(FA, 34), fill=BK, stroke=0)
            label(d, "6 AM. CEREAL. NO MILK.", WHITE, 880, 80)
        else:
            d, pts = TJ(img, 440, 0.62, drip=1, t=t, mouth='flat'); d = P(img, 'jj', 860, 0.5, fb=1900, mouth='o', arm_up=True); bowl(d, 470, 1500, 1.1, t >= T(17))
            n = sum(t >= T(i) for i in (14, 15, 16))
            for i in range(n):
                for (nx, ny) in pts: drop(d, nx, ny + 60 + ((t * 300 + i * 70) % max(40, 1440 - ny - 60)), 1.2)
            label(d, ["HE HELD THE BOWL AND WAITED", "DRIP.", "DRIP.", "DRIP.", "BREAKFAST IS SERVED"][min(4, n + (1 if t >= T(17) else 0))], WHITE, 880, 84)
    elif k == 'tenders':
        if t < T(19): d, pts = TJ(img, 540, 0.62, drip=1, t=t, mouth='o', eyes='wide'); label(d, "THEN IT GOT WORSE", WHITE, 880, 84)
        else:
            d, pts = TJ(img, 330, 0.6, drip=1, t=t, mouth='flat'); d = P(img, 'jj', 800, 0.58, mouth='laugh' if t >= T(23) else 'smug', arm_up=True)
            dip = t >= T(23); tx = pts[1][0] + 40 if dip else 900; ty = pts[1][1] if dip else 1150; tender(d, tx, ty, 1.0, dipped=dip)
            label(d, ["CHICKEN TENDERS", "PLAIN.", "NO SAUCE.", "HE HAS HIS OWN SAUCE", "DUNKED AT THE SOURCE"][sum(t >= T(i) for i in (20, 21, 22, 23))], WHITE, 880, 78)
    elif k == 'line':
        bib = t >= T(25); d, pts = TJ(img, 220, 0.56, drip=1, t=t, bib=bib, mouth='o', eyes='wide')
        for i, (kk, x) in enumerate((('ol', 500), ('ol2', 730), ('ol', 960))): P(img, kk, x, 0.5, fb=1900, mouth='laugh'); d = ImageDraw.Draw(img); tender(d, x + 90, 1350, 0.8)
        label(d, "THE O-LINE LINES UP" if not bib else "HOCKENSON WEARS A BIB", WHITE, 880, 80)
    elif k == 'jar':
        jar(d, 760, 1320); d = P(img, 'jj', 330, 0.6, mouth='smug', arm_up=t >= T(27))
        label(d, "TJ'S HONEY. DO NOT TOUCH." if t < T(27) else "HE TOUCHED IT EVERY DAY", WHITE, 880, 74)
    elif k == 'game':
        if t < T(29): d = P(img, 'jj', 540, 0.62, mouth='yell', arm_up=True); burst(d, 540, 1100, 1.2, "TOUCHDOWN")
        else:
            d, pts = TJ(img, 330, 0.6, drip=1, t=t, mouth='o', eyes='wide'); d = P(img, 'jj', 780, 0.6, mouth='laugh', arm_up=True)
            if t > T(29) + 3: wing(d, pts[1][0] + 50, pts[1][1] + 10, 1.0)
            d.rounded_rectangle((60, 960, 300, 1030), 12, fill=(200, 30, 40)); text(d, (180, 995), "LIVE ON TV", F(FA, 40), fill=WHITE, stroke=0)
            label(d, "NO GRIDDY. HOT WING DIP.", WHITE, 880, 76)
    elif k == 'end':
        if t < T(30) + 4.5: d = P(img, 'jjf', 540, 0.66, mouth='laugh'); counter(d, "JEFFERSON: +15 POUNDS", VG, 900)
        else: d, pts = TJ(img, 540, 0.64, drip=1, t=t, mouth='flat'); label(d, "THE STICKIEST TIGHT END IN THE NFL", WHITE, 880, 64)
    elif k == 'outro':
        d, pts = TJ(img, 330, 0.58, drip=1, t=t, mouth='smug'); jar(d, 820, 1400); vote2(d, "SELL IT AT CONCESSIONS?", "YES", "NO")
