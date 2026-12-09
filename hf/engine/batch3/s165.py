T = lambda i: SENT[i][0]
SXB = (0, 107, 182); SXR = (237, 23, 76); BK = (20, 20, 20); LBS = (110, 72, 50)
CHARS['lb'] = player('', LBS, SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(25, 20, 16), style='short', beard='full', trim=SXR)
CHARS['je'] = player('21', (78, 50, 35), SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=SXR)
CHARS['tm'] = player('0', (100, 66, 46), SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(20, 15, 10), style='short', beard='mustache', trim=SXR)
CHARS['vj'] = player('', (95, 62, 44), SXB, numcol=WHITE, stroke=SXR, pants=SXB, hair=(20, 15, 10), style='short', trim=SXR)
CHARS['co'] = coach((235, 205, 185), (30, 35, 50), hair=(150, 150, 155), style='balding', pants=(30, 35, 50))
CHARS['rep'] = civ((235, 200, 175), hair=(90, 60, 30), style='short', outfit='shirt')
for _k in ('lb', 'je', 'tm', 'vj'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='COMRADE LEBRON'), dict(k='signs', t=T(1), title='SEASON 24'), dict(k='book', t=T(2), title='THE BOOK'),
 dict(k='every', t=T(6), title='EVERY BREAK'), dict(k='maxey', t=T(9), title='BOOK REPORT'), dict(k='notes', t=T(10), title='THE TRANSFORMATION'),
 dict(k='play', t=T(13), title='THE PLAY'), dict(k='club', t=T(14), title='BOOK CLUB'), dict(k='poets', t=T(17), title='POSTGAME'),
 dict(k='pod', t=T(18), title='THE PODCAST'), dict(k='lib', t=T(19), title='AKRON'), dict(k='court', t=T(20), title='ON THE COURT'),
 dict(k='xmas', t=T(22), title='BY CHRISTMAS'), dict(k='outro', t=T(23), title='YOU DECIDE')]
CT = court(SXB, SXR, name='PHILADELPHIA'); LR = lockerroom(SXB)
BG = {s['k']: (LR if s['k'] in ('maxey', 'play', 'club', 'lib', 'pod') else CT) for s in SCENES}
def book(d, x, y, s=1.0, col=(150, 30, 30)):
    d.rectangle((x - 70 * s, y - 50 * s, x + 70 * s, y + 50 * s), fill=col, outline=BK, width=max(3, int(4 * s))); d.line((x, y - 50 * s, x, y + 50 * s), fill=BK, width=max(2, int(3 * s)))
    d.rectangle((x - 60 * s, y - 40 * s, x - 6 * s, y + 40 * s), fill=(245, 235, 210)); d.rectangle((x + 6 * s, y - 40 * s, x + 60 * s, y + 40 * s), fill=(245, 235, 210))
    for i in range(4): d.line((x - 52 * s, y - 25 * s + i * 16 * s, x - 14 * s, y - 25 * s + i * 16 * s), fill=(120, 110, 100), width=2); d.line((x + 14 * s, y - 25 * s + i * 16 * s, x + 52 * s, y - 25 * s + i * 16 * s), fill=(120, 110, 100), width=2)
def ushanka(d, x, fb, sc):
    hx, hy, S = sp(x, fb, sc, 450, 150); d.chord((hx - 190 * S, hy - 130 * S, hx + 190 * S, hy + 120 * S), 180, 360, fill=(110, 80, 55), outline=BK, width=4)
    d.rounded_rectangle((hx - 200 * S, hy - 10 * S, hx + 200 * S, hy + 45 * S), int(20 * S), fill=(150, 115, 80), outline=BK, width=3)
    for s2 in (-1, 1): d.rounded_rectangle((hx + s2 * 200 * S - 45 * S, hy + 20 * S, hx + s2 * 200 * S + 45 * S, hy + 190 * S), int(30 * S), fill=(150, 115, 80), outline=BK, width=3)
def scarf(d, x, fb, sc):
    cx, cy, S = sp(x, fb, sc, 450, 520); d.rounded_rectangle((cx - 140 * S, cy - 30 * S, cx + 140 * S, cy + 30 * S), int(20 * S), fill=(180, 30, 40), outline=BK, width=3); d.rectangle((cx + 40 * S, cy, cx + 95 * S, cy + 220 * S), fill=(180, 30, 40), outline=BK, width=3)
def LB(img, x, sc=0.62, fb=None, hat=False, scf=False, bk=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'lb', x, sc, fb=fb, **kw)
    if scf: scarf(d, x, fb, sc)
    if hat: ushanka(d, x, fb, sc)
    if bk: bx, by = sp(x, fb, sc, 450, 760)[:2]; book(d, bx, by, sc * 1.6)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = LB(img, 540, 0.64, hat=True, scf=True, bk=True, mouth='smug'); label(d, "LEBRON. SOVIET LITERATURE.", WHITE, 880, 76)
    elif k == 'signs':
        d = LB(img, 540, 0.62, mouth='smile', arm_up=True); counter(d, "SIXERS. SEASON 24.", (255, 200, 60), 900)
    elif k == 'book':
        d.rectangle((60, 1700, 1020, 1760), fill=SXR, outline=BK, width=6); d = LB(img, 540, 0.58, fb=1800, bk=t >= T(4), mouth='o' if t < T(4) else 'flat')
        if t < T(4): book(d, 780, 1640, 1.0)
        lab = ["A BOOK ON HIS CHAIR", "THE TITLE: IN RUSSIAN", "HE OPENED IT ANYWAY", "CHAPTER FOUR BY THE END"][sum(t >= T(i) for i in (3, 4, 5))]; label(d, lab, WHITE, 880, 78)
    elif k == 'every':
        d = LB(img, 540, 0.62, bk=True, mouth='flat'); label(d, ["NEVER WITHOUT A BOOK", "TIMEOUTS: READING", "FREE THROWS: READING"][sum(t >= T(i) for i in (7, 8))], WHITE, 880, 80)
    elif k == 'maxey':
        d = P(img, 'tm', 780, 0.56, mouth='o', eyes='wide'); d = LB(img, 320, 0.6, bk=True, mouth='yell', arm_up=True); bubble(d, 320, 990, 520, 110, "FACTORY WORKERS\nOF 1922...", 46)
    elif k == 'notes':
        lab = ["NOTES IN THE MARGINS", "A FUR HAT AT SHOOTAROUND", "\"COMRADE EMBIID\""][sum(t >= T(i) for i in (11, 12))]
        if t < T(12): d = LB(img, 540, 0.62, hat=t >= T(11), bk=True, mouth='smug')
        else: d = P(img, 'je', 780, 0.58, mouth='o', eyes='wide'); d = LB(img, 320, 0.58, hat=True, mouth='smile', arm_up=True)
        label(d, lab, WHITE, 880, 76)
    elif k == 'play':
        d.rounded_rectangle((620, 1080, 1000, 1400), 10, fill=WHITE, outline=BK, width=6)
        for i in range(3): d.ellipse((680 + i * 100, 1180, 720 + i * 100, 1220), outline=BK, width=4)
        d = P(img, 'co', 820, 0.5, fb=1900, mouth='o'); d = LB(img, 300, 0.58, hat=True, mouth='yell', arm_up=True); bubble(d, 300, 990, 520, 110, "WHO OWNS THE MEANS\nOF PRODUCTION?", 40)
    elif k == 'club':
        if t < T(15): [P(img, k2, x, 0.46, fb=1880, mouth='smile') for k2, x in (('tm', 180), ('je', 540), ('vj', 900))]; d = ImageDraw.Draw(img); [book(d, *sp(x, 1880, 0.46, 450, 760)[:2], 0.7) for x in (180, 540, 900)]; label(d, "SIXERS BOOK CLUB", WHITE, 880, 90)
        elif t < T(16): d = P(img, 'je', 540, 0.62, mouth='o', eyes='closed') if False else P(img, 'je', 540, 0.62, mouth='o'); book(d, 700, 1450, 1.0); text(d, (760, 1100), "Z z z", F(FA, 80), fill=WHITE, stroke=5); label(d, "EMBIID: ONE CHAPTER, ASLEEP", WHITE, 880, 70)
        else: d = P(img, 'vj', 540, 0.62, mouth='flat'); book(d, 760, 1450, 1.1, (40, 80, 160)); label(d, "VJ'S RUSSIAN DICTIONARY", WHITE, 880, 78)
    elif k == 'poets':
        d = P(img, 'rep', 800, 0.5, fb=1900, mouth='o', eyes='wide'); d = LB(img, 320, 0.6, hat=True, scf=True, mouth='yell'); label(d, "QUOTING OLD POETS. NOBODY GETS IT.", WHITE, 880, 60)
    elif k == 'pod':
        d.line((780, 1300, 780, 1600), fill=BK, width=12); d.rounded_rectangle((740, 1180, 820, 1320), 40, fill=(80, 80, 90), outline=BK, width=5)
        d = LB(img, 380, 0.6, hat=True, mouth='yell'); label(d, "PODCAST: MIND THE STEPPES", WHITE, 880, 72)
    elif k == 'lib':
        for i in range(6): d.rectangle((150 + i * 130, 1300, 250 + i * 130, 1700), fill=(120, 80, 50), outline=BK, width=4); [book(d, 200 + i * 130, 1360 + j * 110, 0.6, [(150, 30, 30), (40, 80, 160), (60, 120, 60)][j % 3]) for j in range(3)]
        label(d, "AN AKRON LIBRARY: COLLECTIVE FARMS", WHITE, 880, 60)
    elif k == 'court':
        d = LB(img, 540, 0.62, scf=True, mouth='laugh', arm_up=t >= T(21))
        if t < T(21): label(d, "NOTHING CHANGED", WHITE, 880, 90)
        else: counter(d, "30 A NIGHT. IN A SCARF.", (255, 200, 60), 900)
    elif k == 'xmas':
        if t < T(22) + 4.5: d = LB(img, 540, 0.62, hat=True, bk=True, mouth='smug'); counter(d, "41 BOOKS. 41 YEARS.", (255, 200, 60), 900)
        else: board(d, [("LOCKER ROOM SMELL:", WHITE), ("OLD PAPER + BORSCHT", (200, 60, 80))], 1000)
    elif k == 'outro':
        d = LB(img, 540, 0.6, hat=True, scf=True, bk=True, mouth='smug'); vote2(d, "IS THERE ANYTHING LEBRON CAN'T DO?", "YES", "NO")
