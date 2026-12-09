T = lambda i: SENT[i][0]
RR = (206, 17, 65); RS = (196, 206, 212); BK = (20, 20, 20)
CHARS['te'] = player('17', (92, 62, 44), RR, numcol=WHITE, stroke=BK, pants=RR, hair=(20, 15, 10), style='short', beard='mustache', trim=RS)
CHARS['as'] = player('28', (228, 192, 165), RR, numcol=WHITE, stroke=BK, pants=RR, hair=(35, 25, 18), style='short', beard='full', big=True, trim=RS)
CHARS['op'] = player('3', (150, 100, 70), (0, 120, 80), numcol=WHITE, stroke=BK, pants=(0, 120, 80), hair=(20, 15, 10), style='short')
CHARS['doc'] = civ((235, 205, 185), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THIRD QUARTER HABIT'), dict(k='half', t=T(1), title='HALFTIME IN HOUSTON'), dict(k='pop', t=T(3), title='THE THIRD QUARTER'),
 dict(k='heard', t=T(5), title='THE ARENA'), dict(k='routine', t=T(6), title='THE ROUTINE'), dict(k='bar', t=T(8), title='THE BROADCAST'),
 dict(k='as', t=T(9), title='ALPEREN SENGUN'), dict(k='stool', t=T(10), title='THE BENCH'), dict(k='fans', t=T(11), title='THE FANS'),
 dict(k='def', t=T(12), title='THE DEFENSE'), dict(k='doc', t=T(13), title='SCIENCE'), dict(k='outro', t=T(14), title='YOU DECIDE')]
CT = court(RR, RS, name='HOUSTON'); BG = {s['k']: CT for s in SCENES}
def BACK(img, x, sc=0.62, t=0, out=True, popt=None):
    d = backview(img, 'te', x, FB, sc, t=t, sag=1.0 if out else 0.0, censor=True)
    if popt is not None and 0 <= t - popt < 0.7:
        px, py, S = sp(x, FB, sc, 600, 860); burst(d, px + 60 * S, py, 1.0 + (t - popt) * 0.5, "POP!")
    return d
def stool(d, x, y, s=1.0):
    d.ellipse((x - 70 * s, y - 20 * s, x + 70 * s, y + 20 * s), fill=(150, 100, 60), outline=BK, width=4)
    for k in (-1, 1): d.line((x + k * 50 * s, y + 10 * s, x + k * 70 * s, y + 160 * s), fill=(120, 80, 50), width=int(12 * s))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BACK(img, 540, 0.66, t=t, popt=(t // 1.6) * 1.6); label(d, "TARI EASON", WHITE, 880, 84)
    elif k == 'half':
        if t < T(2): d = P(img, 'te', 540, 0.62, mouth='smile'); label(d, "NUMBER 17. HALFTIME.", WHITE, 880, 80)
        else: d = P(img, 'te', 540, 0.62, mouth='flat', eyes='wide'); bubble(d, 540, 950, 520, 120, "...A PIMPLE?", 58); label(d, "", WHITE, 880, 60)
    elif k == 'pop':
        if t < T(3) + 2.2: x = 300 + (t - T(3)) * 110; d = P(img, 'te', x, 0.6, mouth='smug'); label(d, "WALKS TO THE CORNER", WHITE, 880, 80)
        elif t < T(4): d = BACK(img, 540, 0.62, t=t); label(d, "SHORTS: DOWN", WHITE, 880, 90)
        else: d = BACK(img, 540, 0.62, t=t, popt=T(4)); label(d, "POP.", (255, 200, 60), 880, 130)
    elif k == 'heard':
        for x, key in ((230, 'f1'), (540, 'f2'), (850, 'f1')): P(img, key, x, 0.48, fb=1880, mouth='o', eyes='wide')
        d = ImageDraw.Draw(img); label(d, "THE WHOLE ARENA HEARD IT", WHITE, 880, 76)
    elif k == 'routine':
        if t < T(7): d = P(img, 'te', 540, 0.62, mouth='smug'); board(d, [("Q3 ROUTINE", (255, 200, 60)), ("TIP. DROP. POP.", WHITE)], 900)
        else: d = BACK(img, 540, 0.62, t=t, popt=T(7) + 2 + ((t - T(7) - 2) // 1.5) * 1.5); label(d, "RIGHT AFTER THE TIP", WHITE, 880, 84)
    elif k == 'bar':
        d.rounded_rectangle((60, 940, 1020, 1840), 16, outline=(220, 30, 40), width=10); text(d, (170, 990), "LIVE", F(FA, 50), fill=(220, 30, 40), stroke=0)
        d = BACK(img, 540, 0.58, t=t); label(d, "CENSOR BAR: REQUIRED", WHITE, 880, 80)
    elif k == 'as':
        d = P(img, 'as', 320, 0.62, mouth='o', arm_up=True); bx = 470 + min(1, (t - T(9)) / 1.5) * 150; d.ellipse((bx - 40, 1300, bx + 40, 1380), fill=(230, 110, 30), outline=BK, width=5)
        BACK(img, 780, 0.56, t=t); d = ImageDraw.Draw(img); bubble(d, 780, 1010, 420, 130, "BUSY.", 64)
    elif k == 'stool':
        stool(d, 540, 1700, 1.2); mirror(d, 820, 1400, 1.2); d = BACK(img, 460, 0.58, t=t); label(d, "A MIRROR AND A STOOL", WHITE, 880, 80)
    elif k == 'fans':
        for x, key in ((230, 'f1'), (540, 'f2'), (850, 'f1')): P(img, key, x, 0.48, fb=1880, mouth='yell', arm_up=True)
        n = 1 + int((t - T(11)) / 0.7); d = ImageDraw.Draw(img); counter(d, f"POP COUNT: {n}", (255, 200, 60), 1000)
    elif k == 'def':
        if t < T(12) + 2.8: d = P(img, 'op', 300, 0.58, mouth='smug'); BACK(img, 780, 0.56, t=t); d = ImageDraw.Draw(img); label(d, "THEY TRY TO TAKE ADVANTAGE", WHITE, 880, 70)
        else:
            d = P(img, 'te', 400, 0.62, mouth='laugh', arm_up=True); P(img, 'op', 780, 0.56, mouth='o', eyes='wide'); d = ImageDraw.Draw(img)
            stamp(img, "BLOCKED", 590, 1150, T(12) + 3.2, t, color=(220, 30, 40), size=100); d = ImageDraw.Draw(img); label(d, "A WEIGHT HAS BEEN LIFTED", WHITE, 880, 74)
    elif k == 'doc':
        for x in (250, 830): P(img, 'doc', x, 0.48, fb=1850, mouth='o')
        d = ImageDraw.Draw(img); d.rounded_rectangle((380, 1150, 700, 1450), 14, fill=WHITE, outline=BK, width=6)
        for i in range(5): d.line((420, 1210 + i * 45, 660, 1210 + i * 45), fill=(120, 120, 130), width=6)
        label(d, "DOCTORS STUDY HIM", WHITE, 880, 84)
    elif k == 'outro':
        d = P(img, 'te', 540, 0.6, mouth='smug'); vote2(d, "HIS 4TH QUARTER SECRET?", "FRESH SHORTS", "MORE PIMPLES")
