T = lambda i: SENT[i][0]
PG = (24, 48, 40); PY = (255, 184, 28); BK = (20, 20, 20); JLS = (192, 142, 106)
CHARS['jl'] = player('10', (192, 142, 106), PG, numcol=WHITE, stroke=PY, pants=PY, hair=(28, 20, 14), style='short', trim=PY)
CHARS['bb'] = coach((232, 200, 180), (40, 45, 60), hair=(205, 205, 210), style='short', pants=(40, 45, 60))
CHARS['bbj'] = player('10', (232, 200, 180), PG, numcol=WHITE, stroke=PY, pants=(40, 45, 60), hair=(205, 205, 210), style='short', trim=PY)
CHARS['ml'] = coach((240, 205, 185), PG, hair=(110, 80, 55), style='short', pants=(40, 40, 45))
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='BEST FRIENDS'), dict(k='call', t=T(1), title='THE PHONE CALL'), dict(k='bff', t=T(7), title='BEST FRIENDS'),
 dict(k='stands', t=T(10), title='LAMBEAU FIELD'), dict(k='love', t=T(12), title='JORDAN LOVE'), dict(k='ml', t=T(14), title='MATT LAFLEUR'),
 dict(k='point', t=T(16), title='EVERY TOUCHDOWN'), dict(k='shake', t=T(18), title='THE HANDSHAKE'), dict(k='mvp', t=T(22), title='MVP'),
 dict(k='solo', t=T(25), title='BIBI'), dict(k='outro', t=T(26), title='YOU DECIDE')]
FLD = stadium(PG, PY)
def home(c):
    im = grad(c, tuple(max(0, x - 40) for x in c)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(110, 85, 65)); return im
BG = {s['k']: (home((60, 80, 110)) if s['k'] == 'call' else FLD) for s in SCENES}
def phone(d, x, y, s=1.0): d.rounded_rectangle((x - 30 * s, y - 55 * s, x + 30 * s, y + 55 * s), int(10 * s), fill=BK, outline=(90, 90, 100), width=3)
def heart(d, x, y, s=1.0, col=(230, 40, 60)):
    d.ellipse((x - 40 * s, y - 30 * s, x, y + 10 * s), fill=col); d.ellipse((x, y - 30 * s, x + 40 * s, y + 10 * s), fill=col); d.polygon([(x - 38 * s, y), (x + 38 * s, y), (x, y + 45 * s)], fill=col)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jl', 320, 0.58, mouth='laugh', arm_up=True); P(img, 'bb', 770, 0.58, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img); heart(d, 545, 1250, 1.3); label(d, "JORDAN LOVE. BIBI.", WHITE, 880, 90)
    elif k == 'call':
        d.line((540, 960, 540, 1880), fill=BK, width=10)
        d = P(img, 'jl', 270, 0.56, fb=1880, mouth='smile' if t >= T(3) else 'o'); P(img, 'bb', 810, 0.56, fb=1880, mouth='smile'); d = ImageDraw.Draw(img); phone(d, 370, 1560); phone(d, 710, 1560)
        lab = "WRONG NUMBER" if t < T(3) else ("3 HOURS" if t < T(4) else ["FOOTBALL", "CHEESE", "NOTHING"][min(2, sum(t >= T(i) for i in (5, 6)))])
        label(d, lab, WHITE, 880, 100)
    elif k == 'bff':
        d = P(img, 'jl', 320, 0.58, mouth='laugh'); P(img, 'bb', 770, 0.58, mouth='laugh'); d = ImageDraw.Draw(img)
        if t < T(8): label(d, "BEST FRIENDS", PY, 880, 110)
        elif t < T(9): bubble(d, 770, 1000, 400, 110, "GOOD LUCK!", 56); phone(d, 880, 1560)
        else: phone(d, 430, 1560); heart(d, 320, 1040, 1.0); label(d, "HEART EMOJI", WHITE, 880, 96)
    elif k == 'stands':
        d.rectangle((0, 1280, W, 1340), fill=(60, 60, 70))
        for i, x in enumerate((150, 380, 700, 930)): P(img, 'f%d' % i, x, 0.42, fb=1880, mouth='smile')
        d = P(img, 'bbj', 540, 0.5, fb=1860, mouth='laugh', arm_up=True); cheesehead(d, 540, 1860, 0.5)
        label(d, "BIBI FLIES TO GREEN BAY" if t < T(11) else "CHEESEHEAD. LOVE JERSEY.", WHITE, 880, 80)
    elif k == 'love':
        d = P(img, 'jl', 540, 0.64, mouth='smile'); tears(d, 540, FB, 0.64, t)
        label(d, "HE ALMOST CRIES" if t < T(13) else "PLAYING FOR HIS BEST FRIEND", WHITE, 880, 76)
    elif k == 'ml':
        d = P(img, 'ml', 320, 0.58, mouth='o'); P(img, 'jl', 760, 0.58, mouth='laugh'); d = ImageDraw.Draw(img)
        if t < T(15): bubble(d, 320, 1000, 480, 110, "WHO'S THE CHEESEHEAD?", 42)
        else: bubble(d, 760, 1000, 480, 110, "MY BEST FRIEND.", 52)
    elif k == 'point':
        d = P(img, 'jl', 300, 0.56, mouth='laugh', arm_up=True); P(img, 'bbj', 790, 0.5, fb=1860, mouth='laugh', arm_up=t >= T(17)); d = ImageDraw.Draw(img); cheesehead(d, 790, 1860, 0.5)
        d.line((420, 1150, 660, 1150), fill=WHITE, width=10); d.polygon([(660, 1130), (700, 1150), (660, 1170)], fill=WHITE); label(d, "POINT. POINT BACK.", WHITE, 880, 90)
    elif k == 'shake':
        stp = min(7, 1 + int((t - T(18)) / 0.9)); x0 = 360 + (40 if t >= T(20) else 0)
        d = P(img, 'jl', x0, 0.58, mouth='laugh', arm_up=stp % 2 == 0); P(img, 'bb', 1080 - x0, 0.58, mouth='laugh', arm_up=stp % 2 == 1); d = ImageDraw.Draw(img)
        if t < T(21): counter(d, f"HANDSHAKE PART {stp} OF 7", PY, 1000)
        else:
            label(d, "THE WHOLE CROWD LEARNS IT", WHITE, 880, 74)
    elif k == 'mvp':
        if t < T(23): board(d, [("END OF THE SEASON", WHITE), ("...", PY)], 960)
        else:
            d.rounded_rectangle((300, 1640, 780, 1880), 16, fill=(60, 40, 30)); d = P(img, 'jl', 540, 0.6, fb=1700, mouth='laugh', arm_up=True)
            d.rectangle((700, 1400, 760, 1500), fill=PY, outline=BK, width=4); d.ellipse((670, 1350, 790, 1420), fill=PY, outline=BK, width=4)
            if t < T(24): stamp(img, "MVP", 540, 1300, T(23), t, color=PY, size=140); d = ImageDraw.Draw(img)
            else: bubble(d, 380, 980, 440, 110, "FOR MY BEST FRIEND", 40)
    elif k == 'solo':
        for i, x in enumerate((180, 900)): P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='o')
        d = P(img, 'bbj', 540, 0.56, mouth='laugh', arm_up=int(t * 3) % 2 == 0); cheesehead(d, 540, FB, 0.56); label(d, "THE HANDSHAKE. SOLO.", WHITE, 880, 84)
    elif k == 'outro':
        d = P(img, 'jl', 320, 0.56, mouth='smile'); P(img, 'bb', 770, 0.56, mouth='smile'); d = ImageDraw.Draw(img); vote2(d, "BEST FRIEND NEXT SEASON?", "STILL BIBI", "SOMEONE NEW")
