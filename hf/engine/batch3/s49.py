T = lambda i: SENT[i][0]
NV = (0, 34, 68); RD = (198, 12, 48)
CHARS['ec'] = player('86', (236, 200, 172), NV, numcol=WHITE, stroke=RD, hair=(100, 70, 40), style='swoop', trim=RD)
CHARS['dm'] = player('10', (236, 202, 176), NV, numcol=WHITE, stroke=RD, hair=(120, 80, 45), style='swoop', trim=RD)
CHARS['lb'] = player('54', (200, 160, 125), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130), big=True)
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
CHARS['coach'] = coach((230, 195, 170), NV, hair=(80, 60, 40))
SCENES = [dict(k='intro', t=0.0, title='NIPPLE STIFF-ARM'), dict(k='ec', t=T(1), title='THE RECEIVER'), dict(k='nips', t=T(7), title='THE NIPPLES'),
 dict(k='camp', t=T(11), title='TRAINING CAMP'), dict(k='game', t=T(16), title='HIS WHOLE GAME'), dict(k='coach', t=T(19), title='THE COACHES'),
 dict(k='armor', t=T(22), title='THE DEFENSE ADAPTS'), dict(k='flag', t=T(26), title='THE PLAYOFFS'), dict(k='bench', t=T(30), title='THE BENCH'), dict(k='outro', t=T(32), title='YOU DECIDE')]
FIELD = stadium(NV, RD)
BG = dict(intro=FIELD, ec=FIELD, nips=FIELD, camp=FIELD, game=FIELD, coach=FIELD, armor=FIELD, flag=FIELD, bench=FIELD, outro=FIELD)
def nips(d, cx, fb, sc, t, big=1.0):
    x, y, S = sp(cx, fb, sc, 450, 700)
    for s in (-1, 1):
        nx = x + s * 80 * S
        d.ellipse((nx - 34 * S, y - 34 * S, nx + 34 * S, y + 34 * S), fill=(236, 200, 172), outline=(20, 20, 20), width=max(2, int(4 * S)))
        r = 20 * S * big; d.ellipse((nx - r, y - r, nx + r, y + r), fill=(150, 155, 165), outline=(60, 60, 70), width=max(2, int(4 * S)))
        d.ellipse((nx - r * 0.5, y - r * 0.6, nx - r * 0.1, y - r * 0.2), fill=WHITE)
def armor(d, cx, fb, sc, kind):
    x, y, S = sp(cx, fb, sc, 450, 330)
    if kind >= 1: d.chord((x - 230 * S, y - 230 * S, x + 230 * S, y + 120 * S), 180, 360, fill=(30, 30, 35), outline=(10, 10, 10), width=5)
    if kind >= 2:
        x2, y2, _ = sp(cx, fb, sc, 450, 760); d.rectangle((x2 - 170 * S, y2 - 160 * S, x2 + 170 * S, y2 + 160 * S), fill=(170, 175, 185), outline=(80, 80, 90), width=6)
    if kind == 0:
        x2, y2, _ = sp(cx, fb, sc, 450, 700); d.rounded_rectangle((x2 - 190 * S, y2 - 100 * S, x2 + 190 * S, y2 + 100 * S), int(30 * S), fill=(240, 240, 245), outline=(80, 80, 90), width=6)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'lb', 820 + ((t * 300) % 150), 0.55, angle=-40, mouth='o', eyes='wide'); d = P(img, 'ec', 360, mouth='smug'); nips(d, 360, FB, 0.62, t)
        text(d, (640, 1300), "CLANK!", F(FL, 70), fill=(255, 220, 0), stroke=8); label(d, "NIPPLE STIFF-ARM", WHITE, 960, 84)
    elif k == 'ec':
        d = P(img, 'ec', 760, mouth='smug'); card(d, t, [(T(1), "EFTON CHISM"), (T(2), "PATRIOTS WR"), (T(3), "#86"), (T(4), "UNDRAFTED"), (T(5), "5'10\""), (T(6), "SCRAPPY")], size=42, gap=68)
    elif k == 'nips':
        d = P(img, 'ec', 540, 1.1, fb=FB + 400, mouth='smug', eyes='side_l'); nips(d, 540, FB + 400, 1.1, t, big=1.3 if t >= T(8) else 1.0)
        if t >= T(9) and t < T(10): rip(d, 400, 1700, t); rip(d, 680, 1700, t)
        label(d, step(t, [(T(7), "HARDEST IN HISTORY"), (T(8), "MARBLES ON A BRICK WALL"), (T(9), "*RIP*"), (T(10), "2 HOLES: CUT")]), WHITE, 830, 72)
    elif k == 'camp':
        if t < T(14):
            x = 900 - min(1, (t - T(12)) / 1.5) * 380 if t >= T(12) else 900
            d = P(img, 'lb', x, 0.55, mouth='yell', eyes='angry'); d = P(img, 'ec', 300, mouth='flat' if t < T(13) else 'smug'); nips(d, 300, FB, 0.62, t, big=1.0 if t < T(13) else 1.4)
            label(d, "LINEBACKER INCOMING" if t < T(13) else "*CHEST PUFF*", WHITE, 980, 76)
        else:
            fly = min(1, (t - T(14)) / 1.2) if t >= T(15) else 0
            d = P(img, 'lb', 560 + fly * 450, 0.55, fb=FB - fly * 300, angle=-60 * fly, mouth='o', eyes='wide'); d = P(img, 'ec', 300, mouth='smug'); nips(d, 300, FB, 0.62, t, 1.4)
            if t < T(15): text(d, (460, 1250), "CLANK", F(FL, 100), fill=(255, 220, 0), stroke=9)
            else: label(d, "10 YARDS BACKWARD", WHITE, 980, 76)
    elif k == 'game':
        for i in range(3):
            ph = ((t * 0.8 + i / 3) % 1); d = P(img, 'lb', 700 + ph * 500, 0.45, fb=FB - 80 - ph * 400, angle=-50 - ph * 100, mouth='o', eyes='wide')
        d = P(img, 'ec', 360, 0.62, mouth='laugh', arm_up=True); nips(d, 360, FB, 0.62, t, 1.4)
        x, y, S = sp(360, FB, 0.62, 600, 290); ball(img, x + 20, y - 130, 1.1, -30); d = ImageDraw.Draw(img)
        label(d, "BUMPER CARS" if t >= T(18) else "LEAD WITH THE CHEST", WHITE, 980, 80)
    elif k == 'coach':
        if t < T(20):
            d = P(img, 'dm', 300, 0.6, mouth='smug', arm_up=True); ball(img, 600 + (t - T(19)) * 200, 1100, 1.0, -20); d = ImageDraw.Draw(img); d = P(img, 'ec', 820, 0.55, mouth='laugh'); nips(d, 820, FB, 0.55, t, 1.3)
            label(d, "EVERY PLAY: CHISM", WHITE, 980, 76)
        else:
            d = P(img, 'coach', 540, 0.62, mouth='yell', headset=True); bubble(d, 540, 980, 600, 120, "DO YOUR JOB." if t < T(21) else "POINT THE NIPPLES!", 52)
    elif k == 'armor':
        kind = step(t, [(T(22), 0), (T(23), 1), (T(24), 2), (T(25), 3)])
        if kind < 3: d = P(img, 'lb', 540, 0.66, mouth='smug'); armor(d, 540, FB, 0.66, kind)
        else:
            d = P(img, 'lb', 760, 0.55, angle=-50, mouth='o', eyes='wide'); armor(d, 760, FB, 0.55, 2); d = P(img, 'ec', 300, mouth='smug'); nips(d, 300, FB, 0.62, t, 1.4)
        label(d, ["HOCKEY PADS", "MOTORCYCLE HELMETS", "MEDIEVAL ARMOR", "STILL BOUNCING"][kind], WHITE, 980, 76)
    elif k == 'flag':
        d = P(img, 'ref', 300, 0.6, mouth='yell', eyes='angry', arm_up=True); d = P(img, 'ec', 780, 0.58, mouth='o', eyes='wide'); nips(d, 780, FB, 0.58, t, 1.3)
        flag(d, 500, 900, t)
        lab = step(t, [(T(26), "FLAG"), (T(27), "UNNECESSARY NIPPLE"), (T(28), "NOT IN THE RULEBOOK"), (T(29), "INVENTED ON THE SPOT")])
        board(d, [(lab, (255, 220, 0))], y0=1080, w=900)
    elif k == 'bench':
        if t < T(31):
            bench(d); d = P(img, 'ec', 540, mouth='flat', eyes='sleep'); x, y, S = sp(540, FB, 0.62, 450, 700)
            for s in (-1, 1): d.rounded_rectangle((x + s * 80 * S - 50, y - 40, x + s * 80 * S + 50, y + 40), 14, fill=(200, 230, 255), outline=(100, 140, 180), width=4)
            label(d, "ICE PACKS: 2", (120, 190, 250), 980, 84)
        else:
            d = P(img, 'ref', 800, 0.55, angle=-50, mouth='o', eyes='wide'); d = P(img, 'ec', 340, mouth='laugh'); nips(d, 340, FB, 0.62, t, 1.4)
            text(d, (600, 1250), "CLANK", F(FL, 80), fill=(255, 220, 0), stroke=8); label(d, "STIFF-ARMED THE REF", WHITE, 980, 72)
    elif k == 'outro':
        d = P(img, 'ec', 540, 0.5, fb=FB + 60, mouth='smug'); nips(d, 540, FB + 60, 0.5, t, 1.3); vote(d, "DIAMOND NIPPLES TO BE UNSTOPPABLE?")
