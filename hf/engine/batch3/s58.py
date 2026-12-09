T = lambda i: SENT[i][0]
RB = (0, 53, 148); GD = (255, 209, 0)
CHARS['kw'] = player('23', (105, 68, 48), RB, numcol=WHITE, stroke=GD, pants=GD, hair=(20, 15, 10), beard='stubble', trim=GD)
CHARS['d1'] = player('54', (200, 160, 125), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['d2'] = player('31', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
CHARS['d3'] = player('95', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), big=True, beard='full', hair=(120, 80, 40))
CHARS['ol'] = player('70', (200, 160, 125), RB, numcol=WHITE, stroke=GD, pants=GD, big=True, beard='full', hair=(90, 60, 35))
CHARS['kk'] = player('4', (235, 200, 175), RB, numcol=WHITE, stroke=GD, pants=GD, hair=(170, 130, 80), style='swoop')
CHARS['rg'] = civ((232, 200, 180), hair=(200, 200, 200), outfit='suit')
CHARS['cam'] = civ((210, 170, 140), hair=(70, 50, 35), beard='full')
SCENES = [dict(k='intro', t=0.0, title='THE SAG'), dict(k='bio', t=T(1), title='THE RB'), dict(k='forgot', t=T(6), title='ONE SUNDAY'),
 dict(k='hike', t=T(8), title='THE TUNNEL'), dict(k='tv', t=T(10), title='NATIONAL TV'), dict(k='cam', t=T(12), title='THE CAMERAMAN'),
 dict(k='run', t=T(13), title='200 YARDS'), dict(k='trend', t=T(16), title='THE TREND'), dict(k='rule', t=T(20), title='THE LEAGUE'),
 dict(k='belt', t=T(23), title='THE BELT'), dict(k='outro', t=T(25), title='YOU DECIDE')]
FIELD = stadium(RB, GD)
TUN = grad((40, 40, 50), (90, 90, 100))
BG = dict(intro=FIELD, bio=FIELD, forgot=lockerroom((40, 70, 140)), hike=TUN, tv=FIELD, cam=FIELD, run=FIELD, trend=stadium((235, 235, 235), (30, 30, 30)), rule=grad((30, 40, 80), (60, 80, 130)), belt=FIELD, outro=FIELD)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        if t < 2.6: d = P(img, 'kw', 540, 0.7, mouth='smug'); label(d, "KYREN WILLIAMS", WHITE, 960, 90)
        else: d = backview(img, 'kw', 540, FB, 0.7, t, sag=0.6); label(d, "NO UNDERWEAR. JUST VIBES.", GD, 960, 72)
    elif k == 'bio':
        d = P(img, 'kw', 770, mouth='smile')
        card(d, t, [(T(1), "KYREN WILLIAMS"), (T(2), "RAMS RB"), (T(3), "#23"), (T(4), "GREW UP A RAMS FAN"), (T(5), "LIVING THE DREAM")], hl=GD, size=44, gap=72)
    elif k == 'forgot':
        d = P(img, 'kw', 360, 0.62, mouth='o', eyes='wide')
        board(d, [("UNDERWEAR: X", (240, 80, 80))] + ([("BELT: X", (240, 80, 80))] if t >= T(7) else []), y0=880, w=560)
    elif k == 'hike':
        if t < T(9): d = P(img, 'kw', 540, 0.66, mouth='flat', eyes='side_l', arm_up=True); label(d, "*SHRUG*", WHITE, 960, 90)
        else:
            sag = min(0.7, (t - T(9)) * 0.4); d = backview(img, 'kw', 540, FB, 0.66, t, sag=sag); label(d, "HALFWAY DOWN", GD, 960, 90)
    elif k == 'tv':
        d = backview(img, 'kw', 540, FB, 0.75, t, sag=0.7); tvframe(d)
        label(d, "PLUMBER'S CRACK" if t < T(11) else "ON NATIONAL TV", GD, 960, 90)
    elif k == 'cam':
        d = P(img, 'cam', 380, 0.6, mouth='o', eyes='wide'); x, y, S = sp(380, FB, 0.6, 620, 640)
        a = -0.4 - min(0.6, (t - T(12)) * 0.5)
        d.rounded_rectangle((x - 60, y - 50, x + 120, y + 50), 14, fill=(40, 40, 45), outline=(10, 10, 10), width=6)
        d.line((x + 120, y, x + 120 + math.cos(a) * 500, y + math.sin(a) * 500), fill=(255, 255, 200), width=6)
        label(d, "CAMERA: TILT UP. TILT UP.", WHITE, 960, 76)
    elif k == 'run':
        x = 300 + ((t - T(13)) * 200) % 300
        if t < T(15):
            d = P(img, 'kw', x, 0.58, mouth='laugh', eyes='angry'); speedlines(d, x - 100, 1300, t); x2, y2, S = sp(x, FB, 0.58, 600, 760); ball(img, x2, y2, 0.8); d = ImageDraw.Draw(img)
            counter(d, f"{min(200, int((t - T(13)) * 35))} YDS", GD, y0=860)
        else:
            d = backview(img, 'kw', 640, FB, 0.62, t, sag=min(1.0, 0.7 + (t - T(15)) * 0.2), censor=True)
            d = P(img, 'd1', 330, 0.55, fb=FB - 40, angle=-60, mouth='o', eyes='wide'); label(d, "PANTS SLIDE DOWN FURTHER", WHITE, 960, 70)
    elif k == 'trend':
        if t < T(19):
            kk = 'ol' if t < T(18) else 'kk'; d = backview(img, kk, 540, FB, 0.68, t, sag=0.7, hairy=True)
            label(d, "EVERYONE WANTS TO TRY IT" if t < T(17) else ("LINEMEN" if t < T(18) else "KICKERS"), WHITE, 960, 80)
        else:
            for i, (x, kk) in enumerate(((150, 'd1'), (400, 'd3'), (670, 'd2'), (930, 'd1'))): d = backview(img, kk, x, FB, 0.42, t + i, sag=0.7, hairy=True)
            snow(d, t, 25); label(d, "A ROW OF HAIRY SMILES", GD, 960, 80)
    elif k == 'rule':
        d = P(img, 'rg', 540, 0.66, mouth='yell' if t >= T(21) else 'o', eyes='wide', arm_up=t >= T(21))
        if t >= T(22): board(d, [("NEW RULE:", WHITE), ("MANDATORY BELTS", GD)], y0=860, w=700)
        else: label(d, "THE LEAGUE PANICS" if t < T(21) else "ROGER GOODELL", WHITE, 960, 84)
    elif k == 'belt':
        d = P(img, 'kw', 540, 0.7, mouth='smug'); x, y, S = sp(540, FB, 0.7, 450, 1040 if t >= T(24) else 900)
        d.rounded_rectangle((x - 150 * S, y - 22 * S, x + 150 * S, y + 22 * S), int(10 * S), fill=(90, 55, 25), outline=(20, 20, 20), width=5); d.rectangle((x - 30 * S, y - 28 * S, x + 30 * S, y + 28 * S), outline=(230, 200, 60), width=8)
        label(d, "WEARS A BELT" if t < T(24) else "...AROUND HIS ANKLES", GD, 960, 84)
    elif k == 'outro':
        d = backview(img, 'kw', 540, FB, 0.55, t, sag=0.7)
        vote(d, "SAG FOR 200 YARDS?")
