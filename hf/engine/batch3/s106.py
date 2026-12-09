T = lambda i: SENT[i][0]
PG = (24, 48, 40); PY = (255, 184, 28)
CHARS['mb'] = player('74', (85, 55, 40), PG, numcol=WHITE, stroke=PY, pants=PY, hair=(20, 15, 10), style='short', beard='full', big=True, trim=PY)
CHARS['mbh'] = coach((85, 55, 40), (90, 90, 95), hair=(20, 15, 10), style='short', beard='full', pants=(50, 50, 60))
CHARS['jc'] = coach((245, 222, 205), (240, 150, 190), hair=(70, 45, 30), style='swoop', pants=(40, 40, 50))
CHARS['fed'] = civ((235, 200, 175), hair=(60, 45, 30), style='short', outfit='suit')
CHARS['fed2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='suit')
CHARS['dee'] = player('91', (150, 100, 70), WHITE, numcol=(30, 30, 120), stroke=(30, 30, 120), pants=(30, 30, 120), big=True, beard='stubble', trim=(30, 30, 120))
SCENES = [dict(k='intro', t=0.0, title='THE STOCK TIP'), dict(k='dm', t=T(1), title='THE DM'), dict(k='tue', t=T(7), title='TUESDAY'),
 dict(k='hook', t=T(8), title='HOOKED'), dict(k='snap', t=T(10), title='THE SNAP'), dict(k='feds', t=T(12), title='THE FEDS'),
 dict(k='take', t=T(15), title='CONFISCATED'), dict(k='trunk', t=T(16), title='NOW'), dict(k='end', t=T(17), title='THE END'), dict(k='outro', t=T(18), title='YOU DECIDE')]
FIELD = stadium(PG, PY); LOCK = lockerroom((20, 50, 40))
def lot():
    im = grad((150, 170, 200), (200, 210, 225)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(80, 80, 85))
    for x in range(60, 1080, 260): d.rectangle((x, 1500, x + 10, 1900), fill=(240, 240, 240))
    return im
LOT = lot(); STUDIO = grad((250, 200, 220), (230, 160, 200))
BG = dict(intro=LOCK, dm=LOCK, tue=STUDIO, hook=FIELD, snap=FIELD, feds=FIELD, take=FIELD, trunk=LOT, end=LOT, outro=FIELD)
def phone(d, x, y, s=1.0):
    d.rounded_rectangle((x - 40 * s, y - 70 * s, x + 40 * s, y + 70 * s), int(12 * s), fill=(25, 25, 30), outline=(20, 20, 20), width=3); d.rectangle((x - 32 * s, y - 58 * s, x + 32 * s, y + 58 * s), fill=(120, 200, 150))
def palette(d, x, y, s=1.0):
    d.rounded_rectangle((x - 110 * s, y - 60 * s, x + 110 * s, y + 60 * s), int(12 * s), fill=(30, 30, 35), outline=(20, 20, 20), width=4)
    cols = [(240, 120, 180), (180, 90, 220), (250, 200, 80), (90, 200, 220), (240, 90, 90), (250, 170, 120)]
    for i, c in enumerate(cols): d.ellipse((x - 95 * s + (i % 3) * 68 * s, y - 45 * s + (i // 3) * 50 * s, x - 50 * s + (i % 3) * 68 * s, y - 5 * s + (i // 3) * 50 * s), fill=c)
def chart(d, x0, y0, w, h, p):
    d.rectangle((x0, y0, x0 + w, y0 + h), fill=(20, 25, 30), outline=(80, 80, 90), width=6)
    pts = [(x0 + 30 + i * (w - 60) / 10, y0 + h - 40 - (math.sin(i) * 20 + (i ** 3 / 1000) * (h - 100) * p)) for i in range(11)]
    d.line(pts, fill=(80, 230, 120), width=10)
def mup(d, key, x, fb, sc):
    hx, hy, S = sp(x, fb, sc, 680, 200); phone(d, hx, hy - 20, S * 1.4); return hx, hy
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'mb', 320, 0.66, mouth='yell', eyes='wide', arm_up=True); mup(d, 'mb', 320, FB, 0.66); d = P(img, 'jc', 820, 0.58, mouth='smile', eyes='side_l', arm_up=True)
        x, y, S = sp(820, FB, 0.58, 680, 200); palette(d, x, y - 40, 0.8); label(d, "STOCK TIPS FROM JAMES CHARLES", (240, 150, 190), 880, 70)
    elif k == 'dm':
        d = P(img, 'mb', 300, 0.62, mouth='o' if t < T(6) else 'smile', eyes='wide', arm_up=True); mup(d, 'mb', 300, FB, 0.62)
        if t < T(5): bubble(d, 640, 960, 820, 220, step(t, [(T(1), "PACKERS LOCKER ROOM"), (T(2), "NEW DM..."), (T(3), "\"HI SISTERS!\""), (T(4), "\"BUY SEPHORA STOCK BEFORE TUESDAY.\"")]), 48)
        else: label(d, "NEVER BOUGHT A STOCK" if t < T(6) else "WHOLE PAYCHECK: ALL IN", PY, 880, 80)
    elif k == 'tue':
        d = P(img, 'jc', 300, 0.62, mouth='smile', arm_up=True); x, y, S = sp(300, FB, 0.62, 680, 200); palette(d, x, y - 40, 1.0)
        chart(d, 560, 1100, 460, 380, min(1, (t - T(7)) / 3)); counter(d, "SEPHORA STOCK: +400%", (80, 230, 120), 860, 760)
    elif k == 'hook':
        d = P(img, 'mb', 540, 0.7, mouth='smug', arm_up=True); mup(d, 'mb', 540, FB, 0.7)
        if t >= T(9): board(d, [("6'7\"  357 LBS", WHITE), ("CHECKING STOCKS IN THE HUDDLE", PY)], y0=820, w=880)
        else: label(d, "BIG TICKET IS HOOKED", PY, 880, 84)
    elif k == 'snap':
        d = P(img, 'mb', 330, 0.62, mouth='yell', eyes='wide', arm_up=True); mup(d, 'mb', 330, FB, 0.62)
        if t < T(11):
            dx = ((t - T(10)) * 400) % 1200; P(img, 'dee', 1100 - dx, 0.56, mouth='yell', eyes='angry'); d = ImageDraw.Draw(img)
            bubble(d, 330, 960, 640, 150, "\"SELL, SELL, SELL!\"", 56)
        else: counter(d, "QB SACKED: 11 TIMES", (230, 70, 70), 860, 760)
    elif k == 'feds':
        ph = min(1, (t - T(12)) / 2)
        if t < T(13): d = P(img, 'fed', 1100 - ph * 300, 0.56, mouth='flat', eyes='angry'); d = P(img, 'fed2', 1250 - ph * 300, 0.56, mouth='flat', eyes='angry'); d = P(img, 'mb', 330, 0.64, mouth='o', eyes='wide'); label(d, "THE FEDS SHOW UP AT LAMBEAU", WHITE, 880, 72)
        else:
            q = min(1, (t - T(13)) / 1.0); P(img, 'fed', 780 + q * 200, 0.56, angle=-q * 70, mouth='o', eyes='wide'); P(img, 'fed2', 900 + q * 250, 0.56, angle=-q * 80, mouth='o', eyes='wide')
            d = P(img, 'mb', 400, 0.66, mouth='yell', eyes='angry', arm_up=True)
            label(d, "HE TRIED TO BLOCK THEM" if t < T(14) else "FIRST CLEAN BLOCK ALL SEASON", PY, 880, 76)
    elif k == 'take':
        d = P(img, 'mb', 300, 0.62, mouth='o', eyes='sleep'); tears(d, 300, FB, 0.62, t)
        d = P(img, 'fed', 790, 0.6, mouth='flat', arm_up=True); x, y, S = sp(790, FB, 0.6, 680, 200); phone(d, x - 60, y - 40, 1.1); palette(d, x + 60, y - 60, 0.6)
        label(d, "THE PHONE. THE MONEY. THE PALETTE.", WHITE, 880, 66)
    elif k == 'trunk':
        d.rounded_rectangle((520, 1350, 1060, 1720), 40, fill=(70, 90, 130), outline=(20, 20, 20), width=6); d.rectangle((560, 1300, 1020, 1380), fill=(50, 60, 90), outline=(20, 20, 20), width=5)
        for i in range(8): x = 590 + i * 55; d.line((x, 1500, x, 1420), fill=(150, 100, 60), width=10); d.ellipse((x - 14, 1395, x + 14, 1430), fill=[(240, 120, 180), (30, 30, 30)][i % 2])
        for wx in (620, 960): d.ellipse((wx - 60, 1660, wx + 60, 1780), fill=(25, 25, 25))
        d = P(img, 'mbh', 290, 0.62, mouth='smile', arm_up=True); x, y, S = sp(290, FB, 0.62, 680, 200); d.line((x, y + 20, x, y - 90), fill=(150, 100, 60), width=12); d.ellipse((x - 18, y - 125, x + 18, y - 85), fill=(240, 120, 180))
        label(d, "SELLING BRUSHES OUT OF HIS TRUNK", WHITE, 880, 70)
    elif k == 'end':
        d = P(img, 'mbh', 540, 0.66, mouth='flat', eyes='sleep'); board(d, [("4 TEAMS IN 7 YEARS", WHITE), ("ENDED BY A STOCK TIP", (240, 150, 190))], y0=820, w=760)
    elif k == 'outro':
        d = P(img, 'mb', 300, 0.55, mouth='smug', arm_up=True); mup(d, 'mb', 300, FB, 0.55); d = P(img, 'jc', 800, 0.52, mouth='smile'); vote(d, "TAKE A STOCK TIP FROM JAMES CHARLES?")
