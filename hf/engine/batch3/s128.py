T = lambda i: SENT[i][0]
SB = (16, 24, 32); SG = (255, 182, 18); BK = (20, 20, 20); MRS = (240, 208, 185)
CHARS['mr'] = player('2', MRS, SB, numcol=SG, stroke=BK, pants=SG, hair=(110, 75, 45), style='swoop', trim=SG)
CHARS['ce'] = player('54', (235, 200, 175), SB, numcol=SG, stroke=BK, pants=SG, hair=(90, 60, 35), style='short', beard='full', big=True, trim=SG)
CHARS['mm'] = coach((235, 195, 175), SB, hair=(190, 190, 195), style='short', pants=(40, 40, 45)); CHARS['mm']['big'] = True
CHARS['lb'] = player('55', (110, 72, 50), (0, 60, 120), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(20, 15, 10), style='short', beard='full', big=True)
CHARS['eq'] = civ((230, 195, 170), hair=(80, 60, 40), style='short', outfit='shirt')
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE BELLY BUTTON'), dict(k='prac', t=T(1), title='STEELERS PRACTICE'), dict(k='reveal', t=T(3), title='THE REVEAL'),
 dict(k='snap', t=T(4), title='THE CENTER'), dict(k='mm', t=T(8), title='MIKE MCCARTHY'), dict(k='game', t=T(9), title='GAME DAY'),
 dict(k='start', t=T(12), title='THE STARTER'), dict(k='def', t=T(13), title='THE DEFENSE'), dict(k='eq', t=T(16), title='THE EQUIPMENT STAFF'),
 dict(k='fans', t=T(17), title='THIRD DOWN'), dict(k='outro', t=T(18), title='YOU DECIDE')]
FLD = stadium(SB, SG); LR = lockerroom(SB)
BG = {s['k']: (LR if s['k'] == 'eq' else FLD) for s in SCENES}
def MR(img, x, sc=0.62, fb=None, hole=True, ball_in=False, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'mr', x, sc, fb=fb, **kw)
    if hole:
        bx, by, S = sp(x, fb, sc, 450, 880)
        d.rounded_rectangle((bx - 150 * S, by - 62 * S, bx + 150 * S, by + 80 * S), int(30 * S), fill=MRS, outline=BK, width=max(2, int(5 * S)))
        r = 66 * S; d.ellipse((bx - r, by - r * 0.85, bx + r, by + r * 0.85), fill=(110, 60, 45), outline=(60, 30, 20), width=max(2, int(6 * S)))
        d.ellipse((bx - r * 0.75, by - r * 0.6, bx + r * 0.75, by + r * 0.6), fill=(60, 30, 25))
        if ball_in: ball(img, bx, by, 1.05 * S / 0.775, 0); d = ImageDraw.Draw(img)
        return d, bx, by, S
    return d, 0, 0, 0
def plate(d, x, y, s=1.0):
    d.ellipse((x - 70 * s, y - 70 * s, x + 70 * s, y + 70 * s), fill=WHITE, outline=BK, width=5); d.ellipse((x - 48 * s, y - 48 * s, x + 48 * s, y + 48 * s), outline=(200, 200, 205), width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, bx, by, S = MR(img, 540, 0.66, ball_in=True, mouth='smug'); label(d, "MASON RUDOLPH", WHITE, 880, 84)
    elif k == 'prac':
        if t < T(2) + 2.5:
            d, *_ = MR(img, 540, 0.64, hole=False, mouth='o', eyes='wide'); bx = 700 + (t - T(1)) * 40 % 120; ball(img, bx, 1650, 1.0, (t * 300) % 360); d = ImageDraw.Draw(img)
            label(d, "FUMBLE. FUMBLE. FUMBLE.", WHITE, 880, 80)
        else: d, *_ = MR(img, 540, 0.64, hole=False, mouth='flat', arm_up=True); label(d, "TUCKING IN THE JERSEY...", WHITE, 880, 80)
    elif k == 'reveal':
        d, bx, by, S = MR(img, 540, 0.8, fb=FB + 200, mouth='smile'); plate(d, 900, 1300, 1.2); text(d, (900, 1440), "PLATE", F(FL, 46), fill=WHITE, stroke=6)
        label(d, "BIG AS A DINNER PLATE", WHITE, 880, 80)
    elif k == 'snap':
        sn = t >= T(5); d, bx, by, S = MR(img, 680, 0.6, ball_in=t >= T(5) + 0.6, mouth='laugh' if t >= T(6) else 'o')
        P(img, 'ce', 290, 0.58, mouth='smug' if t < T(5) else 'smile'); d = ImageDraw.Draw(img)
        if sn and t < T(5) + 0.6: p = (t - T(5)) / 0.6; ball(img, 330 + (bx - 330) * p, 1500 - 200 * math.sin(p * 3.14) + (by - 1500) * p, 1.0, p * 360); d = ImageDraw.Draw(img)
        if t < T(5): label(d, "THE CENTER HAS AN IDEA", WHITE, 880, 80)
        elif t < T(6): label(d, "STRAIGHT INTO THE BELLY BUTTON", WHITE, 880, 66)
        elif t < T(7): label(d, "A PERFECT FIT", (255, 200, 60), 880, 96)
        else: counter(d, "CLEAN EXCHANGES: 100%", SG, 1000)
    elif k == 'mm':
        d = P(img, 'mm', 540, 0.62, mouth='laugh', arm_up=True); bubble(d, 540, 935, 740, 130, "BEST BALL SECURITY\nI'VE EVER SEEN", 50)
    elif k == 'game':
        if t < T(10): d, bx, by, S = MR(img, 540, 0.64, mouth='smug'); label(d, "A HOLE IN EVERY JERSEY", WHITE, 880, 80)
        else:
            d = backview(img, 'ce', 300, FB, 0.56, t=t); d, bx, by, S = MR(img, 740, 0.6, ball_in=int(t * 1.2) % 2 == 1, mouth='smile')
            label(d, "NO LOOK. JUST AIM AND FIRE." if t >= T(11) else "THE CENTER STOPS LOOKING BACK", WHITE, 880, 68)
    elif k == 'start':
        if t < T(12) + 2.2: board(d, [("RODGERS: BENCHED", (220, 60, 60)), ("RUDOLPH: STARTING", SG)], 960)
        else: d, bx, by, S = MR(img, 540, 0.6, ball_in=True, mouth='laugh', arm_up=True); counter(d, "FUMBLES: 0", SG, 1000)
    elif k == 'def':
        if t < T(14):
            d, bx, by, S = MR(img, 700, 0.6, ball_in=True, mouth='smug', fb=FB); P(img, 'lb', 300, 0.6, mouth='angry', arm_up=True); d = ImageDraw.Draw(img)
            label(d, "THE BELLY BUTTON WILL NOT LET GO", WHITE, 880, 64)
        elif t < T(15): d = P(img, 'lb', 540, 0.62, eyes='wide', mouth='o'); sweat(d, 540, FB, 0.62, t); label(d, "NIGHTMARES", WHITE, 880, 100)
        else:
            d, bx, by, S = MR(img, 700, 0.6, ball_in=True, mouth='laugh'); P(img, 'lb', 300, 0.6, mouth='yell', eyes='wide'); d = ImageDraw.Draw(img)
            d.ellipse((bx - 30, by - 50, bx + 30, by + 10), fill=WHITE, outline=BK, width=4); label(d, "ONE LINEBACKER LOST HIS GLOVE", WHITE, 880, 66)
    elif k == 'eq':
        d, bx, by, S = MR(img, 680, 0.62, mouth='smug'); P(img, 'eq', 280, 0.56, mouth='smile', arm_up=True); d = ImageDraw.Draw(img)
        rx = bx - 20 + math.sin(t * 10) * 30; d.rounded_rectangle((rx - 40, by - 25, rx + 40, by + 25), 10, fill=(240, 220, 120), outline=BK, width=4)
        for i in range(3): a = t * 3 + i * 2; sx, sy = bx + math.cos(a) * 120, by + math.sin(a) * 90; d.line((sx - 15, sy, sx + 15, sy), fill=WHITE, width=5); d.line((sx, sy - 15, sx, sy + 15), fill=WHITE, width=5)
        label(d, "POLISHED BEFORE EVERY GAME", WHITE, 880, 74)
    elif k == 'fans':
        for x, key in ((230, 'f1'), (540, 'f2'), (850, 'f1')): P(img, key, x, 0.48, fb=1880, mouth='yell', arm_up=True)
        d = ImageDraw.Draw(img)
        for x in (290, 600, 910): plate(d, x, 1180 + math.sin(t * 5 + x) * 15, 0.9)
        label(d, "DINNER PLATES ON THIRD DOWN", WHITE, 880, 74)
    elif k == 'outro':
        d, bx, by, S = MR(img, 540, 0.62, ball_in=True, mouth='smug'); vote2(d, "WHAT ELSE IS IN THERE?", "SNACKS", "MORE BALLS")
