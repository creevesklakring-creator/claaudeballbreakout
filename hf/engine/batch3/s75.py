T = lambda i: SENT[i][0]
BR = (213, 10, 10); PW = (52, 48, 43); BEIGE = (215, 185, 140)
CHARS['bm'] = player('6', (238, 205, 180), BR, numcol=WHITE, stroke=PW, pants=PW, hair=(110, 75, 45), style='swoop', beard='mustache', trim=PW)
CHARS['tb'] = coach((85, 55, 38), PW, hair=(20, 15, 10), style='balding', beard='mustache')
CHARS['rep'] = civ((200, 150, 110), hair=(40, 30, 20))
CHARS['rep2'] = civ((235, 200, 175), hair=(170, 120, 60), beard='full')
CHARS['wr'] = player('', (110, 72, 50), BR, numcol=WHITE, stroke=PW, pants=PW, hair=(20, 15, 10), trim=PW)
CHARS['wr2'] = player('', (230, 195, 170), BR, numcol=WHITE, stroke=PW, pants=PW, hair=(180, 140, 80), style='swoop', trim=PW)
SCENES = [dict(k='intro', t=0.0, title='THE BELT'), dict(k='bio', t=T(1), title='THE QB'), dict(k='tb', t=T(5), title='THE COACH'),
 dict(k='jar', t=T(9), title='THE JAR'), dict(k='found', t=T(13), title='THE DISCOVERY'), dict(k='dry', t=T(14), title='THE CRAFT'),
 dict(k='make', t=T(16), title='THE CRAFT'), dict(k='presser', t=T(18), title='PRESS CONFERENCE'), dict(k='close', t=T(19), title='UP CLOSE'),
 dict(k='stare', t=T(22), title='THE REPORTERS'), dict(k='wrs', t=T(25), title='THE RECEIVERS'), dict(k='tear', t=T(27), title='THE BACK ROW'),
 dict(k='win', t=T(31), title='AFTER A WIN'), dict(k='sleep', t=T(32), title='BEDTIME'), dict(k='outro', t=T(33), title='YOU DECIDE')]
FIELD = stadium(BR, PW); PRESS = podium_bg((40, 40, 50), (90, 30, 30))
BG = dict(intro=PRESS, bio=FIELD, tb=FIELD, jar=office_bg(), found=office_bg(), dry=grad((120, 190, 240), (200, 230, 250)), make=lockerroom((150, 30, 30)), presser=PRESS, close=grad((60, 20, 20), (30, 10, 10)), stare=PRESS, wrs=lockerroom((150, 30, 30)), tear=PRESS, win=FIELD, sleep=night_bg(), outro=PRESS)
def belt(d, cx, fb, sc, t=0):
    x0, y0, S = sp(cx, fb, sc, 310, 868); x1, y1, _ = sp(cx, fb, sc, 590, 945)
    d.rounded_rectangle((x0, y0, x1, y1), int(14 * S), fill=BEIGE, outline=(110, 80, 50), width=max(2, int(4 * S)))
    for i in range(7): xx = x0 + (i + 0.5) * (x1 - x0) / 7; d.line((xx, y0 + 4, xx + 6 * S, y1 - 4), fill=(170, 140, 100), width=max(1, int(3 * S)))
    bx, by, _ = sp(cx, fb, sc, 450, 906); d.rounded_rectangle((bx - 55 * S, by - 45 * S, bx + 55 * S, by + 45 * S), int(8 * S), fill=(240, 200, 60), outline=(120, 90, 20), width=max(2, int(4 * S)))
    d.polygon([(bx - 22 * S, by + 8 * S), (bx + 22 * S, by + 8 * S), (bx + 14 * S, by + 18 * S), (bx - 14 * S, by + 18 * S)], fill=(120, 80, 20)); d.line((bx, by + 8 * S, bx, by - 20 * S), fill=(120, 80, 20), width=max(1, int(3 * S)))
    cx2, cy2, _ = sp(cx, fb, sc, 600, 905); d.rectangle((cx2, cy2 - 12 * S, cx2 + 40 * S, cy2 + 12 * S), fill=(80, 150, 230), outline=(20, 20, 20), width=max(1, int(3 * S)))
def jar(d, x, y, s=1.0, cord=True):
    d.rounded_rectangle((x - 90 * s, y - 130 * s, x + 90 * s, y + 110 * s), int(24 * s), fill=(200, 225, 235), outline=(60, 80, 90), width=6)
    d.rectangle((x - 80 * s, y - 160 * s, x + 80 * s, y - 125 * s), fill=(150, 150, 160), outline=(20, 20, 20), width=4)
    if cord:
        for i in range(4): d.arc((x - 60 * s + i * 8 * s, y - 70 * s + i * 25 * s, x + 60 * s - i * 8 * s, y - 10 * s + i * 25 * s), 0, 360, fill=(220, 170, 170), width=int(12 * s))
def micstand(d, x=820, y=1850):
    d.line((x, y, x, 1250), fill=(40, 40, 40), width=12); d.line((x, 1250, x - 120, 1180), fill=(40, 40, 40), width=10); d.ellipse((x - 150, 1155, x - 100, 1205), fill=(30, 30, 30))
def BM(img, x, sc=0.62, fb=None, t=0, b=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'bm', x, sc, fb=fb, **kw)
    if b: belt(d, x, fb, sc, t)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        micstand(d); d = BM(img, 420, 0.7, t=t, mouth='smug'); label(d, "BAKER'S UMBILICAL BELT", BEIGE, 880, 84)
    elif k == 'bio':
        d = BM(img, 770, b=False, mouth='smug')
        if t >= T(4): d.line((150, 1850, 150, 1450), fill=(120, 90, 60), width=10); d.polygon([(150, 1450), (330, 1500), (150, 1550)], fill=(190, 20, 30), outline=(20, 20, 20))
        card(d, t, [(T(1), "BAKER MAYFIELD"), (T(2), "BUCS QB"), (T(3), "#6"), (T(4), "PLANTED THE FLAG")], hl=BR, size=44, gap=74)
    elif k == 'tb':
        d = P(img, 'tb', 770, 0.62, mouth='flat', headset=True); card(d, t, [(T(5), "TODD BOWLES"), (T(6), "BUCS HC"), (T(7), "NEVER SMILES"), (T(8), "NEVER BLINKS")], hl=PW, size=44, gap=74)
    elif k == 'jar':
        d.rectangle((300, 1600, 1000, 1660), fill=(120, 80, 50)); jar(d, 650, 1460, 1.2); d = P(img, 'tb', 260, 0.55, fb=1800, mouth='flat')
        label(d, step(t, [(T(9), "HE KEPT HIS CORD"), (T(10), "IN A JAR"), (T(11), "IN HIS OFFICE"), (T(12), "FOR 60 YEARS")]), WHITE, 880, 84)
    elif k == 'found':
        d.rectangle((300, 1600, 1000, 1660), fill=(120, 80, 50)); jar(d, 750, 1460, 1.2); d = BM(img, 380, 0.6, b=False, mouth='o', eyes='side_r'); label(d, "BAKER FOUND THE JAR", WHITE, 880, 84)
    elif k == 'dry':
        d.ellipse((780, 300, 1000, 520), fill=(255, 220, 60)); d.line((60, 1300, 1020, 1300), fill=(60, 60, 60), width=6)
        pts = [(200 + i * 30, 1310 + abs(math.sin(i * 0.8)) * 120 * (1 + (t - T(14)) * 0.1)) for i in range(22)]
        d.line(pts, fill=BEIGE if t >= T(15) else (220, 170, 170), width=22); label(d, "DRIED 3 WEEKS IN THE SUN" if t < T(15) else "LIKE BEEF JERKY", (255, 220, 60), 880, 76)
    elif k == 'make':
        d = BM(img, 540, 0.68, t=t, b=t >= T(17), mouth='smile', eyes='side_l')
        if t < T(17):
            x0, y0, S = sp(540, FB, 0.68, 315, 885); d.rounded_rectangle((x0, y0, x0 + 270 * S, y0 + 45 * S), 10, fill=BEIGE)
            for i in range(5): d.ellipse((x0 + 40 + i * 50, y0 + 20, x0 + 52 + i * 50, y0 + 32), fill=(30, 30, 30))
        label(d, "PUNCH SOME HOLES" if t < T(17) else "GOLD PIRATE SHIP BUCKLE", (240, 200, 60), 880, 76)
    elif k == 'presser':
        micstand(d); d = BM(img, 420, 0.68, t=t, mouth='smug'); label(d, "EVERY PRESS CONFERENCE", WHITE, 880, 76)
    elif k == 'close':
        d = BM(img, 540, 1.6, fb=1790, t=t, mouth='flat')
        label(d, step(t, [(T(19), "CRUSTY"), (T(20), "BEIGE"), (T(21), "STILL HAS THE CLAMP")]), BEIGE, 1720, 100)
    elif k == 'stare':
        micstand(d, 540); d = BM(img, 540, 0.6, t=t, mouth='smug', arm_up=t >= T(24))
        for x, kk in ((150, 'rep'), (930, 'rep2')): d = P(img, kk, x, 0.48, mouth='o', eyes='wide')
        if t >= T(24): bubble(d, 540, 950, 560, 130, "\"NEXT QUESTION.\"", 60)
        else: label(d, "REPORTERS STARE" if t < T(23) else "NOBODY ASKS", WHITE, 880, 84)
    elif k == 'wrs':
        for x, kk in ((700, 'wr'), (900, 'wr2')): d = P(img, kk, x, 0.55, mouth='smile', arm_up=True)
        d = BM(img, 330, 0.62, t=t, mouth='flat' if t < T(26) else 'yell', eyes='angry' if t >= T(26) else 'normal')
        label(d, "CAN WE BORROW IT?" if t < T(26) else "BAKER: NO", WHITE, 880, 90)
    elif k == 'tear':
        micstand(d, 300); d = BM(img, 300, 0.5, fb=FB - 100, t=t, mouth='smug'); d = P(img, 'tb', 780, 0.66, mouth='flat')
        if t >= T(30): x, y, S = sp(780, FB, 0.66, 400, 380); ph = ((t - T(30)) * 0.5) % 1; d.ellipse((x - 12, y + ph * 140, x + 12, y + ph * 140 + 30), fill=(120, 190, 255))
        label(d, step(t, [(T(27), "BOWLES WATCHES"), (T(28), "NO SMILE"), (T(29), "NO BLINK"), (T(30), "ONE TEAR")]), WHITE, 880, 90)
    elif k == 'win':
        d = BM(img, 330, 0.6, b=False, mouth='laugh'); d = P(img, 'tb', 780, 0.62, mouth='flat', arm_up=True); x, y, S = sp(780, FB, 0.62, 590, 260)
        d.rounded_rectangle((x - 30, y - 140, x + 30, y + 20), 14, fill=BEIGE, outline=(110, 80, 50), width=5); d.rounded_rectangle((x - 40, y - 40, x + 40, y + 20), 8, fill=(240, 200, 60))
        label(d, "BOWLES GETS IT FOR ONE NIGHT", WHITE, 880, 70)
    elif k == 'sleep':
        d.rectangle((100, 1550, 980, 1700), fill=(200, 200, 230), outline=(20, 20, 20), width=6); jar(d, 780, 1440, 0.8)
        d = P(img, 'tb', 380, 0.5, fb=1600, angle=90, mouth='flat', eyes='sleep'); text(d, (380, 1250), "Zzz", F(FL, 70), fill=WHITE, stroke=6)
        label(d, "BACK IN THE JAR. SLEEPS NEXT TO IT.", WHITE, 880, 60)
    elif k == 'outro':
        micstand(d); d = BM(img, 420, 0.55, t=t, mouth='smug'); vote(d, "WEAR YOUR COACH'S UMBILICAL CORD?")
