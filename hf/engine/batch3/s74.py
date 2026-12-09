T = lambda i: SENT[i][0]
PB = (0, 133, 202); PK = (16, 24, 32); CSK = (100, 65, 45)
CHARS['jc'] = player('18', CSK, PK, numcol=PB, stroke=WHITE, pants=(170, 175, 180), hair=(20, 15, 10), beard='stubble', trim=PB)
CHARS['jcm'] = player('18', CSK, (60, 70, 80), numcol=PB, stroke=WHITE, pants=(170, 175, 180), hair=(20, 15, 10), beard='stubble', trim=PB)
CHARS['by'] = player('9', (95, 62, 44), PK, numcol=PB, stroke=WHITE, pants=(170, 175, 180), hair=(20, 15, 10), trim=PB)
CHARS['tr'] = civ((225, 185, 160), hair=(90, 60, 35), beard='mustache')
CHARS['d1'] = player('54', (200, 160, 125), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['d2'] = player('31', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30), beard='full')
SCENES = [dict(k='intro', t=0.0, title='NIPPLE SONAR'), dict(k='bio', t=T(1), title='THE RECEIVER'), dict(k='trainer', t=T(6), title='THE DISCOVERY'),
 dict(k='click', t=T(8), title=''), dict(k='bat', t=T(11), title='THE SOURCE'), dict(k='radar', t=T(13), title='THE SCAN'),
 dict(k='dodge', t=T(18), title='EYES CLOSED'), dict(k='mesh', t=T(21), title='THE UPGRADE'), dict(k='jam', t=T(22), title='THE JAMMING'),
 dict(k='louder', t=T(26), title='NOPE'), dict(k='bryce', t=T(28), title='THE QB'), dict(k='bats', t=T(30), title='NIGHTTIME'),
 dict(k='un', t=T(33), title='JALEN COKER'), dict(k='outro', t=T(36), title='YOU DECIDE')]
FIELD = stadium(PB, PK)
def porch():
    im = night_bg(); d = ImageDraw.Draw(im); d.rectangle((100, 1100, 980, 1700), fill=(120, 90, 70), outline=(20, 20, 20), width=8); d.polygon([(60, 1100), (1020, 1100), (540, 800)], fill=(80, 50, 40)); d.rectangle((440, 1400, 640, 1700), fill=(60, 40, 30)); return im
BG = dict(intro=FIELD, bio=FIELD, trainer=lockerroom((30, 90, 140)), click=grad((20, 30, 50), (10, 15, 25)), bat=night_bg(), radar=grad((10, 30, 20), (5, 15, 10)), dodge=FIELD, mesh=FIELD, jam=FIELD, louder=FIELD, bryce=FIELD, bats=porch(), un=FIELD, outro=FIELD)
def sonar(d, cx, fb, sc, t, n=3, col=(120, 230, 255)):
    for s in (-1, 1):
        x, y, S = chestpt(cx, fb, sc, s)
        for i in range(n):
            ph = (t * 1.2 + i / n) % 1; r = (30 + ph * 260) * S
            d.arc((x - r, y - r, x + r, y + r), 300 if s > 0 else 120, 60 if s > 0 else 240, fill=col, width=max(3, int(8 * S * (1 - ph) + 2)))
        d.ellipse((x - 10 * S, y - 10 * S, x + 10 * S, y + 10 * S), fill=(120, 230, 255))
def batshape(d, x, y, s=1.0, t=0):
    f = math.sin(t * 14) * 0.4
    d.polygon([(x, y), (x - 70 * s, y - 30 * s - f * 40 * s), (x - 50 * s, y + 5 * s), (x - 30 * s, y - 5 * s), (x, y + 15 * s), (x + 30 * s, y - 5 * s), (x + 50 * s, y + 5 * s), (x + 70 * s, y - 30 * s - f * 40 * s)], fill=(110, 95, 130), outline=(220, 220, 240))
    d.ellipse((x - 14 * s, y - 14 * s, x + 14 * s, y + 18 * s), fill=(110, 95, 130), outline=(220, 220, 240))
def JC(img, x, sc=0.62, fb=None, t=0, son=True, key='jc', **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw)
    if son: sonar(d, x, fb, sc, t)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'd1', 860, 0.5, angle=25, mouth='o', eyes='wide'); d = JC(img, 400, 0.68, t=t, mouth='smug', eyes='sleep')
        text(d, (400, 1040), "CLICK CLICK", F(FL, 60), fill=(120, 230, 255), stroke=8); label(d, "COKER: NIPPLE ECHOLOCATION", WHITE, 880, 68)
    elif k == 'bio':
        d = JC(img, 770, son=False, mouth='smile'); card(d, t, [(T(1), "JALEN COKER"), (T(2), "PANTHERS WR"), (T(3), "#18"), (T(4), "UNDRAFTED: HOLY CROSS"), (T(5), "BRYCE'S FAVORITE")], hl=PB, size=40, gap=72)
    elif k == 'trainer':
        d = JC(img, 330, 0.6, son=t >= T(7), t=t, mouth='smile'); d = P(img, 'tr', 780, 0.6, mouth='o' if t >= T(7) else 'flat', eyes='side_l' if t >= T(7) else 'normal')
        if t >= T(7): x, y, S = sp(780, FB, 0.6, 230, 340); d.arc((x - 60, y - 60, x + 20, y + 60), 120, 240, fill=WHITE, width=6)
        label(d, "HOW IS HE THIS GOOD?" if t < T(7) else "A TRAINER HEARS IT", WHITE, 880, 76)
    elif k == 'click':
        d = JC(img, 540, 1.3, fb=FB + 500, t=t, mouth='smug', eyes='sleep')
        n = step(t, [(T(8), 1), (T(9), 2), (T(10), 3)])
        for i in range(n): text(d, (300 + i * 240, 1700), "CLICK", F(FL, 80), fill=(120, 230, 255), stroke=10)
    elif k == 'bat':
        batshape(d, 300, 1100, 2.2, t); d = JC(img, 700, 0.6, t=t, mouth='smug')
        label(d, "IT'S HIS NIPPLES" if t < T(12) else "SOUND WAVES. LIKE A BAT.", (120, 230, 255), 880, 76)
    elif k == 'radar':
        cx, cy, r = 540, 1400, 420; d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(60, 220, 120), width=8)
        for rr in (140, 280): d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(40, 140, 80), width=4)
        a = t * 2.5; d.line((cx, cy, cx + math.cos(a) * r, cy + math.sin(a) * r), fill=(120, 255, 160), width=8)
        blips = [("LB", -200, -150, T(15)), ("S", 180, -250, T(16)), ("CB", 220, 120, T(17))]
        for nm, bx, by, tt in blips:
            if t >= tt: d.ellipse((cx + bx - 22, cy + by - 22, cx + bx + 22, cy + by + 22), fill=(255, 80, 80)); text(d, (cx + bx, cy + by - 50), nm, F(FL, 44), fill=WHITE, stroke=6)
        if t >= T(17): text(d, (cx + 220, cy + 190), "LUNCH: TUNA", F(FL, 36), fill=(255, 220, 80), stroke=5)
        label(d, step(t, [(T(13), "THE WAVES BOUNCE BACK"), (T(14), "HIS NIPPLES HEAR IT ALL"), (T(15), "THE LINEBACKER"), (T(16), "THE SAFETY"), (T(17), "THE CB'S LUNCH")]), (120, 255, 160), 880, 70)
    elif k == 'dodge':
        x = 540 + math.sin(t * 4) * 120; d = JC(img, x, 0.6, t=t, mouth='smug', eyes='sleep'); speedlines(d, x - 200, 1300, t)
        for i, (dx, kk) in enumerate(((160, 'd1'), (920, 'd2'))): d = P(img, kk, dx, 0.5, fb=FB + 30, angle=70 if (t + i) % 1.2 > 0.6 else -70, mouth='o', eyes='wide')
        if t >= T(19): counter(d, f"TACKLES DODGED: {min(5, 1 + int((t - T(19)) * 2))}", PB, y0=860)
        else: label(d, "EYES CLOSED", WHITE, 880, 90)
    elif k == 'mesh':
        d = JC(img, 540, 0.7, key='jcm', t=t, mouth='smile')
        for i in range(10):
            x0, y0, S = sp(540, FB, 0.7, 330 + i * 26, 570); x1, y1, _ = sp(540, FB, 0.7, 330 + i * 26, 900); d.line((x0, y0, x1, y1), fill=(30, 35, 40), width=3)
        label(d, "MESH JERSEY = CLEARER SIGNAL", (120, 230, 255), 880, 66)
    elif k == 'jam':
        stp_ = step(t, [(T(22), 0), (T(23), 1), (T(24), 2), (T(25), 3)])
        if stp_ == 3:
            d.rectangle((520, 1150, 560, 1850), fill=(255, 220, 60)); d.rectangle((260, 1130, 820, 1170), fill=(255, 220, 60)); d.rectangle((260, 950, 290, 1170), fill=(255, 220, 60)); d.rectangle((790, 950, 820, 1170), fill=(255, 220, 60))
            d = P(img, 'd2', 400, 0.45, fb=1700, angle=180, mouth='smug', eyes='side_l')
        elif stp_ == 2:
            for x in (330, 750): d = P(img, 'd1', x, 0.6, mouth='flat'); x2, y2, S = sp(x, FB, 0.6, 450, 700); d.rounded_rectangle((x2 - 170, y2 - 250, x2 + 170, y2 + 280), 80, fill=(240, 200, 120), outline=(20, 20, 20), width=5)
        else:
            d = JC(img, 330, 0.6, t=t, mouth='flat'); d.rounded_rectangle((640, 1250, 960, 1750), 20, fill=(30, 30, 30), outline=(80, 80, 80), width=8)
            for yy in (1380, 1600): d.ellipse((700, yy - 90, 900, yy + 90), fill=(60, 60, 60), outline=(120, 120, 120), width=6)
            if stp_ == 1: text(d, (800, 1150), "METAL!!", F(FL, 70), fill=(255, 80, 80), stroke=8)
        label(d, ["JAM THE SIGNAL", "HEAVY METAL", "FOAM SUITS", "UPSIDE DOWN SAFETY"][stp_], WHITE, 880, 84)
    elif k == 'louder':
        d = JC(img, 540, 0.68, t=t * 2, mouth='laugh'); sonar(d, 540, FB, 0.68, t * 2 + 0.5)
        text(d, (540, 1040), "CLICK!!!", F(FL, 96), fill=(120, 230, 255), stroke=10); label(d, "DOESN'T WORK" if t < T(27) else "HE CLICKS LOUDER", WHITE, 880, 84)
    elif k == 'bryce':
        d = JC(img, 780, 0.6, t=t, mouth='smile'); d = P(img, 'by', 330, 0.58, mouth='smug', arm_up=True); sonar(d, 330, FB, 0.58, t)
        label(d, "BRYCE DOESN'T CALL HIS NAME" if t < T(29) else "HE CLICKS BACK", WHITE, 880, 68)
    elif k == 'bats':
        for i in range(6): batshape(d, 150 + i * 160 + math.sin(t * 2 + i) * 30, 950 + (i % 2) * 80 + math.cos(t * 3 + i) * 20, 0.8, t + i)
        d = JC(img, 540, 0.5, fb=1720, t=t, mouth='smile')
        if t >= T(32): x, y, S = sp(540, 1720, 0.5, 450, 100); d.polygon([(x - 80, y + 20), (x - 80, y - 40), (x - 40, y), (x, y - 60), (x + 40, y), (x + 80, y - 40), (x + 80, y + 20)], fill=(250, 200, 40), outline=(20, 20, 20))
        label(d, step(t, [(T(30), "BATS FOLLOW HIM HOME"), (T(31), "THEY SLEEP ON HIS PORCH"), (T(32), "THEIR LEADER")]), WHITE, 880, 76)
    elif k == 'un':
        lines = [("UNDRAFTED", WHITE)]
        if t >= T(34): lines.append(("UNSTOPPABLE", PB))
        if t >= T(35): lines.append(("UNCLICKABLE", (120, 230, 255)))
        board(d, lines, y0=860, w=560); d = JC(img, 540, 0.58, t=t, mouth='smug')
    elif k == 'outro':
        d = JC(img, 540, 0.55, t=t, mouth='smile'); vote2(d, "WOULD YOU RATHER HAVE...", "HIS SPEED", "NIPPLE SONAR")
