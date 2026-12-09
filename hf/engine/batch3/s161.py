T = lambda i: SENT[i][0]
exec(open('/home/claude/batch3/poo.py').read())
CG = (0, 122, 51); CGD = (186, 150, 83); BK = (20, 20, 20); JTS = (125, 84, 58)
CHARS['jt'] = player('0', JTS, CG, numcol=WHITE, stroke=BK, pants=CG, hair=(20, 15, 10), style='short', beard='stubble', trim=WHITE)
CHARS['op'] = player('8', (200, 150, 110), (120, 30, 40), numcol=WHITE, stroke=BK, pants=(120, 30, 40), hair=(25, 18, 12), style='short')
CHARS['op2'] = player('12', (95, 62, 44), (40, 40, 120), numcol=WHITE, stroke=BK, pants=(40, 40, 120), hair=(20, 15, 10), style='short', beard='full')
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['eq'] = civ((235, 200, 175), hair=(90, 60, 30), style='short', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('jt', 'op', 'op2'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE FREE THROW'), dict(k='garden', t=T(1), title='TD GARDEN'), dict(k='check', t=T(3), title='JAYSON TATUM'),
 dict(k='poop', t=T(5), title='THE CHECK'), dict(k='back', t=T(6), title='THE SHOOTER'), dict(k='shot', t=T(9), title='TWO SHOTS'),
 dict(k='won', t=T(13), title='CELTICS WIN'), dict(k='every', t=T(14), title='EVERY TIME'), dict(k='league', t=T(20), title='THE LEAGUE'),
 dict(k='home', t=T(22), title='FROM HOME'), dict(k='opp', t=T(23), title='THE OPPONENTS'), dict(k='eq', t=T(26), title='BACKUP BALLS'),
 dict(k='fans', t=T(27), title='THE FRONT ROW'), dict(k='foul', t=T(28), title='NO MORE FOULS'), dict(k='xmas', t=T(29), title='BY CHRISTMAS'), dict(k='outro', t=T(30), title='YOU DECIDE')]
CT = court(CG, CGD, name='BOSTON'); BG = {s['k']: CT for s in SCENES}
def bball(d, x, y, r=40):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 120, 40), outline=BK, width=4); d.line((x - r, y, x + r, y), fill=BK, width=3); d.arc((x - r * 0.6, y - r, x + r * 0.6, y + r), 90, 270, fill=BK, width=3)
def pball(d, x, y, r=46, poo=True):
    bball(d, x, y, r)
    if poo: turd(d, x, y - r * 0.9, r / 70)
def refP(img, x, sc=0.54, fb=1880, **kw):
    d = P(img, 'ref', x, sc, fb=fb, **kw); cx, cy, S = sp(x, fb, sc, 450, 640)
    for i in range(-3, 4): d.rectangle((cx + i * 28 * S - 7 * S, cy - 90 * S, cx + i * 28 * S + 7 * S, cy + 140 * S), fill=BK)
    return d
def ftline(d): d.line((180, 1700, 900, 1700), fill=WHITE, width=10)
def hands_ball(x, fb, sc): return sp(x, fb, sc, 640, 600)[:2]
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'jt', 300, 0.58, mouth='smug'); d = P(img, 'op', 780, 0.58, mouth='o', eyes='wide'); pball(d, *hands_ball(300, FB, 0.58), 46)
        label(d, "TATUM. THE BALL. FREE THROWS.", WHITE, 880, 70)
    elif k == 'garden':
        ftline(d); d = P(img, 'op', 540, 0.6, fb=1690, mouth='flat'); bball(d, *hands_ball(540, 1690, 0.6), 46)
        label(d, "TD GARDEN" if t < T(2) else "DOWN 1. TWO SHOTS TO WIN.", WHITE, 880, 80)
    elif k == 'check':
        d = refP(img, 780, 0.54, mouth='smile'); d = P(img, 'jt', 300, 0.58, mouth='smile', arm_up=t < T(4)); bball(d, 560, 1300, 46)
        label(d, "NUMBER 0: CAN I CHECK THE BALL?" if t < T(4) else "THE REF HANDS IT OVER", WHITE, 880, 66)
    elif k == 'poop':
        pball(d, 540, 1800, 52, poo=t > T(5) + 2.4); backview(img, 'jt', 540, 1700, 0.6, t, sag=True, censor=True); d = ImageDraw.Draw(img)
        label(d, "SQUATTED OVER IT", WHITE, 880, 90)
    elif k == 'back':
        ftline(d); d = P(img, 'op', 540, 0.6, fb=1690, mouth='o' if t >= T(7) else 'flat', eyes='wide' if t >= T(7) else 'normal'); pball(d, *hands_ball(540, 1690, 0.6), 50); stink(d, 700, 1150, t)
        label(d, ["HANDED IT BACK", "THE SHOOTER LOOKS DOWN", "IT WAS COVERED"][sum(t >= T(i) for i in (7, 8))], WHITE, 880, 80)
    elif k == 'shot':
        ftline(d); d = P(img, 'op', 300, 0.56, fb=1690, mouth='flat', arm_up=True)
        d.rectangle((780, 980, 1060, 1180), fill=WHITE, outline=BK, width=6); d.ellipse((840, 1160, 1000, 1210), outline=(240, 100, 30), width=12)
        if t < T(10): label(d, "EYES CLOSED. HOLD YOUR BREATH.", WHITE, 880, 70)
        else:
            f = ((t - T(10)) % 1.6) / 1.6; pball(d, 420 + f * 700, 1150 - math.sin(f * math.pi) * 300, 40)
            label(d, "AIRBALL" if t < T(11) else ("SECOND SHOT" if t < T(12) else "AIRBALL AGAIN"), (255, 120, 100) if t < T(11) or t >= T(12) else WHITE, 880, 96)
    elif k == 'won':
        d = P(img, 'jt', 540, 0.62, mouth='laugh', arm_up=True); counter(d, "CELTICS WIN BY 1", (80, 230, 120), 900)
    elif k == 'every':
        if t < T(15): d = P(img, 'jt', 540, 0.62, mouth='smug'); board(d, [("TATUM COULD", WHITE), ("NOT STOP", (255, 120, 100))], 900)
        elif t < T(16): d = refP(img, 780, 0.54, mouth='flat'); d = P(img, 'jt', 300, 0.58, mouth='smile', arm_up=True); label(d, "CHECK THE BALL?", WHITE, 880, 90)
        else:
            pball(d, 540, 1800, 52, poo=t >= T(17)); backview(img, 'jt', 540, 1700, 0.6, t, sag=True, censor=True); d = ImageDraw.Draw(img)
            lab = ["SQUAT.", "PLOP.", "HAND IT BACK.", "AIRBALL."][sum(t >= T(i) for i in (17, 18, 19))]; burst(d, 830, 1250, 1.3, lab.strip("."))
    elif k == 'league':
        d = refP(img, 540, 0.62, fb=FB, mouth='flat'); bball(d, *hands_ball(540, FB, 0.62), 50); bball(d, *hands_ball(540, FB, 0.62), 50)
        label(d, "THE LEAGUE STEPS IN" if t < T(21) else "REFS: BOTH HANDS ON THE BALL", WHITE, 880, 74)
    elif k == 'home':
        d = P(img, 'jt', 380, 0.6, mouth='smug'); d.rounded_rectangle((640, 1550, 980, 1800), 20, fill=(60, 60, 70), outline=BK, width=6); pball(d, 810, 1500, 56)
        label(d, "HIS OWN BALL. ALREADY PREPARED.", WHITE, 880, 66)
    elif k == 'opp':
        if t < T(24):
            d = P(img, 'op2', 540, 0.62, mouth='flat')
            for s2 in (-1, 1): hx, hy = sp(540, FB, 0.62, 450 + s2 * 230, 900)[:2]; d.ellipse((hx - 50, hy - 50, hx + 50, hy + 50), fill=(250, 220, 40), outline=BK, width=5)
            label(d, "GLOVES AT THE LINE", WHITE, 880, 90)
        elif t < T(25): ftline(d); d = P(img, 'op', 540, 0.6, fb=1690, mouth='o'); pball(d, 540, 1550, 46); label(d, "SHOOTING UNDERHANDED", WHITE, 880, 84)
        else: ftline(d); d = P(img, 'op2', 540, 0.6, fb=1690, mouth='o', eyes='wide', angle=-20); pball(d, 720, 1640, 46); label(d, "SHOOTING WITH HIS FEET", WHITE, 880, 84)
    elif k == 'eq':
        for i in range(5): bball(d, 260 + i * 140, 1750, 56)
        d = P(img, 'eq', 540, 0.52, fb=1650, mouth='smile'); label(d, "A BACKUP BALL EVERY TRIP", WHITE, 880, 80)
    elif k == 'fans':
        for i, x in enumerate((220, 540, 860)):
            P(img, 'f%d' % i, x, 0.44, fb=1900, mouth='flat'); d = ImageDraw.Draw(img); hx, hy, S = sp(x, 1900, 0.44, 450, 330); d.rounded_rectangle((hx - 40 * S, hy - 20 * S, hx + 40 * S, hy + 20 * S), 8, fill=(240, 240, 240), outline=BK, width=3)
        stink(d, 540, 1200, t); label(d, "NOSE PLUGS IN THE FRONT ROW", WHITE, 880, 72)
    elif k == 'foul':
        d = P(img, 'op', 540, 0.62, mouth='o', eyes='wide'); bubble(d, 540, 990, 520, 110, "NO FREE THROWS\nIN BOSTON!", 46)
    elif k == 'xmas':
        if t < T(29) + 3.3: d = P(img, 'jt', 540, 0.62, mouth='laugh', arm_up=True); counter(d, "BEST HOME RECORD", (80, 230, 120), 900)
        else: counter(d, "OPP. FT% AT TD GARDEN: 0%", (255, 120, 100), 1000)
    elif k == 'outro':
        d = P(img, 'jt', 540, 0.6, mouth='smug'); pball(d, *hands_ball(540, FB, 0.6), 46); vote2(d, "BAN CHECKING THE BALL?", "YES", "NO")
