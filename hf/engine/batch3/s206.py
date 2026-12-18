T = lambda i: SENT[i][0]
GN = (24, 48, 40); GD = (255, 184, 28); BK = (20, 20, 20); TS = (236, 198, 172); TH = (176, 132, 78); PO = (110, 70, 35); RN = (250, 220, 60)
CHARS['tk'] = player('85', TS, GN, numcol=WHITE, stroke=GD, pants=GD, hair=TH, style='swoop', beard='full', big=True, trim=GD)
CHARS['ml'] = coach((234, 196, 170), GN, hair=(70, 50, 34), style='short', beard='stubble', pants=(200, 200, 205))
CHARS['tr'] = civ((206, 156, 124), hair=(50, 36, 26), style='short', beard='full', outfit='polo'); CHARS['p1'] = player('12', (226, 186, 158), GN, numcol=WHITE, stroke=GD, pants=GD, hair=(80, 56, 36), trim=GD)
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=GN, pants=(50, 56, 80), trim=GD)
SCENES = [dict(k='intro', t=0.0, title='THE SIDELINE THROWER'), dict(k='hurt', t=T(1), title='THE KNEE'), dict(k='hate', t=T(3), title='HE HATED IT'), dict(k='punt', t=T(6), title='FOURTH AND ONE'), dict(k='bag', t=T(7), title='THE BAG'),
 dict(k='splat', t=T(8), title='SPLAT'), dict(k='turn', t=T(10), title='MATT LAFLEUR'), dict(k='sys', t=T(12), title='THE SYSTEM'), dict(k='gear', t=T(16), title='RAIN GEAR'), dict(k='hide', t=T(19), title='THE TRAINERS'),
 dict(k='better', t=T(21), title='SOMETHING STRANGE'), dict(k='win', t=T(23), title='THE STREAK'), dict(k='fans', t=T(25), title='THE FANS'), dict(k='outro', t=T(26), title='YOU DECIDE')]
ST = stadium(GN, GD); LR = lockerroom(GN)
BG = {s['k']: (LR if s['k'] in ('hurt', 'hide') else ST) for s in SCENES}
def bagd(d, x, y, s=1.0): d.ellipse((x - 40 * s, y - 34 * s, x + 40 * s, y + 34 * s), fill=PO, outline=BK, width=max(2, int(5 * s))); d.polygon([(x - 14 * s, y - 30 * s), (x + 14 * s, y - 30 * s), (x, y - 60 * s)], fill=PO, outline=BK)
def brace(d, x, sc, fb=None):
    fb = FB if fb is None else fb; a, b, S = sp(x, fb, sc, 450 + 65, 960); d.rounded_rectangle((a - 70 * S, b - 70 * S, a + 70 * S, b + 90 * S), int(20 * S), fill=(40, 40, 46), outline=BK, width=max(2, int(5 * S))); d.ellipse((a - 26 * S, b - 10 * S, a + 26 * S, b + 40 * S), fill=(150, 150, 160))
def TK(img, x, sc=0.6, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'tk', x, sc, fb=fb, **kw); brace(d, x, sc, fb); hx, hy, S = sp(x, fb, sc, 450, 330)
    for s_ in (-1, 1): d.polygon([(hx + s_ * 170 * S, hy - 40 * S), (hx + s_ * 215 * S, hy + 10 * S), (hx + s_ * 200 * S, hy + 150 * S), (hx + s_ * 170 * S, hy + 100 * S)], fill=TH)
    return d
def ML(img, x, sc=0.6, gear=0, splat=False, **kw):
    d = P(img, 'ml', x, sc, **kw); hx, hy, S = sp(x, FB, sc, 450, 330)
    d.arc((hx - 215 * S, hy - 220 * S, hx + 215 * S, hy + 80 * S), 190, 350, fill=(30, 30, 30), width=max(4, int(20 * S))); d.rounded_rectangle((hx - 240 * S, hy - 40 * S, hx - 180 * S, hy + 60 * S), int(18 * S), fill=(30, 30, 30))
    if gear >= 1: a, b, _ = sp(x, FB, sc, 300, 560); c_, e, _ = sp(x, FB, sc, 600, 1000); d.polygon([(a, b), (c_, b), (c_ + 40 * S, e), (a - 40 * S, e)], fill=(RN[0], RN[1], RN[2]), outline=BK)
    if gear >= 2: [d.rounded_rectangle((hx + s_ * 84 * S - 78 * S, hy - 46 * S, hx + s_ * 84 * S + 78 * S, hy + 72 * S), int(34 * S), outline=(30, 120, 220), width=max(6, int(16 * S))) for s_ in (-1, 1)]
    if gear >= 3: d.chord((hx - 230 * S, hy - 250 * S, hx + 230 * S, hy + 40 * S), 180, 360, fill=RN, outline=BK)
    if splat: [d.ellipse((hx + a * S - r * S, hy + b * S - r * S, hx + a * S + r * S, hy + b * S + r * S), fill=PO) for a, b, r in ((-150, -150, 50), (-100, -190, 34), (-190, -100, 30))]
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = TK(img, 300, 0.58, mouth='smug', arm_up=t > 2); d = ML(img, 820, 0.54, splat=t > 3, mouth='o' if t > 3 else 'flat', eyes='wide' if t > 3 else 'normal'); bagd(d, 300 + min(1, max(0, t - 2) / 1) * 500, 1120, 1.0) if 2 < t < 3 else None; label(d, "TUCKER KRAFT", WHITE, 880, 90)
    elif k == 'hurt': n = int(t >= T(2)); d = TK(img, 540, 0.62, mouth='flat'); label(d, ["THE WEEK HE GOT HURT", "STUCK ON THE SIDELINE"][n], WHITE, 880, 88)
    elif k == 'hate':
        n = sum(t >= T(i) for i in (4, 5)); d = TK(img, 380, 0.58, mouth='flat', eyes='angry')
        if n == 1: d.line((620, 1300, 680, 1800), fill=(170, 170, 180), width=16); d.line((780, 1300, 720, 1800), fill=(170, 170, 180), width=16); d.rounded_rectangle((600, 1280, 800, 1320), 12, fill=(60, 60, 70))
        if n == 2: d.rounded_rectangle((600, 1660, 920, 1730), 20, fill=(200, 40, 50), outline=BK, width=6); [d.ellipse((x - 30, 1720, x + 30, 1780), fill=BK) for x in (640, 880)]; d.line((900, 1660, 880, 1400), fill=(150, 150, 160), width=12)
        label(d, ["HATED WATCHING", "HATED THE CRUTCHES", "HATED THE SCOOTER"][n], WHITE, 880, 88)
    elif k == 'punt': d = TK(img, 300, 0.56, mouth='yell', eyes='angry'); ball(img, 700 + 200 * u / 4, 1000 - 100 * u / 4, 1.0, 40); d = ImageDraw.Draw(img); counter(d, "4TH AND 1: PUNT", (255, 110, 110), 860, 640)
    elif k == 'bag': d = TK(img, 400, 0.6, mouth='smug', arm_up=u > 1.5); a, b, S = sp(400, FB, .6, 660, 330); bagd(d, a + 20, b - 120 if u > 1.5 else 1450, 1.1); label(d, "A LITTLE BAG", WHITE, 880, 92)
    elif k == 'splat': n = int(t >= T(9)); d = ML(img, 600, 0.64, splat=True, mouth='o', eyes='wide'); burst(d, 330, 1100, 1.6, "SPLAT") if not n else label(d, "RIGHT ON THE HEADSET", WHITE, 880, 86)
    elif k == 'turn': n = int(t >= T(11)); d = ML(img, 300, 0.56, splat=True, mouth='flat', eyes='side_r'); d = TK(img, 800, 0.54, mouth='smug', arm_up=bool(n)); bubble(d, 760, 985, 540, 100, "GO FOR IT NEXT TIME", 50) if n else label(d, "HE TURNED AROUND SLOWLY", WHITE, 880, 82)
    elif k == 'sys': n = sum(t >= T(i) for i in (13, 14, 15)); d = ML(img, 540, 0.6, splat=n >= 1, mouth='o', eyes='wide'); label(d, ["IT BECAME A SYSTEM", "BAD PLAY CALL: SPLAT", "MISSED FIELD GOAL: SPLAT", "TIMEOUT WASTED: DOUBLE SPLAT"][n], WHITE, 880, 76)
    elif k == 'gear': n = sum(t >= T(i) for i in (17, 18)) + 1; d = ML(img, 540, 0.64, gear=n, mouth='flat'); label(d, ["", "A PONCHO", "GOGGLES", "A FULL RAIN SUIT"][n], WHITE, 880, 92)
    elif k == 'hide': n = int(t >= T(20)); d = P(img, 'tr', 300, 0.56, mouth='o' if n else 'yell', eyes='side_r'); d = TK(img, 800, 0.56, mouth='smug'); (bagd(d, 830, 1560, .6) if n else None); label(d, ["TAKE THE BAGS AWAY", "HIDDEN IN THE KNEE BRACE"][n], WHITE, 880, 82)
    elif k == 'better': n = int(t >= T(22)); d = ML(img, 300, 0.56, gear=1, mouth='smug' if n else 'o'); d.rectangle((560, 1140, 1020, 1560), fill=WHITE, outline=BK, width=10); text(d, (790, 1210), "PLAY CALL", F(FA, 56), fill=BK, stroke=0); text(d, (790, 1380), "GO FOR IT" if n else "???", F(FL, 70), fill=(30, 140, 60), stroke=0); label(d, "STAY CLEAN" if n else "SOMETHING STRANGE", WHITE, 880, 90)
    elif k == 'win': n = int(t >= T(24)); d = P(img, 'p1', 330, 0.56, mouth='laugh', arm_up=True); d = TK(img, 800, 0.54, mouth='laugh', arm_up=True); counter(d, ["GO FOR IT EVERY 4TH DOWN", "3 STRAIGHT WINS"][n], (120, 230, 120), 860, 760)
    elif k == 'fans':
        for x in (180, 540, 900): P(img, 'fan', x, 0.46, mouth='laugh'); d = ImageDraw.Draw(img); a, b, _ = sp(x, FB, .46, 300, 560); c_, e, S = sp(x, FB, .46, 600, 1000); d.polygon([(a, b), (c_, b), (c_ + 30 * S, e), (a - 30 * S, e)], fill=RN, outline=BK)
        label(d, "PONCHOS FOR EVERYBODY", WHITE, 880, 84)
    elif k == 'outro': d = TK(img, 320, 0.54, mouth='smug'); bagd(d, 560, 1660, .9); vote2(d, "BEST COORDINATOR IN GREEN BAY?", "YES", "NO")
