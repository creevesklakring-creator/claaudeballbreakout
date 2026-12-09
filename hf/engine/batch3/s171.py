T = lambda i: SENT[i][0]
RR = (206, 17, 65); BK = (20, 20, 20); JS = (196, 146, 108)
CHARS['jp'] = player('', JS, RR, numcol=WHITE, stroke=BK, pants=RR, hair=(35, 25, 18), style='short', beard='full', big=True, trim=BK)
CHARS['jps'] = coach(JS, (40, 40, 50), hair=(35, 25, 18), style='short', beard='full', pants=(40, 40, 50))
CHARS['law'] = civ((120, 80, 56), hair=(30, 25, 20), style='short', outfit='suit')
CHARS['ju1'] = civ((235, 205, 185), hair=(200, 200, 205), style='balding', outfit='robe')
CHARS['ju2'] = civ((110, 72, 50), hair=(40, 30, 25), style='short', outfit='robe')
CHARS['ju3'] = civ((225, 185, 155), hair=(120, 90, 60), style='swoop', outfit='robe')
CHARS['ref'] = civ((225, 190, 165), hair=(120, 90, 60), style='balding', outfit='ref')
CHARS['sen1'] = civ((235, 200, 175), hair=(200, 200, 205), style='balding', outfit='suit')
CHARS['sen2'] = civ((120, 80, 56), hair=(40, 30, 25), style='short', outfit='suit')
CHARS['fan'] = civ((200, 150, 110), hair=(40, 30, 20), style='short', outfit='shirt')
CHARS['jp']['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE RULING'), dict(k='ban', t=T(1), title='2024'), dict(k='idea', t=T(3), title='ONE LAST IDEA'),
 dict(k='court', t=T(5), title='THE SUPREME COURT'), dict(k='silent', t=T(8), title='THE JUSTICES'), dict(k='ruling', t=T(11), title='THE RULING'),
 dict(k='back', t=T(14), title='REINSTATED'), dict(k='g1', t=T(16), title='GAME ONE'), dict(k='g2', t=T(19), title='GAME TWO'),
 dict(k='arena', t=T(21), title='THE ARENA'), dict(k='cong', t=T(23), title='COURTSIDE'), dict(k='news', t=T(26), title='THE NEWSLETTER'),
 dict(k='xmas', t=T(28), title='BY CHRISTMAS'), dict(k='outro', t=T(29), title='YOU DECIDE')]
CT = court(RR, BK, name='TORONTO')
def SCOTUS():
    im = grad((235, 225, 205), (200, 185, 160)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(120, 80, 50))
    for i in range(6): d.rectangle((60 + i * 180, 820, 120 + i * 180, 1560), fill=(245, 240, 230), outline=(170, 160, 140), width=3)
    d.rectangle((0, 1400, W, 1560), fill=(100, 60, 35), outline=BK, width=4); return im
SC = SCOTUS()
BG = {s['k']: (SC if s['k'] in ('intro', 'idea', 'court', 'silent', 'ruling') else CT) for s in SCENES}
def gavel(d, x, y): d.line((x, y, x + 120, y - 60), fill=(110, 70, 40), width=14); d.rounded_rectangle((x + 90, y - 110, x + 170, y - 30), 12, fill=(110, 70, 40), outline=BK, width=4)
def capitol(d, x, y, s=1.0):
    d.rectangle((x - 200 * s, y - 80 * s, x + 200 * s, y), fill=WHITE, outline=BK, width=4); d.rectangle((x - 70 * s, y - 160 * s, x + 70 * s, y - 80 * s), fill=WHITE, outline=BK, width=4)
    d.chord((x - 80 * s, y - 260 * s, x + 80 * s, y - 100 * s), 180, 360, fill=WHITE, outline=BK, width=4); d.line((x, y - 260 * s, x, y - 300 * s), fill=BK, width=4)
def window(d, x=820, y=1150):
    d.rectangle((x - 180, y - 200, x + 180, y + 160), fill=(150, 200, 240), outline=(110, 70, 40), width=14); capitol(d, x, y + 140, 0.7)
def justices(img, m='flat', fb=1500, sc=0.38):
    for x, kk in ((220, 'ju1'), (540, 'ju2'), (860, 'ju3')): P(img, kk, x, sc, fb=fb, mouth=m)
    return ImageDraw.Draw(img)
def JP(img, x, sc=0.62, fb=None, **kw): return P(img, 'jp', x, sc, fb=FB if fb is None else fb, **kw)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = justices(img); gavel(d, 760, 1420); d = P(img, 'jps', 540, 0.54, fb=1900, mouth='smug'); label(d, "THE SUPREME COURT SAYS: FAIR", WHITE, 880, 70)
    elif k == 'ban':
        d = JP(img, 540, 0.62, mouth='o', eyes='wide')
        if t < T(2): board(d, [("2024:", WHITE), ("BANNED FOR LIFE", (255, 90, 90))], 1000)
        else: label(d, "LEAVING GAMES EARLY FOR BETTORS", WHITE, 880, 62)
    elif k == 'idea':
        d = P(img, 'law', 760, 0.54, fb=1900, mouth='smile', arm_up=True); d = P(img, 'jps', 300, 0.54, fb=1900, mouth='o'); label(d, "ONE LAST IDEA" if t < T(4) else "ALL THE WAY TO THE SUPREME COURT", WHITE, 880, 64)
    elif k == 'court':
        if t >= T(6): window(d)
        d = justices(img, fb=1380, sc=0.3) if t < T(6) else d; d = P(img, 'law', 320, 0.56, fb=1900, mouth='yell', arm_up=t >= T(6))
        if t < T(6): bubble(d, 320, 1050, 480, 110, "MY CLIENT USED SECRET\nINFO TO MAKE MONEY", 36)
        elif t < T(7): label(d, "POINTS AT THE CAPITOL", WHITE, 880, 84)
        else: bubble(d, 320, 1050, 480, 110, "AND SO DOES EVERYBODY\nOVER THERE.", 38)
    elif k == 'silent':
        d = justices(img, m='o'); label(d, ["SILENCE", "THE JUSTICES LOOK AT EACH OTHER", "ONE CHECKS HIS STOCK APP"][sum(t >= T(i) for i in (9, 10))], WHITE, 880, 66)
        if t >= T(10): d.rounded_rectangle((600, 1300, 680, 1430), 12, fill=BK); d.line((610, 1400, 640, 1350, 670, 1320), fill=(60, 220, 100), width=5)
    elif k == 'ruling':
        d = justices(img, m='smile'); gavel(d, 760, 1450)
        if t < T(12): label(d, "THE RULING", WHITE, 880, 90)
        elif t < T(13): counter(d, "9 TO 0", LG if 'LG' in globals() else (255, 200, 60), 900)
        else: board(d, [("IF CONGRESS CAN DO IT,", WHITE), ("SO CAN JONTAY", (255, 200, 60))], 1000)
    elif k == 'back':
        d = JP(img, 540, 0.62, mouth='laugh', arm_up=True); counter(d, "REINSTATED" if t < T(15) else "1 YEAR DEAL: RAPTORS", (255, 200, 60), 900)
    elif k == 'g1':
        d = JP(img, 540, 0.62, mouth='flat' if t < T(17) else 'o'); hx, hy = sp(540, FB, 0.62, 450, 700)[:2]
        if t >= T(17): sweat(d, 540, FB, 0.62, t)
        label(d, ["CHECKED IN. 1 REBOUND. OUT.", "\"MY STOMACH HURTS\"", "THE UNDER HIT."][sum(t >= T(i) for i in (17, 18))], WHITE, 880, 70)
    elif k == 'g2':
        d = JP(img, 540, 0.62, mouth='smug')
        if t < T(20): label(d, "3 AIR BALLED FREE THROWS", WHITE, 880, 76); burst(d, 820, 1150, 1.0, "AIRBALL")
        else: board(d, [("SOMEONE IN OHIO:", WHITE), ("+$40,000", (80, 230, 120))], 1000)
    elif k == 'arena':
        if t < T(22): d = P(img, 'ref', 540, 0.58, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.58, t); label(d, "THE REFS DON'T KNOW WHAT TO DO", WHITE, 880, 64)
        else:
            for x in (200, 540, 880): P(img, 'fan', x, 0.46, fb=1900, mouth='o')
            d = ImageDraw.Draw(img); [d.rounded_rectangle((x + 70, 1600, x + 130, 1700), 10, fill=BK) for x in (200, 540, 880)]; label(d, "EVERY TOUCH: PHONES OUT", WHITE, 880, 76)
    elif k == 'cong':
        P(img, 'sen1', 260, 0.48, fb=1900, mouth='smile'); P(img, 'sen2', 820, 0.48, fb=1900, mouth='smile'); d = ImageDraw.Draw(img)
        for x in (260, 820): d.rectangle((x + 70, 1500, x + 170, 1620), fill=(250, 245, 200), outline=BK, width=3)
        label(d, ["CONGRESS, BOTH PARTIES, COURTSIDE", "NOT TO WATCH THE GAME", "TO TAKE NOTES"][sum(t >= T(i) for i in (24, 25))], WHITE, 880, 60)
    elif k == 'news':
        d = JP(img, 320, 0.6, mouth='smug'); d.rectangle((600, 1150, 1000, 1600), fill=WHITE, outline=BK, width=6); text(d, (800, 1220), "THE JONTAY", F(FA, 44), fill=RR, stroke=0); text(d, (800, 1280), "NEWSLETTER", F(FA, 44), fill=RR, stroke=0)
        if t >= T(27): text(d, (800, 1450), "SUBSCRIBERS:", F(FA, 34), fill=BK, stroke=0); text(d, (800, 1520), "CONGRESS", F(FA, 44), fill=(30, 60, 140), stroke=0)
    elif k == 'xmas':
        d = JP(img, 540, 0.6, mouth='laugh')
        board(d, [("11 POINTS", WHITE), ("$2,000,000", (80, 230, 120)), ("SENATE ETHICS SPEAKER", (255, 200, 60))], 980)
    elif k == 'outro':
        d = JP(img, 540, 0.6, mouth='smug'); vote2(d, "SHOULD JONTAY BE THE ONLY ONE BANNED?", "YES", "NO")
