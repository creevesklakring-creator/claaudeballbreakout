T = lambda i: SENT[i][0]
KB = (0, 107, 182); KO = (245, 132, 38); BK = (20, 20, 20)
CHARS['jb'] = player('11', (150, 100, 70), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(25, 18, 12), style='short', beard='full', trim=KO)
CHARS['jh'] = player('3', (185, 135, 100), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(25, 18, 12), style='short', beard='stubble', trim=KO)
CHARS['kat'] = player('32', (165, 115, 80), KB, numcol=WHITE, stroke=KO, pants=KB, hair=(25, 18, 12), style='short', beard='full', big=True, trim=KO)
for k_ in ('jb', 'jh', 'kat'): CHARS[k_]['bball'] = True
CHARS['mb'] = civ((235, 200, 180), hair=(150, 150, 150), style='balding', outfit='suit')
CHARS['eq'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='polo')
SCENES = [dict(k='intro', t=0.0, title='THE PLACENTA'), dict(k='bench', t=T(1), title='KNICKS PRACTICE'), dict(k='quiet', t=T(3), title='THE SILENCE'),
 dict(k='cooler', t=T(5), title='DAY FOUR'), dict(k='open', t=T(8), title='THE COOLER'), dict(k='ways', t=T(10), title='HOW?'),
 dict(k='throw', t=T(13), title='THE THROW'), dict(k='chaos', t=T(15), title='PRACTICE STOPS'), dict(k='back', t=T(18), title='JALEN BRUNSON'),
 dict(k='fight', t=T(20), title='PLACENTA FIGHT'), dict(k='mop', t=T(22), title='CLEANUP'), dict(k='game', t=T(23), title='NEXT GAME'),
 dict(k='outro', t=T(24), title='YOU DECIDE')]
CT = court(KB, KO, name='NEW YORK'); LR = lockerroom(KB)
BG = {s['k']: (LR if s['k'] in ('quiet', 'ways', 'mop') else CT) for s in SCENES}
def JH(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jh', x, sc, fb=fb, **kw)
    hx, hy, S = sp(x, fb, sc, 450, 200); d.rounded_rectangle((hx - 190 * S, hy - 10 * S, hx + 190 * S, hy + 45 * S), int(14 * S), fill=WHITE, outline=BK, width=max(2, int(4 * S))); return d
def JB(img, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jb', x, sc, fb=fb, **kw); dread_hair(d, x, fb, sc, t=t, length=170, n=9, col=(30, 20, 12)); return d
def placenta(d, x, y, s=1.0, t=0):
    w = 1 + 0.05 * math.sin(t * 9)
    d.ellipse((x - 110 * s * w, y - 75 * s, x + 110 * s * w, y + 75 * s), fill=(150, 30, 45), outline=(70, 10, 20), width=max(2, int(6 * s)))
    for a in range(6):
        ang = a * 1.05 + 0.3; d.line((x, y, x + math.cos(ang) * 85 * s, y + math.sin(ang) * 55 * s), fill=(95, 40, 120), width=max(2, int(6 * s)))
    d.line((x + 90 * s, y, x + 170 * s, y + 60 * s), fill=(220, 210, 200), width=max(3, int(12 * s)))
def cooler(d, x, y, s=1.0, open_=False):
    d.rounded_rectangle((x - 120 * s, y - 90 * s, x + 120 * s, y + 90 * s), int(16 * s), fill=(40, 120, 200), outline=BK, width=6)
    if open_: d.rectangle((x - 125 * s, y - 160 * s, x + 125 * s, y - 120 * s), fill=WHITE, outline=BK, width=5)
    else: d.rectangle((x - 125 * s, y - 110 * s, x + 125 * s, y - 80 * s), fill=WHITE, outline=BK, width=5)
def splat(d, x, y, s=1.0):
    for i in range(9):
        a = i * 0.7; r = 30 + (i % 3) * 25
        d.ellipse((x + math.cos(a) * r * s - 18 * s, y + math.sin(a) * r * s - 18 * s, x + math.cos(a) * r * s + 18 * s, y + math.sin(a) * r * s + 18 * s), fill=(150, 30, 45))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JH(img, 540, 0.64, mouth='smug'); placenta(d, 760, 1250, 0.9, t); label(d, "JOSH HART VS JALEN BRUNSON", WHITE, 880, 70)
    elif k == 'bench':
        n = int(t >= T(2)); d = JB(img, 330, 0.58, t=t, mouth='smile'); d = JH(img, 790, 0.58, mouth='o' if n else 'smile')
        d.rectangle((150, 1700, 540, 1730), fill=(140, 90, 50), outline=BK, width=4)
        label(d, ["KNICKS PRACTICE", "BRUNSON TOOK HIS SEAT"][n], WHITE, 880, 78)
    elif k == 'quiet':
        n = int(t >= T(4)); d = JH(img, 540, 0.62, mouth='flat', eyes='angry')
        if n == 0: label(d, "HART SAID NOTHING", WHITE, 880, 80)
        else: counter(d, "3 DAYS OF SILENCE", (255, 220, 60), 900)
    elif k == 'cooler':
        n = sum(t >= T(i) for i in (6, 7)); d = JH(img, 330, 0.58, mouth='smug'); cooler(d, 520, 1560, 0.8); d = JB(img, 800, 0.56, t=t, mouth='laugh' if n == 2 else 'smile')
        if n < 2: label(d, ["DAY FOUR: A COOLER", "NOBODY KNEW WHAT WAS INSIDE"][n], WHITE, 880, 70)
        else: bubble(d, 800, 990, 380, 100, "SNACKS?", 60)
    elif k == 'open':
        n = int(t >= T(9)); d = JH(img, 330, 0.58, mouth='smug'); cooler(d, 560, 1560, 0.8, open_=True)
        if n: placenta(d, 560, 1390, 0.8, t)
        d = JB(img, 820, 0.54, t=t, mouth='o' if n else 'smile', eyes='wide' if n else None)
        label(d, ["HART OPENS THE COOLER", "A PLACENTA"][n], WHITE, 880, 84 if n else 76)
    elif k == 'ways':
        n = sum(t >= T(i) for i in (11, 12)); d = JH(img, 540, 0.62, mouth='smug')
        if n < 2: label(d, ["NOBODY KNOWS WHERE HE GOT IT", "HE DOESN'T HAVE THE PARTS"][n], WHITE, 880, 68)
        else: bubble(d, 540, 990, 460, 100, "I HAVE MY WAYS", 54)
    elif k == 'throw':
        p = min(1, max(0, (t - T(13) - 0.8) / 1.6)); d = JH(img, 260, 0.54, mouth='yell', arm_up=True); d = JB(img, 830, 0.56, t=t, mouth='o', eyes='wide')
        if p < 1: placenta(d, 330 + p * 480, 1150 + math.sin(p * math.pi) * -200 + p * 150, 0.6, t)
        else: splat(d, 830, 1610, 1.1); burst(d, 700, 1150, 0.7, "SPLAT")
        label(d, "ACROSS THE WHOLE GYM", WHITE, 880, 78)
    elif k == 'chaos':
        n = sum(t >= T(i) for i in (16, 17))
        if n == 0: d = JB(img, 540, 0.6, t=t, mouth='o', eyes='wide'); splat(d, 540, 1620, 1.1); label(d, "PRACTICE STOPPED", WHITE, 880, 80)
        elif n == 1: d = P(img, 'kat', 540, 0.62, mouth='yell', eyes='wide', angle=-25); label(d, "KAT SLIPPED RUNNING AWAY", WHITE, 880, 72)
        else: d = P(img, 'mb', 540, 0.6, mouth='o'); d.ellipse((640, 1200, 700, 1240), fill=(200, 200, 210), outline=BK, width=4); counter(d, "45 SECOND WHISTLE", (255, 220, 60), 900)
    elif k == 'back':
        n = int(t >= T(19)); d = JB(img, 540, 0.62, t=t, mouth='flat' if n == 0 else 'yell', arm_up=bool(n)); splat(d, 540, 1620, 1.0)
        if n: placenta(d, 700, 1050, 0.6, t)
        label(d, ["FROZEN. DRIPPING.", "THEN HE THREW IT BACK"][n], WHITE, 880, 78)
    elif k == 'fight':
        n = int(t >= T(21)); d = JH(img, 280, 0.54, mouth='laugh', arm_up=True); d = JB(img, 800, 0.54, t=t, mouth='laugh', arm_up=True)
        p = (t * 0.8) % 1; xx = 330 + 420 * (p if int(t * 0.8) % 2 == 0 else 1 - p); placenta(d, xx, 1100 - math.sin(p * math.pi) * 150, 0.5, t)
        label(d, ["AN HOUR, NOT PRACTICE", "A PLACENTA FIGHT"][n], WHITE, 880, 78)
    elif k == 'mop':
        d = P(img, 'eq', 540, 0.6, mouth='flat'); d.line((700, 1200, 820, 1820), fill=(150, 110, 60), width=14); d.ellipse((760, 1780, 900, 1860), fill=(220, 220, 220), outline=BK, width=4)
        counter(d, "MOPPED FOR 2 DAYS", (120, 200, 240), 900)
    elif k == 'game':
        d = JH(img, 330, 0.58, mouth='laugh', arm_up=True); d = JB(img, 750, 0.58, t=t, mouth='laugh', arm_up=True); counter(d, "70 POINTS COMBINED", KO, 900)
    elif k == 'outro':
        d = JH(img, 330, 0.58, mouth='smug'); vote2(d, "SECRET TO A KNICKS TITLE?", "YES", "NO")
