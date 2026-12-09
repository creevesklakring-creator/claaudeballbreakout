T = lambda i: SENT[i][0]
NV = (0, 34, 68); PR = (198, 12, 48); PS = (176, 183, 188); BK = (20, 20, 20)
CHARS['dm'] = player('10', (238, 205, 185), NV, numcol=WHITE, stroke=PR, pants=PS, hair=(150, 115, 70), style='swoop', trim=PR)
CHARS['mv'] = coach((235, 195, 170), NV, hair=(110, 95, 80), style='short', beard='stubble', pants=(60, 60, 70))
CHARS['lb'] = player('54', (95, 62, 44), (40, 40, 45), numcol=WHITE, stroke=BK, pants=(40, 40, 45), hair=(20, 15, 10), style='short', beard='full', big=True, trim=(120, 120, 125))
CHARS['sea'] = player('7', (200, 150, 110), (0, 34, 68), numcol=WHITE, stroke=(105, 190, 40), pants=(0, 34, 68), hair=(30, 22, 15), style='short', beard='full', big=True, trim=(105, 190, 40))
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE DRAKE MAYE SCHEDULE'), dict(k='real', t=T(1), title='REAL LIFE'), dict(k='line', t=T(3), title='EVERY WEEK'),
 dict(k='dm', t=T(9), title='DRAKE MAYE'), dict(k='hype', t=T(10), title='14 AND 3'), dict(k='away', t=T(13), title='NO MORE FETUSES'),
 dict(k='man', t=T(14), title='WEEK ONE'), dict(k='pick', t=T(18), title='PICK SIX'), dict(k='w2', t=T(21), title='WEEK TWO'), dict(k='w3', t=T(23), title='WEEK THREE'),
 dict(k='rec', t=T(24), title='ONE AND FOUR'), dict(k='sw', t=T(25), title='MIKE VRABEL'), dict(k='taste', t=T(26), title='THE REAL NUMBERS'),
 dict(k='sb', t=T(29), title='SUPER BOWL LX'), dict(k='outro', t=T(30), title='YOU DECIDE')]
FLD = stadium(NV, PR); BG = {s['k']: FLD for s in SCENES}
def fetus(d, x, y, s=1.0, t=0, tank=False):
    wob = math.sin(t * 6 + x) * 6 * s; y = y + wob
    if tank: d.rounded_rectangle((x - 110 * s, y - 120 * s, x + 110 * s, y + 90 * s), int(14 * s), fill=(170, 215, 240), outline=BK, width=max(2, int(5 * s)))
    d.pieslice((x - 80 * s, y - 70 * s, x + 80 * s, y + 70 * s), 30, 330, fill=(150, 175, 200), outline=BK, width=max(2, int(4 * s)))
    d.ellipse((x - 46 * s, y - 34 * s, x + 46 * s, y + 46 * s), fill=(215, 225, 235))
    d.polygon([(x - 70 * s, y + 30 * s), (x - 110 * s, y + 60 * s), (x - 60 * s, y + 70 * s)], fill=(150, 175, 200), outline=BK)
    d.polygon([(x + 10 * s, y + 50 * s), (x - 10 * s, y + 95 * s), (x + 35 * s, y + 70 * s)], fill=(150, 175, 200), outline=BK)
    d.ellipse((x + 18 * s, y - 40 * s, x + 50 * s, y - 8 * s), fill=WHITE, outline=BK, width=max(2, int(3 * s))); d.ellipse((x + 28 * s, y - 32 * s, x + 44 * s, y - 16 * s), fill=BK)
    d.chord((x - 60 * s, y - 100 * s, x + 60 * s, y - 10 * s), 180, 360, fill=(240, 120, 40), outline=BK, width=max(2, int(4 * s)))
    d.line((x + 40 * s, y - 50 * s, x + 75 * s, y - 50 * s), fill=BK, width=max(2, int(4 * s)))
def ball(d, x, y, s=1.0, ang=0):
    d.ellipse((x - 44 * s, y - 26 * s, x + 44 * s, y + 26 * s), fill=(140, 75, 35), outline=BK, width=4); d.line((x - 16 * s, y, x + 16 * s, y), fill=WHITE, width=4)
def tom(d, y=1000):
    board(d, [("THE NEXT", WHITE), ("TOM BRADY?", (255, 200, 60))], y)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'dm', 760, 0.58, mouth='smug'); [fetus(d, 160 + i * 190, 1760, 0.8, t) for i in range(3)]
        label(d, "WHAT IF THEY PLAYED REAL TEAMS?", WHITE, 880, 64)
    elif k == 'real':
        if t < T(2): [fetus(d, 200 + i * 220, 1700 - (i % 2) * 60, 1.0, t) for i in range(4)]; label(d, "BASICALLY WHAT HAPPENED", WHITE, 880, 80)
        else: counter(d, "EASIEST SCHEDULE SINCE 1999", (255, 200, 60), 950)
    elif k == 'line':
        d = P(img, 'mv', 200, 0.5, fb=1880, mouth='o' if t < T(5) else 'smug'); [fetus(d, 470 + (i % 3) * 200, 1500 + (i // 3) * 220, 0.75, t, tank=(i == 4 and t >= T(8))) for i in range(6)]
        lab = ["A BUNCH OF TINY BABY DOLPHINS", "LITTLE FLIPPERS", "TINY HELMETS", "CAN'T STAND UP", "CAN'T BREATHE AIR", "STILL IN A FISH TANK"][sum(t >= T(i) for i in (4, 5, 6, 7, 8))]
        label(d, lab, WHITE, 880, 70)
    elif k == 'dm':
        d = P(img, 'dm', 300, 0.58, mouth='laugh', arm_up=True); f = ((t - T(9)) * 0.8) % 1; ball(d, 400 + f * 600, 1150 - math.sin(f * math.pi) * 250)
        [fetus(d, 700 + i * 150, 1780, 0.6, t) for i in range(2)]; label(d, "NUMBER 10 THROWS DIMES", WHITE, 880, 84)
    elif k == 'hype':
        d = P(img, 'dm', 540, 0.6, mouth='laugh', arm_up=True)
        if t < T(11): counter(d, "14 AND 3", (80, 230, 120), 900)
        elif t < T(12): tom(d, 900)
        else: board(d, [("THE DRAKE MAYE", WHITE), ("SCHEDULE", (255, 200, 60))], 900)
    elif k == 'away':
        f = min(1, (t - T(13)) / 2.5); [fetus(d, 200 + i * 220 + f * 900, 1700, 1.0, t) for i in range(4)]; label(d, "TAKE THE FETUSES AWAY", WHITE, 880, 84)
    elif k == 'man':
        d = P(img, 'dm', 260, 0.52, fb=1880, mouth='flat' if t < T(18) else 'o'); d = P(img, 'lb', 760, 0.66, mouth='smug')
        lab = ["A GROWN MAN", "WITH LUNGS", "AND ARMS", "WHO CAN TACKLE"][sum(t >= T(i) for i in (15, 16, 17))]; label(d, lab, WHITE, 880, 90)
    elif k == 'pick':
        if t < T(19): d = P(img, 'dm', 540, 0.6, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.6, t); label(d, "DRAKE MAYE FREEZES", WHITE, 880, 84)
        elif t < T(20): d = P(img, 'dm', 260, 0.52, fb=1880, mouth='o', eyes='wide'); d = P(img, 'lb', 760, 0.62, mouth='laugh', arm_up=True); ball(d, 620 - (T(20) - t) * 100, 1150); label(d, "RIGHT TO HIM", WHITE, 880, 90)
        else: x = 300 + (t - T(20)) * 500; d = P(img, 'lb', min(900, x), 0.6, mouth='laugh', arm_up=True); speedlines(d, min(900, x) - 220, 1400, t); burst(d, 540, 1100, 1.3, "PICK SIX")
    elif k == 'w2':
        if t < T(22): d = P(img, 'dm', 540, 0.6, mouth='flat'); label(d, "ANOTHER REAL TEAM", WHITE, 880, 84)
        else:
            d = P(img, 'dm', 400, 0.56, fb=FB + 40, mouth='o', eyes='wide', angle=-70 if t < T(22) + 2.5 else 0); d = P(img, 'ref', 850, 0.5, fb=1880, mouth='flat')
            if t < T(22) + 2.5: counter(d, "SACKS: 5", (255, 120, 100), 900)
            else: bubble(d, 400, 990, 560, 110, "WHERE DID THE\nFLIPPERS GO?", 48)
    elif k == 'w3':
        d = P(img, 'dm', 400, 0.58, mouth='yell', arm_up=True); f = ((t - T(23)) * 0.7) % 1; ball(d, 500 + f * 500, 1250 - f * 500); fetus(d, 880, 1000, 0.6, t, tank=True); d.text((880, 1120), "?", font=F(FA, 70), fill=WHITE, anchor='mm')
        label(d, "PASSES INTO THE STANDS", WHITE, 880, 80)
    elif k == 'rec':
        d = P(img, 'dm', 540, 0.6, mouth='flat'); counter(d, "RECORD: 1 AND 4", (255, 120, 100), 900)
    elif k == 'sw':
        d = P(img, 'mv', 540, 0.6, mouth='yell'); hx, hy, S = sp(540, FB, 0.6, 600, 330); d.rounded_rectangle((hx, hy - 40 * S, hx + 50 * S, hy + 70 * S), 8, fill=BK)
        bubble(d, 540, 990, 560, 110, "SEA WORLD? ANY\nFREE AGENTS?", 46)
    elif k == 'taste':
        d = P(img, 'dm', 540, 0.58, mouth='flat')
        if t < T(27): label(d, "A LITTLE TASTE OF IT", WHITE, 880, 84)
        elif t < T(28): board(d, [("VS WINNING TEAMS", WHITE), ("1 AND 2", (255, 120, 100))], 900)
        else: counter(d, "AFC TITLE GAME: UNDER 100 YARDS", (255, 120, 100), 900)
    elif k == 'sb':
        d = P(img, 'dm', 280, 0.54, fb=1880, mouth='o', eyes='wide'); d = P(img, 'sea', 780, 0.62, mouth='laugh', arm_up=True)
        label(d, "SEAHAWKS WIN THE SUPER BOWL" if t < T(29) + 3.2 else "ZERO DOLPHIN FETUSES", WHITE, 880, 70)
    elif k == 'outro':
        d = P(img, 'dm', 760, 0.56, mouth='flat'); fetus(d, 300, 1700, 1.0, t, tank=True); vote2(d, "IS DRAKE MAYE GOOD WITHOUT FETUSES?", "YES", "NO")
