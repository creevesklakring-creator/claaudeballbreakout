T = lambda i: SENT[i][0]
PU = (85, 37, 130); YL = (253, 185, 39); BK = (20, 20, 20); BR = (142, 94, 66); HR = (24, 17, 12); HS = (40, 110, 80); WT = (120, 200, 240)
CHARS['hs'] = dict(player('0', BR, HS, numcol=WHITE, stroke=BK, pants=HS, hair=HR, style='short', beard='none', trim=WHITE), bball=True)
CHARS['bt'] = dict(player('', BR, (150, 152, 162), pants=(40, 40, 48), stroke=BK, hair=HR, style='short', beard='none', trim=(150, 152, 162)), bball=True)
CHARS['gy'] = dict(civ((128, 86, 62), hair=(110, 108, 108), style='balding', beard='mustache', outfit='jersey'), shirt=(60, 150, 210), pants=(196, 176, 130), trim=(60, 150, 210), numstroke=(60, 150, 210))
CHARS['sb'] = civ((226, 186, 158), hair=(90, 60, 40), style='short', beard='mustache', outfit='polo')
CHARS['cc'] = civ((232, 196, 172), hair=(150, 150, 154), style='short', outfit='polo'); CHARS['c2'] = dict(civ((118, 80, 58), hair=HR, style='short', outfit='suit'), glasses=True)
CHARS['tall'] = dict(player('15', (238, 204, 180), PU, numcol=YL, stroke=WHITE, pants=PU, hair=(120, 84, 50), style='short', beard='stubble', trim=YL), bball=True)
CHARS['jj'] = civ((236, 200, 174), hair=(70, 48, 32), style='swoop', beard='stubble', outfit='suit')
CHARS['rp'] = civ((206, 154, 120), hair=(60, 40, 28), style='swoop', outfit='suit'); CHARS['tv1'] = civ((234, 198, 172), hair=(110, 76, 44), style='swoop', outfit='suit'); CHARS['tv2'] = civ((110, 74, 54), hair=HR, style='short', outfit='suit')
CHARS['p1'] = dict(player('8', (232, 194, 168), (200, 70, 60), pants=(50, 50, 60), hair=(130, 84, 44), beard='full', stroke=BK), bball=True)
SCENES = [dict(k='intro', t=0.0, title='BRONNY JAMES'), dict(k='gary', t=T(1), title='MEET GARY'), dict(k='film', t=T(2), title='HIGH SCHOOL'), dict(k='gym', t=T(3), title='THE CROWD'), dict(k='celeb', t=T(5), title='COURTSIDE'), dict(k='note', t=T(6), title='THE SCOUTS'),
 dict(k='leave', t=T(10), title='NEXT PLAYER'), dict(k='wing', t=T(11), title='DRAFT NIGHT'), dict(k='pick', t=T(12), title='PICK 55'), dict(k='clap', t=T(13), title='GARY'), dict(k='try', t=T(14), title='OPEN TRYOUT'), dict(k='bran', t=T(15), title='JJ REDICK'),
 dict(k='shoe', t=T(17), title='THE SHOE DEAL'), dict(k='doc', t=T(18), title='THE DOCUMENTARY'), dict(k='weird', t=T(19), title='THE WEIRD PART'), dict(k='phone', t=T(20), title='THE INTERNET'), dict(k='tv', t=T(21), title='THE TALK SHOWS'), dict(k='rec', t=T(22), title='REC LEAGUE'), dict(k='life', t=T(23), title='HAPPY'),
 dict(k='ask', t=T(24), title='THE QUESTION'), dict(k='look', t=T(25), title='TOP ROW'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(PU, YL, name='LOS ANGELES'); OF = office_bg()
GM = grad((214, 206, 186), (188, 178, 156)); d_ = ImageDraw.Draw(GM); [d_.rectangle((0, 1000 + i * 90, W, 1050 + i * 90), fill=(150, 108, 66)) for i in range(4)]; d_.rectangle((0, 1380, W, H), fill=(206, 154, 96)); [d_.line((0, 1380 + i * 60, W, 1380 + i * 60), fill=(184, 134, 80), width=3) for i in range(9)]
YD = grad((110, 180, 240), (200, 230, 250)); d_ = ImageDraw.Draw(YD); d_.rectangle((0, 1380, W, H), fill=(90, 168, 80)); [d_.rectangle((i * 100, 1220, i * 100 + 82, 1400), fill=(190, 140, 90), outline=(130, 92, 56), width=5) for i in range(11)]
WG = grad((120, 50, 34), (84, 34, 26)); d_ = ImageDraw.Draw(WG); d_.rectangle((0, 1560, W, H), fill=(64, 40, 30)); [d_.ellipse((i * 120 + 10, 830, i * 120 + 50, 870), fill=(255, 220, 110)) for i in range(9)]
TV = grad((30, 40, 90), (60, 24, 80)); d_ = ImageDraw.Draw(TV); d_.rectangle((0, 1600, W, H), fill=(24, 26, 50))
BG = {s['k']: (YD if s['k'] in ('gary', 'intro') else GM if s['k'] in ('film', 'gym', 'celeb', 'note', 'leave', 'try', 'rec', 'life', 'ask', 'look', 'outro', 'weird') else WG if s['k'] in ('wing', 'clap') else TV if s['k'] in ('pick', 'doc', 'tv') else OF if s['k'] in ('shoe', 'phone') else CT) for s in SCENES}
def bb(d, x, y, r=48): d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=max(2, r // 14)); d.line((x, y - r, x, y + r), fill=BK, width=max(2, r // 14))
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.rectangle((x - 65 * s, y - 130 * s, x + 65 * s, y - 25 * s), outline=(210, 40, 40), width=8); d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12)
    for i in range(6): d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5)
def BJ(img, key, x, sc=0.6, fb=None, tag=None, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, **kw); hx, hy, S = sp(x, fb, sc, 450, 330)
    for r_, n in ((168, 10), (204, 13), (232, 12)):
        for i in range(n): a = math.radians(202 + i * (136 / (n - 1))); X, Y = hx + math.cos(a) * r_ * S, hy + math.sin(a) * r_ * S; q = 21 * S; d.ellipse((X - q, Y - q, X + q, Y + q), fill=HR); d.line((X, Y, X + math.cos(a + .4) * 30 * S, Y + math.sin(a + .4) * 30 * S), fill=HR, width=max(4, int(17 * S)))
    a, b, _ = sp(x, fb, sc, 450, 512); d.ellipse((a - 62 * S, b - 8 * S, a + 62 * S, b + 30 * S), fill=HR); a, b, _ = sp(x, fb, sc, 450, 426); d.line([(a - 58 * S, b + 14 * S), (a - 24 * S, b), (a, b + 5 * S), (a + 24 * S, b), (a + 58 * S, b + 14 * S)], fill=HR, width=max(4, int(11 * S)))
    if tag: a, b, _ = sp(x, fb, sc, 450, 740); d.rectangle((a - 88 * S, b - 70 * S, a + 88 * S, b + 70 * S), fill=WHITE, outline=BK, width=4); text(d, (a, b), tag, F(FA, int(96 * S)), fill=BK, stroke=0)
    return d
def GY(img, x, sc=0.6, fb=None, shirt=False, angle=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'gy', x, sc, fb=fb, angle=angle, **kw); a, b, S = sp(x, fb, sc, 450, 700)
    if shirt: text(d, (a, b - 34 * S), "POOL", F(FA, int(84 * S)), fill=WHITE, stroke=0); text(d, (a, b + 60 * S), "GUY", F(FA, int(84 * S)), fill=WHITE, stroke=0)
    return d
def pool(d, x, y, s=1.0, t=0): d.rectangle((x - 250 * s, y - 130 * s, x + 250 * s, y + 60 * s), fill=(225, 230, 236), outline=BK, width=7); [d.line((x - 250 * s + i * 100 * s, y - 130 * s, x - 250 * s + i * 100 * s, y + 60 * s), fill=(160, 170, 182), width=7) for i in range(1, 5)]; d.ellipse((x - 250 * s, y + 10 * s, x + 250 * s, y + 110 * s), fill=(225, 230, 236), outline=BK, width=7); d.rectangle((x - 244 * s, y - 60 * s, x + 244 * s, y + 58 * s), fill=(225, 230, 236)); [d.line((x - 250 * s + i * 100 * s, y - 70 * s, x - 250 * s + i * 100 * s, y + 92 * s), fill=(160, 170, 182), width=7) for i in range(1, 5)]; d.ellipse((x - 250 * s, y - 190 * s, x + 250 * s, y - 70 * s), fill=WT, outline=BK, width=8); [d.arc((x - 150 * s + i * 110 * s, y - 150 * s + 8 * math.sin(t * 3 + i), x - 60 * s + i * 110 * s, y - 110 * s + 8 * math.sin(t * 3 + i)), 180, 360, fill=WHITE, width=6) for i in range(3)]
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = BJ(img, 'hs', 350, 0.62, mouth='smile'); bb(d, 130, 1770, 56); d.rounded_rectangle((600, 1130, 1030, 1560), 20, fill=WHITE, outline=BK, width=9); text(d, (815, 1200), "DAD:", F(FA, 80), fill=BK, stroke=0); text(d, (815, 1390), "???", F(FL, 190), fill=(210, 40, 50), stroke=0); label(d, "NOT LEBRON'S SON", WHITE, 880, 90)
    elif k == 'gary':
        n = sum(u > a for a in (2.2, 3.7))
        if n == 0: d = BJ(img, 'hs', 540, 0.64, mouth='smile', arm_up=u > 1); bb(d, 800, 1130 if u > 1 else 1700, 54); label(d, "SAME JUMP SHOT" if u > .9 else "SAME KID", WHITE, 880, 90)
        else: pool(d, 720, 1640, 1.2, t) if n == 2 else None; d = GY(img, 270 if n == 2 else 540, 0.6, mouth='laugh', arm_up=n == 2); label(d, ["", "THIS IS GARY", "ABOVE GROUND POOLS"][n], WHITE, 880, 88)
    elif k == 'film':
        n = u > 3.1
        if not n: d = GY(img, 540, 0.62, mouth='smile'); a, b, S = sp(540, FB, .62, 450, 640); d.rounded_rectangle((a - 150, b - 80, a + 150, b + 90), 18, fill=(40, 40, 48), outline=BK, width=7); d.ellipse((a - 60, b - 55, a + 60, b + 65), fill=(90, 120, 170), outline=WHITE, width=8); d.ellipse((a + 100, b - 60, a + 128, b - 32), fill=(230, 40, 40))
        else: d = BJ(img, 'hs', 560, 0.56, mouth='smile', arm_up=True); d.rectangle((40, 900, 1040, 1860), outline=BK, width=26); d.ellipse((-160, 1060, 720, 1980), fill=(128, 86, 62), outline=BK, width=10); d.ellipse((330, 1100, 640, 1330), fill=(196, 150, 126), outline=BK, width=7); d.ellipse((930, 930, 970, 970), fill=(230, 40, 40)); text(d, (860, 950), "REC", F(FA, 52), fill=WHITE, stroke=5)
        label(d, "GARY'S THUMB" if n else "THE ONLY CAMERA", WHITE, 850, 88)
    elif k == 'gym':
        n = int(t >= T(4)); d = GY(img, 830, 0.34, fb=1340, mouth='smile', arm_up=True); d = BJ(img, 'hs', 330, 0.58, mouth='smile'); 
        if n: [(d.rounded_rectangle((560 + i * 160, 1620, 690 + i * 160, 1740), 14, fill=(120, 124, 136), outline=BK, width=6), d.rounded_rectangle((570 + i * 160, 1500, 680 + i * 160, 1620), 12, fill=(120, 124, 136), outline=BK, width=6)) for i in range(3)]
        label(d, ["ATTENDANCE: 1", "COURTSIDE: EMPTY"][n], WHITE, 800, 88)
    elif k == 'celeb': d = P(img, 'sb', 540, 0.62, mouth='smug'); a, b, S = sp(540, FB, .62, 450, 640); d.rounded_rectangle((a - 230, b + 20, a + 230, b + 110), 44, fill=(222, 172, 100), outline=BK, width=7); [d.ellipse((a - 200 + i * 66, b - 10, a - 140 + i * 66, b + 40), fill=(90, 180, 80) if i % 2 else (220, 60, 50)) for i in range(6)]; d.rounded_rectangle((a - 230, b - 70, a + 230, b + 10), 40, fill=(222, 172, 100), outline=BK, width=7); [d.line((x, y, x + 60 * math.cos(t * 9 + x), y + 60 * math.sin(t * 9 + x)), fill=(255, 240, 150), width=10) for x, y in ((170, 1150), (900, 1200), (200, 1500), (880, 1520))]; label(d, "SANDWICH SHOP OWNER", WHITE, 860, 84)
    elif k == 'note':
        n = sum(t >= T(i) for i in (7, 8, 9)); P(img, 'cc', 170, 0.48, mouth='flat', eyes='side_r'); d = P(img, 'c2', 170 + 760, 0.48, mouth='flat', eyes='side_l'); d.rectangle((300, 1120, 800, 1700), fill=(255, 250, 215), outline=BK, width=10); text(d, (550, 1190), "SCOUT NOTES", F(FA, 64), fill=(60, 80, 170), stroke=0)
        for i in range(n): text(d, (550, 1320 + i * 120), ["NICE KID", "GOOD DEFENDER", "6 FOOT 2"][i], F(FL, 58), fill=BK, stroke=0)
        label(d, "SAME NOTE, EVERY COACH", WHITE, 860, 82)
    elif k == 'leave': d = BJ(img, 'hs', 260, 0.54, mouth='flat', eyes='side_r'); x = 620 + u * 190; P(img, 'cc', x, 0.5, angle=-5, mouth='flat', eyes='side_r'); d = P(img, 'c2', x + 240, 0.5, angle=-5, mouth='flat', eyes='side_r'); label(d, "SOMEBODY ELSE", WHITE, 860, 92)
    elif k == 'wing':
        d = GY(img, 250, 0.54, mouth='laugh'); d = BJ(img, 'bt', 830, 0.54, mouth='smile'); d.rectangle((360, 1560, 730, 1620), fill=(140, 92, 54), outline=BK, width=6); d.ellipse((410, 1480, 680, 1580), fill=WHITE, outline=BK, width=6); [d.ellipse((430 + i * 46, 1450 + (i % 2) * 34, 500 + i * 46, 1510 + (i % 2) * 34), fill=(200, 90, 30), outline=(120, 50, 16), width=5) for i in range(5)]
        for i in range(5): d.ellipse((110 + i * 200, 1010 + 14 * math.sin(t * 2 + i), 190 + i * 200, 1110 + 14 * math.sin(t * 2 + i)), fill=[PU, YL][i % 2], outline=BK, width=5); d.line((150 + i * 200, 1110, 150 + i * 200, 1200), fill=WHITE, width=4)
        label(d, "DRAFT PARTY FOR TWO", WHITE, 860, 84)
    elif k == 'pick':
        n = u > 1.9; d.rectangle((90, 1090, 560, 1480), fill=(250, 250, 250), outline=YL, width=14); text(d, (325, 1170), "PICK", F(FA, 90), fill=BK, stroke=0); text(d, (325, 1350), "55", F(FA, 210), fill=PU, stroke=0)
        if n: d = P(img, 'tall', 800, 0.68, mouth='smile'); label(d, "TALL GUY FROM SERBIA", WHITE, 860, 84)
        else: text(d, (800, 1380), "?", F(FL, 420), fill=YL); label(d, "WITH THE 55TH PICK", WHITE, 860, 84)
    elif k == 'clap':
        d = GY(img, 540, 0.64, mouth='laugh'); q = abs(math.sin(t * 11)) * 60; a, b, S = sp(540, FB, .64, 450, 700); [d.ellipse((a + s_ * (30 + q) - 44, b - 50, a + s_ * (30 + q) + 44, b + 50), fill=(128, 86, 62), outline=BK, width=6) for s_ in (-1, 1)]; burst(d, 820, 1340, 1.0, "CLAP") if q < 25 else None; label(d, "CLAPPED ANYWAY", WHITE, 860, 92)
    elif k == 'try': hoop(d, 830, 1230, 1.0); d = BJ(img, 'bt', 340, 0.6, tag="214", mouth='smile'); bb(d, 130, 1770, 56); label(d, "NUMBER 214", WHITE, 860, 92)
    elif k == 'bran':
        n = int(t >= T(16)); d = P(img, 'jj', 260, 0.56, mouth='smile'); d = BJ(img, 'bt', 800, 0.56, tag="214", mouth='flat', eyes='side_l'); bubble(d, 330, 985, 560, 100, ["NICE JOB, BRANDON", "BYE, BRANDON"][n], 52)
    elif k == 'shoe': d = BJ(img, 'bt', 270, 0.56, mouth='flat', eyes='side_r'); box(d, 760, 1570, 2.2); d.polygon([(610, 1400), (700, 1400), (760, 1330), (800, 1340), (930, 1410), (930, 1450), (610, 1450)], fill=(230, 60, 60), outline=BK); d.rectangle((606, 1445, 936, 1474), fill=WHITE, outline=BK, width=5); label(d, "ONE SHOE", WHITE, 860, 100); text(d, (760, 1620), "LEFT ONLY", F(FA, 60), fill=BK, stroke=0)
    elif k == 'doc':
        n = u > 2.6; d.rounded_rectangle((110, 1040, 970, 1600), 26, fill=(20, 22, 30), outline=(120, 124, 140), width=16)
        if n: pool(d, 540, 1380, 1.0, t); text(d, (540, 1110), "9 MINUTES OF POOLS", F(FA, 62), fill=WHITE, stroke=0)
        else: text(d, (540, 1210), "BRONNY", F(FA, 170), fill=YL, stroke=0); text(d, (540, 1390), "THE 11 MINUTE STORY", F(FA, 66), fill=WHITE, stroke=0)
        d.rectangle((160, 1540, 920, 1556), fill=(90, 94, 110)); d.rectangle((160, 1540, 160 + 760 * min(1, u / 4.6), 1556), fill=(230, 40, 50)); d = GY(img, 190, 0.3, fb=1880, mouth='laugh'); label(d, "GARY GOT MORE SCREEN TIME" if n else "COMING SOON", WHITE, 880, 82)
    elif k == 'weird': d = BJ(img, 'bt', 540, 0.64, mouth='smile', eyes='side_r'); label(d, "BUT HERE'S THE WEIRD PART", WHITE, 860, 84)
    elif k == 'phone': d = BJ(img, 'bt', 270, 0.56, mouth='smile', eyes='side_r'); d.rounded_rectangle((560, 1030, 960, 1700), 50, fill=(24, 24, 30), outline=BK, width=8); d.rounded_rectangle((584, 1070, 936, 1660), 26, fill=WHITE); text(d, (760, 1180), "MENTIONS", F(FA, 66), fill=BK, stroke=0); text(d, (760, 1370), "0", F(FA, 220), fill=(40, 170, 80), stroke=0); text(d, (760, 1560), "ALL QUIET", F(FA, 56), fill=(120, 124, 136), stroke=0); label(d, "NOBODY IS MAD", WHITE, 860, 90)
    elif k == 'tv': P(img, 'tv1', 260, 0.52, mouth='flat', eyes='side_r'); d = P(img, 'tv2', 820, 0.52, mouth='flat', eyes='side_l'); d.rectangle((40, 1620, 1040, 1860), fill=(36, 40, 80), outline=WHITE, width=6); text(d, (540, 1740), "TODAY: THE WEATHER", F(FA, 80), fill=YL, stroke=0); label(d, "NOTHING TO ARGUE ABOUT", WHITE, 860, 82)
    elif k == 'rec':
        n = u > 2.0; d = BJ(img, 'hs', 300, 0.58, mouth='laugh', arm_up=True)
        if n: P(img, 'p1', 840, 0.54, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img); bubble(d, 740, 985, 580, 100, "WOW, GOOD FOR HIM", 52)
        else: hoop(d, 820, 1290, 1.1); bb(d, 820, 1270 + 120 * ((u * 1.2) % 1), 46); label(d, "4 POINTS", (120, 230, 120), 860, 104)
    elif k == 'life': d = BJ(img, 'hs', 330, 0.6, mouth='laugh', arm_up=int(t * 3) % 2 == 0); d = GY(img, 790, 0.56, mouth='laugh', arm_up=int(t * 3) % 2 == 1); label(d, "TIME OF HIS LIFE", (255, 225, 90), 860, 92)
    elif k == 'ask': d = P(img, 'rp', 800, 0.56, mouth='o', eyes='side_l'); d = BJ(img, 'hs', 290, 0.58, mouth='flat', eyes='side_r'); d.line((600, 1560, 500, 1480), fill=BK, width=22); d.ellipse((455, 1425, 530, 1505), fill=(60, 60, 70), outline=BK, width=5); bubble(d, 690, 985, 660, 100, "WANT A FAMOUS DAD?", 54)
    elif k == 'look':
        n = t > T(25) + 4.3
        if not n: d = GY(img, 820, 0.46, fb=1440, shirt=True, mouth='laugh', arm_up=True); d = BJ(img, 'hs', 290, 0.6, mouth='smile', eyes='up'); label(d, "POOL GUY", WHITE, 790, 92)
        else: d = GY(img, 800, 0.58, shirt=True, mouth='laugh'); d = BJ(img, 'hs', 320, 0.6, mouth='smile'); bubble(d, 360, 985, 480, 100, "I ALREADY DO", 62)
    elif k == 'outro': d = BJ(img, 'hs', 320, 0.52, mouth='smug'); d = GY(img, 790, 0.52, shirt=True, mouth='laugh'); vote2(d, "IS HE STILL IN THE NBA?", "YES", "NO")
