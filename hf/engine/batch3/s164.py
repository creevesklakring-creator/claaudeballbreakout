T = lambda i: SENT[i][0]
HT = (0, 120, 140); HP = (29, 17, 96); BK = (20, 20, 20); BMS = (120, 80, 56); PEE = (245, 220, 60)
CHARS['bm'] = player('24', BMS, HT, numcol=WHITE, stroke=HP, pants=HT, hair=(20, 15, 10), style='short', beard='mustache', trim=HP)
CHARS['cl'] = coach((100, 66, 46), HP, hair=(20, 15, 10), style='bald', beard='full', pants=(40, 40, 50))
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['sco'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
CHARS['op'] = player('8', (200, 150, 110), (180, 20, 40), numcol=WHITE, stroke=BK, pants=(180, 20, 40), hair=(25, 18, 12), style='short')
for _k in ('bm', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE SCORER\'S TABLE'), dict(k='deal', t=T(1), title='CHARLOTTE'), dict(k='foul', t=T(3), title='TICKY TACK'),
 dict(k='pee', t=T(4), title='THE TABLE'), dict(k='after', t=T(7), title='THE AFTERMATH'), dict(k='every', t=T(10), title='EVERY FOUL'),
 dict(k='lee', t=T(17), title='CHARLES LEE'), dict(k='gear', t=T(18), title='NEW GEAR'), dict(k='refs', t=T(20), title='THE REFEREES'),
 dict(k='hack', t=T(21), title='ON PURPOSE'), dict(k='letter', t=T(26), title='THE LEAGUE OFFICE'), dict(k='35', t=T(27), title='THE BULLS'),
 dict(k='xmas', t=T(28), title='BY CHRISTMAS'), dict(k='outro', t=T(29), title='YOU DECIDE')]
CT = court(HT, HP, name='CHARLOTTE'); BG = {s['k']: CT for s in SCENES}
def table(d, y=1600, plastic=False):
    d.rectangle((440, y, 1060, y + 140), fill=(170, 200, 220) if plastic else (40, 40, 50), outline=BK, width=6); text(d, (750, y + 70), "SCORER'S TABLE", F(FA, 40), fill=WHITE if not plastic else BK, stroke=0)
def puddle(d, x, y, w=160): d.ellipse((x - w, y - 24, x + w, y + 24), fill=PEE, outline=(200, 170, 30), width=3)
def stream(d, x0, y0, x1, y1, t):
    pts = [(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - math.sin(q * math.pi) * 120) for q in [i / 12 for i in range(13)]]
    d.line(pts, fill=PEE, width=12)
    for i in range(4): q = ((t * 3 + i * 0.25) % 1); d.ellipse((x0 + (x1 - x0) * q - 8, y0 + (y1 - y0) * q - math.sin(q * math.pi) * 120 - 8, x0 + (x1 - x0) * q + 8, y0 + (y1 - y0) * q - math.sin(q * math.pi) * 120 + 8), fill=(255, 240, 120))
def peeing(img, t, x=320):
    d = ImageDraw.Draw(img); table(d); backview(img, 'bm', x, FB, 0.6, t); d = ImageDraw.Draw(img); twists_top(d, x, FB, 0.6)
    hx, hy = sp(x, FB, 0.6, 520, 900)[:2]; stream(d, hx, hy, 700, 1590, t); puddle(d, 700, 1600, 140); return d
def refP(img, x, sc=0.54, fb=1880, **kw):
    d = P(img, 'ref', x, sc, fb=fb, **kw); cx, cy, S = sp(x, fb, sc, 450, 640)
    for i in range(-3, 4): d.rectangle((cx + i * 28 * S - 7 * S, cy - 90 * S, cx + i * 28 * S + 7 * S, cy + 140 * S), fill=BK)
    return d
def BM(img, x, sc=0.62, fb=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'bm', x, sc, fb=fb, **kw); twists_top(d, x, fb, sc); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = peeing(img, t); label(d, "EVERY FOUL. THE SCORER'S TABLE.", WHITE, 880, 66)
    elif k == 'deal':
        d = BM(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "5 YEARS. $209 MILLION.", (80, 230, 120), 900)
    elif k == 'foul':
        d = refP(img, 780, mouth='yell', arm_up=True); d = BM(img, 320, 0.6, mouth='o', eyes='wide'); burst(d, 560, 1100, 1.2, "FOUL")
    elif k == 'pee':
        if t < T(6): d = BM(img, 540, 0.62, mouth='flat'); label(d, "DID NOT ARGUE" if t < T(5) else "DID NOT COMPLAIN", WHITE, 880, 90)
        else: d = peeing(img, t); label(d, "BACK TO THE CROWD...", WHITE, 880, 84)
    elif k == 'after':
        table(d); puddle(d, 750, 1600, 220); d = P(img, 'sco', 760, 0.44, fb=1620, mouth='o', eyes='wide')
        if t >= T(8):
            for i in range(3): px = 540 + i * 160 + math.sin(t * 2 + i) * 30; py = 1300 - ((t - T(8)) * 60 + i * 40) % 200; d.rectangle((px - 50, py - 35, px + 50, py + 35), fill=WHITE, outline=BK, width=3)
        lab = ["THE SCOREKEEPER FROZE", "STAT SHEETS FLOAT AWAY", "THE BUZZER SHORTS OUT"][sum(t >= T(i) for i in (8, 9))]; label(d, lab, WHITE, 880, 78)
        if t >= T(9) and int(t * 6) % 2: burst(d, 300, 1300, 1.0, "BZZT")
    elif k == 'every':
        if t < T(11): table(d); puddle(d, 750, 1600); label(d, "EVERY FOUL: A YELLOW PUDDLE", WHITE, 880, 70)
        else:
            q = [(11, "REACH IN FOUL?"), (13, "BLOCKING FOUL?"), (15, "OFFENSIVE FOUL?")]; cur = [s for i, s in q if t >= T(i)][-1]
            n = sum(t >= T(i) for i in (12, 14, 16)); [puddle(d, 200 + i * 340, 1700, 130) for i in range(n)]
            label(d, cur, WHITE, 880, 90)
            if any(T(i) <= t < T(i) + 1 for i in (12, 14)): burst(d, 540, 1150, 1.2, "SPLASH")
            elif t >= T(16): d = BM(img, 540, 0.5, fb=1880, mouth='smug'); label(d, "DIDN'T EVEN WALK OVER", WHITE, 1060, 60)
    elif k == 'lee':
        d = P(img, 'cl', 300, 0.56, mouth='yell', arm_up=True); d = BM(img, 780, 0.58, mouth='smug'); d.rounded_rectangle((900, 1250, 970, 1420), 12, fill=(120, 190, 240), outline=BK, width=4)
        if t > T(17) + 2.0: bubble(d, 780, 990, 440, 110, "JUST STAYING\nHYDRATED.", 48)
        else: label(d, "COACH LEE BEGS", WHITE, 880, 90)
    elif k == 'gear':
        if t < T(19): table(d, plastic=True); label(d, "A PLASTIC SCORER'S TABLE", WHITE, 880, 76)
        else:
            table(d); P(img, 'sco', 760, 0.44, fb=1620, mouth='flat'); d = ImageDraw.Draw(img); hx, hy, S = sp(760, 1620, 0.44, 450, 300)
            d.rounded_rectangle((hx - 120 * S, hy - 40 * S, hx + 120 * S, hy + 40 * S), 20, outline=(60, 160, 220), width=8); label(d, "RAIN BOOTS. SWIM GOGGLES.", WHITE, 880, 76)
    elif k == 'refs':
        d = refP(img, 540, 0.62, fb=FB, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.62, t); label(d, "REFS STOP CALLING FOULS", WHITE, 880, 78)
    elif k == 'hack':
        d = P(img, 'op', 760, 0.56, mouth='o', eyes='wide', angle=-12 if t >= T(23) else 0); d = BM(img, 330, 0.6, mouth='smug', arm_up=True)
        lab = ["FOULING ON PURPOSE", "HACKED", "SHOVED", "HELD JERSEYS", "NOTHING."][sum(t >= T(i) for i in (22, 23, 24, 25))]; label(d, lab, WHITE, 880, 90)
    elif k == 'letter':
        d.rounded_rectangle((600, 1350, 900, 1600), 8, fill=WHITE, outline=BK, width=6); text(d, (750, 1420), "NBA", F(FA, 50), fill=BK, stroke=0); puddle(d, 750, 1650, 180)
        d = BM(img, 300, 0.56, mouth='smug'); label(d, "THE LEAGUE'S LETTER. PEED ON.", WHITE, 880, 68)
    elif k == '35':
        d = BM(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "35 POINTS VS THE BULLS", (80, 230, 120), 900)
    elif k == 'xmas':
        if t < T(28) + 3.2: d = BM(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "FEWEST FOULS IN THE NBA", (80, 230, 120), 900)
        else: board(d, [("SPECTRUM CENTER:", WHITE), ("GAS STATION BATHROOM", PEE)], 1000)
    elif k == 'outro':
        d = BM(img, 540, 0.6, mouth='smug'); d.rounded_rectangle((780, 1200, 900, 1500), 16, fill=(120, 190, 240), outline=BK, width=5); vote2(d, "GALLON OF WATER BEFORE EVERY GAME?", "YES", "NO")
