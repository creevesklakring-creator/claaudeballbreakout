T = lambda i: SENT[i][0]
JT = (0, 103, 120); JG = (215, 162, 42); JK = (16, 24, 32); SKT = (238, 205, 180); SKH = (100, 66, 46)
CHARS['tl'] = player('16', SKT, JT, numcol=WHITE, stroke=JG, pants=WHITE, hair=(170, 130, 80), style='swoop', beard='full', trim=JG)
CHARS['tls'] = coach(SKT, SKT, hair=(170, 130, 80), style='swoop', beard='full', pants=WHITE)
CHARS['trh'] = player('12', SKH, JT, numcol=WHITE, stroke=JG, pants=WHITE, hair=(25, 18, 12), trim=JG)
DREADS['trh'] = dict(len=300)
CHARS['lc'] = coach((235, 200, 175), JK, hair=(120, 90, 60), style='short', beard='stubble')
SCENES = [dict(k='intro', t=0.0, title='THE RITUAL'), dict(k='trip', t=T(1), title='THE ACCIDENT'), dict(k='won', t=T(4), title='THE RESULTS'),
 dict(k='mand', t=T(7), title='GAME DAY'), dict(k='walk', t=T(9), title='THE APPROACH'), dict(k='press', t=T(11), title='THE PRESS'),
 dict(k='chant', t=T(13), title='THE CHANT'), dict(k='fumble', t=T(16), title='THE RULE'), dict(k='hate', t=T(17), title='TRAVIS HATES IT'),
 dict(k='chili', t=T(19), title='THE CHILI DOG'), dict(k='london', t=T(21), title='LONDON'), dict(k='shield', t=T(23), title='NOW'), dict(k='outro', t=T(24), title='YOU DECIDE')]
_P0 = P
def P(img, key, x, sc, fb=None, **kw):
    fb2 = FB if fb is None else fb; d = _P0(img, key, x, sc, fb=fb2, **kw)
    if key in ('tl', 'tls'):
        ang = kw.get('angle', 0)
        if not ang:
            for s2 in (-1, 1):
                x0, y0, S = sp(x, fb2, sc, 450 + s2 * 175 - 35, 200); x1, y1, _ = sp(x, fb2, sc, 450 + s2 * 175 + 35, 560)
                d.rounded_rectangle((x0, y0, x1, y1), int(30 * S), fill=(170, 130, 80), outline=(120, 90, 50), width=max(2, int(4 * S)))
    return d
FIELD = stadium(JT, JG); LOCK = lockerroom((0, 85, 100))
def tunnel():
    im = grad((40, 40, 45), (20, 20, 24)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(60, 60, 65))
    d.ellipse((-200, 300, 1280, 1700), outline=(70, 70, 80), width=40); return im
TUN = tunnel()
BG = dict(intro=LOCK, trip=TUN, won=FIELD, mand=LOCK, walk=LOCK, press=LOCK, chant=LOCK, fumble=FIELD, hate=LOCK, chili=LOCK, london=grad((60, 70, 90), (30, 35, 50)), shield=LOCK, outro=FIELD)
def head(d, x, y, s=1.0, ang=0, shield=False):
    for i in range(7):
        a = math.radians(200 + i * 22 + ang); d.line((x, y, x + math.cos(a) * 150 * s, y + math.sin(a) * 150 * s + 60 * s), fill=(25, 18, 12), width=max(4, int(22 * s)))
    d.ellipse((x - 85 * s, y - 85 * s, x + 85 * s, y + 85 * s), fill=SKH, outline=(20, 20, 20), width=max(2, int(5 * s)))
    for k in (-1, 1): d.arc((x + k * 30 * s - 18 * s, y - 20 * s, x + k * 30 * s + 18 * s, y + 10 * s), 200, 340, fill=(20, 20, 20), width=max(2, int(6 * s)))
    d.ellipse((x - 18 * s, y + 25 * s, x + 18 * s, y + 50 * s), fill=(80, 20, 20))
    if shield: d.rounded_rectangle((x - 95 * s, y - 60 * s, x + 95 * s, y + 70 * s), int(30 * s), fill=(200, 230, 255), outline=(120, 150, 180), width=max(2, int(6 * s)))
def nips(d, cx, fb, sc, col=(200, 130, 120)):
    for s in (-1, 1): x, y, S = chestpt(cx, fb, sc, s); d.ellipse((x - 22 * S * 1.6, y - 22 * S * 1.6, x + 22 * S * 1.6, y + 22 * S * 1.6), fill=col)
def TL(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'tls', x, sc, fb=fb, **kw); nips(d, x, fb, sc); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = TL(img, 540, 0.72, mouth='smug', eyes='side_l'); side = -1 if int(t * 1.5) % 2 == 0 else 1; x, y, S = chestpt(540, FB, 0.72, side); head(d, x + side * 30, y + 20, 0.9, side * 20)
        d = P(img, 'trh', 900, 0.4, fb=1900, mouth='o', eyes='wide'); label(d, "LAWRENCE'S NIPPLE RITUAL", JG, 880, 74)
    elif k == 'trip':
        if t < T(2) + 2.5:
            d = P(img, 'tl', 700, 0.62, mouth='flat'); d = P(img, 'trh', 300 + (t - T(1)) * 80, 0.6, angle=-20 * min(1, (t - T(2)) / 1.0) if t >= T(2) else 0, mouth='o', eyes='wide')
            d.line((100, 1830, 980, 1820), fill=(20, 20, 20), width=10); label(d, "TRIPPED OVER A CABLE", WHITE, 880, 76)
        else:
            d = P(img, 'tl', 540, 0.72, mouth='o', eyes='wide'); x, y, S = chestpt(540, FB, 0.72, -1); head(d, x, y + 10, 0.9, 0)
            label(d, "*FACEPLANT*" if t < T(3) else "LEFT NIPPLE", JG, 880, 90)
    elif k == 'won':
        if t < T(5): board(d, [("JAGUARS WIN", (80, 230, 120)), ("BY 30", WHITE)], y0=900, w=700)
        else: board(d, [("FORGOT THE NIPPLE", (255, 200, 80)), ("JAGUARS LOSE", (255, 90, 90)), ("BY 20", WHITE)] if t >= T(6) else [("NEXT WEEK...", WHITE), ("FORGOT THE NIPPLE", (255, 200, 80))], y0=860, w=760)
        d = P(img, 'tl', 300, 0.5, fb=1900, mouth='laugh' if t < T(5) else 'o'); d = P(img, 'trh', 780, 0.5, fb=1900, mouth='laugh' if t < T(5) else 'o')
    elif k == 'mand':
        if t < T(8): d = P(img, 'tl', 540, 0.68, mouth='flat'); label(d, "NOW IT'S MANDATORY", (255, 90, 90), 880, 84)
        else:
            d = TL(img, 540, 0.68, mouth='flat', eyes='side_l'); counter(d, "T-MINUS 90 MIN TO KICKOFF", JG, 880, 720)
    elif k == 'walk':
        if t < T(10):
            d = TL(img, 760, 0.62, mouth='flat'); d = P(img, 'trh', 200 + (t - T(9)) * 60, 0.6, mouth='flat', eyes='sleep'); label(d, "TRAVIS WALKS UP SLOWLY", WHITE, 880, 76)
        else:
            d = P(img, 'lc', 540, 0.66, mouth='flat', arm_up=True); x, y, S = sp(540, FB, 0.66, 680, 200); d.ellipse((x - 60, y - 60, x + 60, y + 60), fill=(220, 220, 225), outline=(20, 20, 20), width=6)
            d.line((x, y, x + 40 * math.sin(t * 6), y - 40 * math.cos(t * 6)), fill=(20, 20, 20), width=6); label(d, "LIAM COEN: STOPWATCH", WHITE, 880, 76)
    elif k == 'press':
        side = -1 if t < T(12) else 1; d = TL(img, 540, 1.2, fb=FB + 480, mouth='flat', eyes='side_l'); x, y, S = chestpt(540, FB + 480, 1.2, side); head(d, x, y + 20, 1.2, side * 20)
        counter(d, ("LEFT: " if side < 0 else "RIGHT: ") + str(max(0, 3 - int((t - (T(11) if side < 0 else T(12))) * 1.8))), JG, 740, 700)
    elif k == 'chant':
        for i in range(5): d = P(img, ['tl', 'trh', 'lc', 'tl', 'trh'][i], 120 + i * 210, 0.38, fb=1850, mouth='yell', arm_up=int(t * 3 + i) % 2 == 0)
        text(d, (540, 1150), step(t, [(T(13), "LEFT."), (T(14), "RIGHT."), (T(15), "WIN.")]), F(FL, 140), fill=JG, stroke=12)
    elif k == 'fumble':
        d = P(img, 'tl', 540, 0.62, mouth='o', eyes='wide'); ball(img, 700 + (t * 300) % 200, 1700 - abs(math.sin(t * 6)) * 200, 0.9); d = ImageDraw.Draw(img)
        label(d, "SKIP ONE SIDE = FUMBLE", (255, 90, 90), 880, 80)
    elif k == 'hate':
        d = TL(img, 540, 1.2, fb=FB + 480, mouth='flat', eyes='side_l'); x, y, S = chestpt(540, FB + 480, 1.2, -1); head(d, x, y + 20, 1.2)
        for i in range(10): sx = 300 + (i * 61) % 500; sy = 1250 + (i * 97 + t * 200) % 400; d.ellipse((sx - 8, sy - 12, sx + 8, sy + 12), fill=(140, 200, 255))
        if t >= T(18) + 1.5:
            for i in range(6): d.line((x - 60 + i * 20, y - 140, x - 70 + i * 22, y + 30), fill=(170, 130, 80), width=6)
        label(d, "SWEATY CHEST" if t < T(18) + 1.5 else "HAIR STUCK TO HIS FOREHEAD", WHITE, 900, 70)
    elif k == 'chili':
        d = TL(img, 540, 1.2, fb=FB + 480, mouth='smile', eyes='normal'); x, y, S = chestpt(540, FB + 480, 1.2, -1)
        d.ellipse((x - 50, y - 30, x + 50, y + 40), fill=(150, 60, 30)); d.rounded_rectangle((760, 1250, 980, 1330), 30, fill=(230, 180, 100), outline=(120, 80, 40), width=5); d.ellipse((780, 1260, 960, 1320), fill=(160, 60, 30))
        if t >= T(20): head(d, x, y + 20, 1.2); label(d, "THEY DID IT ANYWAY", (255, 90, 90), 900, 80)
        else: label(d, "CHILI RIGHT WHERE THE FACE GOES", (200, 90, 40), 900, 64)
    elif k == 'london':
        if t < T(22):
            d = P(img, 'trh', 540, 0.66, mouth='o', eyes='sleep', arm_up=True); x, y, S = mouthpt(540, FB, 0.66)
            d.rounded_rectangle((x - 110, y - 160, x + 110, y + 40), 20, fill=(30, 30, 35)); d.rectangle((x - 95, y - 145, x + 95, y + 25), fill=(238, 205, 180))
            for k2 in (-1, 1): d.ellipse((x + k2 * 45 - 14, y - 60, x + k2 * 45 + 14, y - 32), fill=(200, 130, 120))
            label(d, "PRESSING THE IPAD INTO HIS FACE", WHITE, 880, 64)
        else: board(d, [("LONDON", WHITE), ("JAGUARS WIN", (80, 230, 120))], y0=900, w=600); d = P(img, 'trh', 540, 0.5, fb=1900, mouth='flat')
    elif k == 'shield':
        d = P(img, 'trh', 540, 1.2, fb=FB + 480, mouth='flat', eyes='side_l'); x, y, S = sp(540, FB + 480, 1.2, 450, 300)
        d.rounded_rectangle((x - 180, y - 120, x + 180, y + 140), 50, fill=(200, 230, 255), outline=(120, 150, 180), width=8); label(d, "FACE SHIELD. JUST FOR THE RITUAL.", WHITE, 900, 60)
    elif k == 'outro':
        d = P(img, 'tl', 300, 0.52, mouth='smug'); d = P(img, 'trh', 760, 0.52, mouth='flat', eyes='side_l'); vote(d, "EVER RISK SKIPPING THE PRESS?")
