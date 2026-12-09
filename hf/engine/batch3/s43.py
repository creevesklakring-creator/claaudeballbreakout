T = lambda i: SENT[i][0]
TR = (213, 10, 10); PW = (52, 48, 43)
CHARS['co'] = player('88', (236, 200, 170), TR, numcol=WHITE, stroke=(255, 120, 40), hair=(140, 100, 60), style='short', beard='full', big=True, pants=(150, 140, 125), trim=PW)
CHARS['lb'] = player('54', (180, 135, 100), (235, 235, 235), numcol=(60, 60, 70), stroke=(60, 60, 70), pants=(120, 120, 130), big=True)
CHARS['barb'] = civ((225, 185, 155), hair=(30, 20, 15), style='swoop', beard='mustache')
CHARS['agent'] = civ((220, 180, 150), hair=(40, 30, 20), style='swoop', outfit='suit')
SCENES = [dict(k='intro', t=0.0, title='MEET TODD'), dict(k='co', t=T(1), title='THE TIGHT END'), dict(k='wake', t=T(6), title='ONE MORNING'),
 dict(k='todd', t=T(12), title='TODD'), dict(k='catch', t=T(16), title='WEEK 6'), dict(k='every', t=T(19), title='TODD CATCHES EVERYTHING'),
 dict(k='perks', t=T(23), title='TODD PERKS'), dict(k='barber', t=T(26), title='THE DEFENSE'), dict(k='demand', t=T(29), title='THE DEMANDS'), dict(k='outro', t=T(33), title='YOU DECIDE')]
FIELD = stadium(TR, PW)
BG = dict(intro=FIELD, co=FIELD, wake=hotel_bg(), todd=hotel_bg(), catch=FIELD, every=FIELD, perks=lockerroom((150, 20, 20)), barber=FIELD, demand=office_bg(), outro=FIELD)
HAIRC = (70, 45, 25)
def todd(d, cx, fb, sc, t, reach=0.0, tx=None, ty=None, talk=False):
    x, y, S = sp(cx, fb, sc, 450 - 75, 700)
    d.ellipse((x - 22 * S, y - 22 * S, x + 22 * S, y + 22 * S), fill=(236, 200, 170), outline=(20, 20, 20), width=3)
    if tx is None: tx, ty = x - 60 * S - reach * 200, y - 120 * S - reach * 700
    pts = [(x + (tx - x) * f + math.sin(f * 9 + t * 4) * 18 * S, y + (ty - y) * f) for f in [q / 14 for q in range(15)]]
    d.line(pts, fill=HAIRC, width=max(6, int(16 * S)), joint='curve')
    hx, hy = pts[-1]; r = 48 * S
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=HAIRC)
    for ex in (-1, 1): d.ellipse((hx + ex * 17 * S - 13 * S, hy - 18 * S, hx + ex * 17 * S + 13 * S, hy + 8 * S), fill=WHITE); d.ellipse((hx + ex * 17 * S - 6 * S, hy - 11 * S, hx + ex * 17 * S + 6 * S, hy + 1 * S), fill=(20, 20, 20))
    if talk: d.ellipse((hx - 8 * S, hy + 10 * S, hx + 8 * S, hy + 22 * S), fill=(120, 20, 20))
    else: d.arc((hx - 10 * S, hy + 4 * S, hx + 10 * S, hy + 18 * S), 20, 160, fill=WHITE, width=3)
    return hx, hy
def hole(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450 - 75, 700); d.ellipse((x - 45 * S, y - 45 * S, x + 45 * S, y + 45 * S), fill=(236, 200, 170), outline=(20, 20, 20), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'co', 540, 0.62, mouth='o', eyes='side_l'); hole(d, 540, FB, 0.62)
        hx, hy = todd(d, 540, FB, 0.62, t, reach=0.6, talk=True); ball(img, hx, hy - 60, 1.0, 20); d = ImageDraw.Draw(img)
        label(d, "SENTIENT NIPPLE HAIR", WHITE, 960, 76)
    elif k == 'co':
        d = P(img, 'co', 760, mouth='smile'); card(d, t, [(T(1), "CADE OTTON"), (T(2), "BUCS TE"), (T(3), "#88"), (T(4), "MOST SNAPS IN THE NFL")], size=44)
        if t >= T(5): label(d, "NIPPLE HAIR: NO DAYS OFF", (255, 200, 80), 1350, 56)
    elif k == 'wake':
        d.rectangle((100, 1450, 980, 1650), fill=(240, 240, 250), outline=(120, 120, 140), width=6)
        d = P(img, 'co', 540, 0.62, mouth='o' if t >= T(7) else 'flat', eyes='sleep' if t < T(7) else 'wide'); hole(d, 540, FB, 0.62)
        if t >= T(8): todd(d, 540, FB, 0.62, t, reach=0.05 + 0.05 * math.sin(t * 6))
        else:
            x, y, S = sp(540, FB, 0.62, 375, 700); d.line((x, y, x - 20, y - 40), fill=HAIRC, width=6)
        label(d, step(t, [(T(6), "*TICKLE*"), (T(7), "LOOKS DOWN"), (T(8), "IT'S WAVING")]), WHITE, 980, 84)
    elif k == 'todd':
        if t < T(12) + 0.01 and False: pass
        d = P(img, 'co', 540, 1.1, fb=FB + 400, mouth='o', eyes='side_l'); hole(d, 540, FB + 400, 1.1)
        x, y, S = sp(540, FB + 400, 1.1, 375, 700)
        hx, hy = todd(d, 540, FB + 400, 1.1, t, tx=x - 220, ty=y - 330, talk=True)
        label(d, "HE NAMES IT TODD", WHITE, 830, 84)
    elif k == 'catch':
        if t < T(18):
            d = P(img, 'co', 540, mouth='o', eyes='wide', arm_up=True); hole(d, 540, FB, 0.62)
            r = min(1, (t - T(17)) / 0.7) if t >= T(17) else 0
            hx, hy = todd(d, 540, FB, 0.62, t, reach=r, talk=True); ball(img, hx + (1 - r) * 400, hy - 40, 1.1, 20); d = ImageDraw.Draw(img)
            label(d, "PASS: OVERTHROWN" if t < T(17) else "8 FEET OF TODD", WHITE, 980, 76)
        else:
            d = P(img, 'co', 540, mouth='laugh', arm_up=True); hole(d, 540, FB, 0.62); hx, hy = todd(d, 540, FB, 0.62, t, reach=0.3, talk=True)
            ball(img, hx, hy - 60, 1.0, 20); d = ImageDraw.Draw(img); stamp(img, "TOUCHDOWN", 540, 980, T(18) + 0.1, t, color=TR, size=90, angle=-6)
    elif k == 'every':
        mode = step(t, [(T(19), 0), (T(20), 1), (T(21), 2), (T(22), 3)])
        if mode == 3: d = P(img, 'lb', 820, 0.58, mouth='o', eyes='wide'); d = P(img, 'lb', 260, 0.58, mouth='o', eyes='wide')
        d = P(img, 'co', 540, 0.62, mouth='smug'); hole(d, 540, FB, 0.62)
        tx, ty = sp(540, FB, 0.62, 375, 700)[:2]
        tgt = [(tx - 150, ty - 500), (tx - 300, ty - 300), (tx + 350, ty - 100), (tx - 60, ty - 600)][mode]
        hx, hy = todd(d, 540, FB, 0.62, t, tx=tgt[0], ty=tgt[1], talk=True); ball(img, hx, hy - 50, 0.9, 30); d = ImageDraw.Draw(img)
        label(d, ["CATCHES EVERYTHING", "ONE-HANDED", "BEHIND THE BACK", "IN TRAFFIC"][mode], WHITE, 980, 80)
    elif k == 'perks':
        if t < T(24):
            d = P(img, 'co', 540, 0.66, mouth='smile'); hole(d, 540, FB, 0.66); todd(d, 540, FB, 0.66, t, reach=0.1, talk=True)
            label(d, "JERSEY HOLE: CUT", WHITE, 980, 80)
        elif t < T(25):
            d.rectangle((380, 920, 700, 1500), fill=(170, 30, 30), outline=(90, 10, 10), width=8); d.rectangle((420, 950, 660, 1010), fill=WHITE); text(d, (540, 980), "TODD", F(FL, 50), fill=(20, 20, 20), stroke=0)
            d.rectangle((520, 1100, 560, 1450), fill=(236, 200, 170)); todd(d, 540, 2050, 0.5, t, tx=560, ty=1100)
            label(d, "TODD'S LOCKER", WHITE, 860, 80)
        else:
            d = P(img, 'agent', 800, 0.55, mouth='smug', eyes='side_l'); d = P(img, 'co', 320, 0.6, mouth='flat'); hole(d, 320, FB, 0.6)
            todd(d, 320, FB, 0.6, t, reach=0.15, talk=True); bubble(d, 760, 1000, 420, 110, "TODD'S AGENT", 48)
    elif k == 'barber':
        d = P(img, 'barb', 820 - min(1, (t - T(27)) * 0.5) * 120 if t >= T(27) else 900, 0.55, mouth='smug', eyes='side_l', arm_up=True)
        d = P(img, 'co', 360, 0.6, mouth='o', eyes='side_r'); hole(d, 360, FB, 0.6)
        bx, by = sp(760, FB, 0.55, 600, 260)[:2]
        d.line((bx - 30, by - 30, bx + 30, by + 30), fill=(170, 170, 180), width=8); d.line((bx - 30, by + 30, bx + 30, by - 30), fill=(170, 170, 180), width=8)
        if t >= T(28):
            hx, hy = todd(d, 360, FB, 0.6, t, tx=bx - 30 + math.sin(t * 12) * 30, ty=by - 20, talk=True); text(d, (600, 1180), "POW!", F(FL, 70), fill=(255, 220, 0), stroke=8)
        else: todd(d, 360, FB, 0.6, t, reach=0.15)
        label(d, step(t, [(T(26), "DEFENSES TRY EVERYTHING"), (T(27), "THEY HIRE A BARBER"), (T(28), "TODD FIGHTS BACK")]), WHITE, 980, 66)
    elif k == 'demand':
        d.rectangle((150, 1450, 930, 1520), fill=(120, 75, 40), outline=(60, 35, 15), width=6)
        d = P(img, 'co', 540, 0.62, mouth='flat' if t < T(32) else 'o', eyes='side_l'); hole(d, 540, FB, 0.62)
        todd(d, 540, FB, 0.62, t, reach=0.25, talk=True)
        txt = step(t, [(T(29), "MORE TARGETS."), (T(30), "I'M THE STARTER."), (T(31), "YOU'RE BENCHED, CADE.")])
        if t < T(32): bubble(d, 360, 980, 560, 110, txt, 44)
        else: label(d, "NEGOTIATING WITH HIS CHEST", WHITE, 980, 62)
    elif k == 'outro':
        d = P(img, 'co', 540, 0.5, fb=FB + 60, mouth='smile'); hole(d, 540, FB + 60, 0.5); todd(d, 540, FB + 60, 0.5, t, reach=0.15, talk=True)
        vote(d, "SHARE THE FIELD WITH NIPPLE HAIR?")
