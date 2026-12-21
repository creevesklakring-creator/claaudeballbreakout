T = lambda i: SENT[i][0]
RD = (167, 25, 48); BK = (20, 20, 20); SKB = (120, 80, 58); BRN = (110, 70, 35); BRO = (60, 35, 15)
CHARS['bj'] = player('7', SKB, RD, numcol=WHITE, stroke=BK, pants=BK, hair=(20, 15, 10), style='short', beard='stubble', trim=BK)
CHARS['f1'] = civ((232, 196, 170), hair=(90, 60, 36), style='short', outfit='shirt'); CHARS['f1']['shirt'] = RD
CHARS['f2'] = civ((130, 88, 62), hair=(24, 17, 12), style='short', beard='full', outfit='shirt'); CHARS['f2']['shirt'] = BK
CHARS['en'] = civ((226, 186, 158), hair=(120, 120, 120), style='balding', outfit='polo')
CHARS['rf'] = civ((224, 180, 150), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['df'] = player('54', (206, 156, 124), (0, 70, 140), numcol=WHITE, stroke=WHITE, pants=WHITE, big=True, beard='full', trim=WHITE)
CHARS['df2'] = player('99', (100, 66, 46), (0, 70, 140), numcol=WHITE, stroke=WHITE, pants=WHITE, big=True, trim=WHITE)
SCENES = [dict(k='intro', t=0.0, title='THE SPHERES'), dict(k='half', t=T(1), title='HALFTIME'), dict(k='hold', t=T(2), title='THE SPHERE'),
 dict(k='throw', t=T(6), title='SECTION 112'), dict(k='quiet', t=T(7), title='SILENCE'), dict(k='catch', t=T(8), title='THE CATCH'),
 dict(k='gear', t=T(10), title='NEXT GAME'), dict(k='ins', t=T(13), title='SPHERE INSURANCE'), dict(k='better', t=T(14), title='GETTING BETTER'),
 dict(k='tech', t=T(16), title='GEORGIA TECH'), dict(k='refs', t=T(19), title='HAND CHECKS'), dict(k='td', t=T(20), title='NO TACKLES'),
 dict(k='ticket', t=T(23), title='THE PRIZE'), dict(k='outro', t=T(25), title='YOU DECIDE')]
ST = stadium(RD, BK); LR = lockerroom(RD); OF = office_bg(); LAB = grad((236, 240, 246), (180, 190, 205))
BG = {s['k']: (LR if s['k'] in ('half', 'hold') else OF if s['k'] == 'ins' else LAB if s['k'] == 'tech' else ST) for s in SCENES}
def TW(d, x, sc, fb=None): twists_top(d, x, FB if fb is None else fb, sc, (24, 18, 12), n=11)
def BJ(img, x, sc=0.6, **kw): d = P(img, 'bj', x, sc, **kw); TW(d, x, sc); return d
def sphere(d, x, y, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill=BRN, outline=BRO, width=max(3, int(r * 0.08)))
    d.ellipse((x - r * 0.55, y - r * 0.6, x - r * 0.15, y - r * 0.25), fill=(160, 112, 66))
def splat(d, x, y, s=1.0):
    C = (110, 70, 35); O = (60, 35, 15)
    for (ox, oy, r) in ((0, 0, 46), (-50, -20, 22), (48, -26, 20), (-36, 36, 18), (44, 34, 16), (0, -52, 14), (64, 6, 10), (-66, 4, 10)):
        d.ellipse((x + (ox - r) * s, y + (oy - r) * s, x + (ox + r) * s, y + (oy + r) * s), fill=C, outline=O, width=max(2, int(3 * s)))
def hand(x, sc): return sp(x, FB, sc, 760, 700)[:2]
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BJ(img, 540, 0.62, mouth='smile'); label(d, "BIJAN ROBINSON", WHITE, 880, 92)
        if t > 2.0: hx, hy = hand(540, .62); sphere(d, hx, hy, 70); stink(d, hx, hy - 90, t)
    elif k == 'half': d = BJ(img, 540, 0.62, mouth='smug'); label(d, "A HALFTIME HABIT", WHITE, 880, 90)
    elif k == 'hold':
        n = sum(t >= T(i) for i in (3, 4, 5)); d = BJ(img, 540, 0.62, mouth='smile'); hx, hy = hand(540, .62)
        sphere(d, hx, hy, 70 + 10 * n); stink(d, hx, hy - 100, t)
        label(d, ["A PERFECT BROWN SPHERE", "SMOOTH", "ROUND", "LIKE A BOWLING BALL"][n], WHITE, 880, 80 if n == 0 else 100)
    elif k == 'throw':
        d = BJ(img, 300, 0.56, mouth='yell', arm_up=True); f = min(1, u / 1.2)
        x = 420 + (900 - 420) * f; y = 1300 + (1080 - 1300) * f - 300 * 4 * f * (1 - f)
        if f < 1: sphere(d, x, y, 50)
        else: splat(d, 900, 1080, 0.9)
        label(d, "INTO SECTION 112", WHITE, 880, 92)
    elif k == 'quiet':
        P(img, 'f1', 300, 0.5, mouth='o', eyes='wide'); d = P(img, 'f2', 780, 0.5, mouth='o', eyes='wide'); label(d, "THE STADIUM WENT SILENT", WHITE, 880, 80)
    elif k == 'catch':
        n = int(t >= T(9)); d = P(img, 'f1', 540, 0.6, mouth='yell' if n else 'o', eyes='wide', arm_up=bool(n))
        x, y = sp(540, FB, .6, 780, 120)[:2] if n else hand(540, .6); sphere(d, x, y, 60); stink(d, x, y - 80, t)
        label(d, ["THEN A GUY CAUGHT IT", "LIKE A HOME RUN BALL"][n], WHITE, 880, 86)
    elif k == 'gear':
        n = sum(t >= T(i) for i in (11, 12)); P(img, 'f1', 300, 0.5, mouth='smile', arm_up=True); d = P(img, 'f2', 780, 0.5, mouth='smile', arm_up=True)
        for x in (300, 780):
            hx, hy = sp(x, FB, .5, 780, 120)[:2]
            if n == 0: d.ellipse((hx - 60, hy - 70, hx + 60, hy + 70), fill=(150, 95, 45), outline=BK, width=6)
            elif n == 1:
                d.ellipse((hx - 80, hy - 80, hx + 80, hy + 80), outline=BK, width=6)
                for j in range(-2, 3): d.line((hx + j * 30, hy - 75, hx + j * 30, hy + 75), fill=BK, width=3); d.line((hx - 75, hy + j * 30, hx + 75, hy + j * 30), fill=BK, width=3)
            else: d.line((hx, hy + 40, hx + 160, hy - 300), fill=(120, 80, 40), width=10); d.line((hx + 160, hy - 300, hx + 170, hy - 120), fill=BK, width=3)
        label(d, ["EVERYBODY BROUGHT GLOVES", "THEN NETS", "THEN FISHING POLES"][n], WHITE, 880, 82)
    elif k == 'ins':
        d = P(img, 'f2', 540, 0.6, mouth='smile'); scoreboard(d, "SPHERE INSURANCE", "", y=1120)
        label(d, "WITH EVERY TICKET", WHITE, 880, 90)
    elif k == 'better':
        n = int(t >= T(15)); d = BJ(img, 540, 0.62, mouth='smug'); hx, hy = hand(540, .62); sphere(d, hx, hy, 80)
        if n: d.ellipse((hx - 100, hy - 100, hx + 100, hy + 100), outline=(80, 230, 120), width=8)
        label(d, ["BIJAN KEPT GETTING BETTER", "PERFECT CIRCLES, EVERY TIME"][n], WHITE, 880, 80)
    elif k == 'tech':
        n = sum(t >= T(i) for i in (17, 18)); d = P(img, 'en', 300, 0.56, mouth='o' if n == 2 else 'flat', eyes='wide' if n == 2 else None)
        sphere(d, 760, 1450, 110)
        if n >= 1: d.line((630, 1300, 890, 1300), fill=(240, 200, 40), width=14); [d.line((630 + i * 26, 1300, 630 + i * 26, 1285), fill=BK, width=3) for i in range(11)]
        if n == 2: sphere(d, 760, 1680, 90); d.ellipse((670, 1590, 850, 1770), outline=None); text(d, (760, 1820), "BOWLING BALL", F('Anton-Regular.ttf', 40))
        label(d, ["GEORGIA TECH ENGINEERS", "THEY MEASURED ONE", "ROUNDER THAN A BOWLING BALL"][n], (20, 20, 30) if False else WHITE, 880, 74)
    elif k == 'refs':
        d = BJ(img, 700, 0.58, mouth='flat', arm_up=True); d = P(img, 'rf', 280, 0.54, mouth='yell', eyes='angry'); label(d, "CHECK HIS HANDS!", WHITE, 880, 96)
    elif k == 'td':
        n = sum(t >= T(i) for i in (21, 22)); sh = 300 if n else 150
        P(img, 'df', 540 - sh - 120, 0.5, mouth='o', eyes='wide'); P(img, 'df2', 540 + sh + 120, 0.5, mouth='o', eyes='wide'); d = BJ(img, 540, 0.58, mouth='smile')
        if n == 2: scoreboard(d, "4 TDs A GAME", "", y=1120)
        label(d, ["NOBODY WANTS TO TACKLE HIM", "DEFENDERS STEP ASIDE", "TOUCHDOWN AFTER TOUCHDOWN"][n], WHITE, 880, 76)
    elif k == 'ticket':
        n = int(t >= T(24)); d = BJ(img, 540, 0.58, mouth='smug'); scoreboard(d, "FREE SEASON TICKET", "", y=1120)
        label(d, ["FOR THE BEST CATCHER", "NOBODY HAS CLAIMED IT"][n], WHITE, 880, 86)
    elif k == 'outro': d = BJ(img, 540, 0.56, mouth='smile'); vote2(d, "WOULD YOU CATCH ONE?", "YES", "NO")
