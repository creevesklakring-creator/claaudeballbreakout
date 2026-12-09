T = lambda i: SENT[i][0]
WB = (29, 66, 138); WG = (255, 199, 44); BK = (20, 20, 20); GRN = (60, 190, 90)
CHARS['mb'] = coach((240, 210, 190), (40, 110, 220), hair=(110, 75, 45), style='swoop', beard='full', pants=(40, 40, 50))
CHARS['dg'] = player('23', (95, 62, 42), WB, numcol=WG, stroke=BK, pants=WB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=WG)
CHARS['sk'] = coach((238, 208, 190), (40, 45, 60), hair=(205, 205, 205), style='short', pants=(40, 40, 50))
CHARS['fan'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='shirt')
CHARS['dg']['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE MRBEAST CHALLENGE'), dict(k='idea', t=T(1), title='THE VIDEO'), dict(k='deal', t=T(3), title='THE DEAL'),
 dict(k='q1', t=T(5), title='FIRST QUARTER'), dict(k='q2', t=T(9), title='SECOND QUARTER'), dict(k='half', t=T(13), title='HALFTIME'),
 dict(k='args', t=T(14), title='ON PURPOSE'), dict(k='fan', t=T(19), title='THE FAN'), dict(k='sell', t=T(22), title='MRBEAST'),
 dict(k='kerr', t=T(25), title='STEVE KERR'), dict(k='car', t=T(26), title='BY CHRISTMAS'), dict(k='lambo', t=T(27), title='THANK YOU'), dict(k='outro', t=T(28), title='YOU DECIDE')]
CT = court(WB, WG, name='GOLDEN STATE')
def lot():
    im = grad((150, 190, 230), (200, 220, 240)); d = ImageDraw.Draw(im); d.rectangle((0, 1500, W, H), fill=(90, 90, 95))
    for x in range(60, W, 220): d.rectangle((x, 1600, x + 12, 1900), fill=(240, 240, 240))
    return im
LOT = lot(); BG = {s['k']: (LOT if s['k'] in ('car', 'fan', 'sell') else CT) for s in SCENES}
def cash(d, x, y, n=1, s=1.0):
    for i in range(n): d.rounded_rectangle((x - 70 * s, y - i * 28 * s - 20 * s, x + 70 * s, y - i * 28 * s + 10 * s), 6, fill=(110, 190, 110), outline=(40, 100, 40), width=3)
def house(d, x, y, s=1.0, col=(230, 200, 160)):
    d.rectangle((x - 140 * s, y - 180 * s, x + 140 * s, y), fill=col, outline=BK, width=5); d.polygon([(x - 170 * s, y - 180 * s), (x, y - 300 * s), (x + 170 * s, y - 180 * s)], fill=(160, 60, 50), outline=BK)
    d.rectangle((x - 30 * s, y - 100 * s, x + 30 * s, y), fill=(110, 70, 40), outline=BK, width=3)
def car(d, x, y, col, s=1.0, sport=False):
    if sport: d.polygon([(x - 220 * s, y), (x - 160 * s, y - 70 * s), (x + 60 * s, y - 90 * s), (x + 220 * s, y - 30 * s), (x + 220 * s, y)], fill=col, outline=BK)
    else: d.rounded_rectangle((x - 200 * s, y - 90 * s, x + 200 * s, y), int(24 * s), fill=col, outline=BK, width=5); d.rounded_rectangle((x - 120 * s, y - 170 * s, x + 120 * s, y - 80 * s), int(24 * s), fill=col, outline=BK, width=5); d.rectangle((x - 100 * s, y - 155 * s, x + 100 * s, y - 95 * s), fill=(180, 210, 230))
    for wx in (-130, 130): d.ellipse((x + wx * s - 40 * s, y - 40 * s, x + wx * s + 40 * s, y + 40 * s), fill=BK)
def tech(d, x=540, y=1150): burst(d, x, y, 1.2, "TECHNICAL")
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'mb', 300, 0.58, mouth='o', eyes='wide'); d = P(img, 'dg', 780, 0.6, mouth='yell', arm_up=True); label(d, "$1,000,000 PER TECHNICAL", (120, 230, 120), 880, 74)
    elif k == 'idea':
        d = P(img, 'mb', 540, 0.62, mouth='smile', arm_up=True)
        label(d, "A VIDEO IDEA" if t < T(2) else "ONE RANDOM WARRIORS FAN", WHITE, 880, 84)
    elif k == 'deal':
        d = P(img, 'mb', 300, 0.56, mouth='smile'); d = P(img, 'fan', 780, 0.54, mouth='o', eyes='wide')
        if t < T(4): board(d, [("EVERY DRAYMOND TECH", WHITE), ("= $1,000,000", (120, 230, 120))], 900)
        else: bubble(d, 300, 990, 460, 110, "A FEW MILLION,\nTOPS.", 50)
    elif k in ('q1', 'q2'):
        b = T(5) if k == 'q1' else T(9); n = 1 if k == 'q1' else 2
        d = P(img, 'dg', 420, 0.6, mouth='yell', arm_up=True); d = P(img, 'ref', 860, 0.5, fb=1880, mouth='o')
        if t >= b + (T(7) - T(5) if k == 'q1' else T(11) - T(9)): tech(d, 860, 1620); cash(d, 860, 1780, n * 2, 1.0); counter(d, f"FAN: ${n},000,000", (120, 230, 120), 900)
        else: label(d, "YELLS AT A REF" if k == 'q1' else "CLAPS IN A REF'S FACE", WHITE, 880, 80)
    elif k == 'half':
        d = P(img, 'dg', 540, 0.62, mouth='smug'); bubble(d, 540, 990, 560, 110, "WAIT... A MILLION\nPER TECH?", 48)
    elif k == 'args':
        lab = ["TECHNICALS ON PURPOSE", "ARGUES CALLS IN HIS FAVOR", "ARGUES WITH THE TABLE", "ARGUES WITH THE MASCOT", "TECH DURING THE ANTHEM"][sum(t >= T(i) for i in (15, 16, 17, 18))]
        d = P(img, 'dg', 540, 0.62, mouth='yell', arm_up=True); label(d, lab, WHITE, 880, 72)
        if int(t * 2) % 2: tech(d, 820, 1500)
    elif k == 'fan':
        if t < T(20): d = P(img, 'fan', 540, 0.6, mouth='laugh', arm_up=True); label(d, "THE FAN QUITS HIS JOB", WHITE, 880, 84)
        else: house(d, 300, 1500, 1.1); house(d, 780, 1500, 1.1, (200, 220, 240)) if t >= T(21) else None; d = P(img, 'fan', 540, 0.42, fb=1900, mouth='laugh'); label(d, "THEN THE HOUSE NEXT DOOR" if t >= T(21) else "BUYS A HOUSE", WHITE, 880, 80)
    elif k == 'sell':
        d = P(img, 'mb', 540, 0.6, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.6, t)
        board(d, [("SOLD:", (255, 120, 100)), (["CHOCOLATE CO.", "BURGER CO.", "THE STUDIO"][sum(t >= T(i) for i in (23, 24))], WHITE)], 900)
    elif k == 'kerr':
        d = P(img, 'sk', 300, 0.56, mouth='yell', arm_up=True); d = P(img, 'dg', 780, 0.6, mouth='smug'); bubble(d, 780, 990, 460, 110, "IT'S FOR\nTHE PEOPLE.", 50)
    elif k == 'car':
        s_ = 2.0; tmp = img.copy(); hy0 = sp(540, 0, 0.4, 450, 250)[1]; P(tmp, 'mb', 540, 0.4, fb=int(1840 - 125 * s_ - hy0 - 45), mouth='sad' if False else 'flat')
        car(d, 540, 1840, (150, 150, 160), s_); box = (int(540 - 100 * s_), int(1840 - 155 * s_), int(540 + 100 * s_), int(1840 - 95 * s_)); img.paste(tmp.crop(box), box[:2]); d = ImageDraw.Draw(img)
        label(d, "MRBEAST LIVES IN A HONDA CIVIC", WHITE, 880, 68); text(d, (540, 1060), "I SURVIVED 7 DAYS IN MY CAR", F(FA, 52), fill=WHITE, stroke=6)
    elif k == 'lambo':
        car(d, 540, 1820, (255, 200, 30), 1.4, sport=True); d = P(img, 'dg', 280, 0.5, fb=1720, mouth='laugh', arm_up=True); d = P(img, 'fan', 800, 0.46, fb=1720, mouth='laugh'); label(d, "A LAMBO FOR DRAYMOND", WHITE, 880, 84)
    elif k == 'outro':
        d = P(img, 'dg', 540, 0.6, mouth='smug', arm_up=True); vote2(d, "TECHS TO BANKRUPT ELON?", "1,000", "INFINITE")
