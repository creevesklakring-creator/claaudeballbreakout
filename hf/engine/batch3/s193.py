T = lambda i: SENT[i][0]
BN = (60, 34, 14); BO = (255, 80, 20); BK = (20, 20, 20); HS = (35, 65, 150); HG = (240, 195, 60); SK = (122, 80, 54)
CHARS['ss'] = player('2', SK, BN, numcol=WHITE, stroke=BO, pants=(235, 230, 220), hair=(22, 16, 12), style='short', beard='full', trim=BO)
CHARS['sm'] = player('2', SK, HS, numcol=WHITE, stroke=HG, pants=WHITE, hair=(22, 16, 12), style='short', beard='stubble', trim=HG)
CHARS['so'] = civ(SK, hair=(22, 16, 12), style='short', beard='full', outfit='suit')
CHARS['greg'] = dict(civ((112, 74, 50), hair=(60, 55, 50), style='balding', beard='mustache', outfit='shirt'), glasses=True)
CHARS['co'] = civ((232, 195, 170), hair=(150, 110, 70), style='short', beard='mustache', outfit='polo')
CHARS['sc'] = dict(civ((225, 185, 155), hair=(110, 110, 110), style='short', outfit='polo'), glasses=True)
CHARS['pun'] = player('99', (235, 200, 175), HS, numcol=WHITE, stroke=HG, pants=WHITE, hair=(200, 120, 50), style='swoop', trim=HG)
CHARS['kyle'] = player('12', (238, 205, 182), HS, numcol=WHITE, stroke=HG, pants=WHITE, hair=(180, 140, 80), style='swoop', trim=HG)
CHARS['df'] = player('55', (150, 105, 75), (150, 30, 40), numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', big=True)
SCENES = [dict(k='intro', t=0.0, title='NO FAMOUS DAD'), dict(k='name', t=T(1), title='SHEDEUR SMITH'), dict(k='greg', t=T(2), title='MEET GREG'),
 dict(k='bday', t=T(4), title='GROWING UP'), dict(k='watch', t=T(6), title='HIGH SCHOOL'), dict(k='what', t=T(7), title='THE WATCH'),
 dict(k='stands', t=T(9), title='THE STANDS'), dict(k='notice', t=T(11), title='PEOPLE NOTICE'), dict(k='hold', t=T(12), title='THE POCKET'),
 dict(k='run', t=T(13), title='THE SCRAMBLE'), dict(k='scout', t=T(14), title='THE SCOUT'), dict(k='bench', t=T(16), title='WEEK THREE'),
 dict(k='stars', t=T(18), title='THE STARS'), dict(k='none', t=T(20), title='SENIOR YEAR'), dict(k='office', t=T(23), title='A REAL JOB'),
 dict(k='sell', t=T(24), title='TOP SELLER'), dict(k='outro', t=T(26), title='YOU DECIDE')]
def hsfield():
    im = grad((110, 170, 235), (200, 228, 250)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1180, W, 1260), fill=(90, 140, 70))
    for i in range(4): d.rectangle((120, 1020 + i * 45, 960, 1044 + i * 45), fill=(185, 190, 198), outline=(120, 125, 130), width=3)
    d.rectangle((0, 1250, W, H), fill=(60, 145, 70))
    for i in range(6): d.line((0, 1320 + i * 110, W, 1320 + i * 110), fill=(235, 242, 235), width=7)
    for x in (70, 1010): d.line((x, 760, x, 1250), fill=(130, 130, 135), width=14); d.rectangle((x - 60, 740, x + 60, 800), fill=(245, 240, 200), outline=BK, width=4)
    return im
def home():
    im = grad((240, 225, 200), (250, 240, 225)); d = ImageDraw.Draw(im); d.rectangle((0, 1600, W, H), fill=(150, 110, 70))
    d.rectangle((720, 1060, 1000, 1330), fill=(170, 220, 250), outline=BK, width=6); return im
HF_ = hsfield(); HM = home(); OF = office_bg(); ST = stadium(BN, BO); LR = lockerroom(HS)
BG = {s['k']: (ST if s['k'] in ('intro', 'outro') else HM if s['k'] in ('greg', 'bday') else OF if s['k'] in ('office', 'sell') else LR if s['k'] in ('stars', 'none') else HF_) for s in SCENES}
def C(img, key, x, sc=0.6, fb=None, watch=False, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, arm_up=watch or kw.pop('arm_up', False), **kw); curly_top(d, x, fb, sc, col=(28, 20, 14), n=15, rows=2)
    if watch:
        bx, by, S = sp(x, fb, sc, 590, 430); d.rectangle((bx - 44 * S, by - 14 * S, bx + 44 * S, by + 14 * S), fill=(120, 80, 45), outline=BK, width=3)
        d.ellipse((bx - 36 * S, by - 36 * S, bx + 36 * S, by + 36 * S), fill=(245, 225, 120), outline=BK, width=max(2, int(5 * S))); d.line((bx, by, bx, by - 22 * S), fill=BK, width=3); d.line((bx, by, bx + 16 * S, by), fill=BK, width=3)
    return d
def chain(d, x, sc, txt):
    a, b, S = sp(x, FB, sc, 450, 560); d.arc((a - 110 * S, b - 110 * S, a + 110 * S, b + 130 * S), 15, 165, fill=(150, 220, 255), width=int(20 * S))
    d.rounded_rectangle((a - 125 * S, b + 105 * S, a + 125 * S, b + 195 * S), int(12 * S), fill=(200, 240, 255), outline=(40, 90, 130), width=5); text(d, (a, b + 150 * S), txt, F(FA, int(66 * S)), fill=(30, 80, 140), stroke=0)
def tuba(d, x, y, s=1.0):
    d.ellipse((x - 90 * s, y - 60 * s, x + 90 * s, y + 160 * s), outline=(215, 165, 40), width=int(34 * s)); d.polygon([(x + 40 * s, y - 20 * s), (x + 20 * s, y - 190 * s), (x + 190 * s, y - 230 * s), (x + 90 * s, y + 10 * s)], fill=(235, 185, 60), outline=BK); d.ellipse((x + 10 * s, y - 250 * s, x + 200 * s, y - 180 * s), fill=(150, 105, 20), outline=BK, width=4)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = C(img, 'ss', 540, 0.64, mouth='smug', watch=True); label(d, "SHEDEUR WITHOUT THE NAME", WHITE, 880, 72)
    elif k == 'name':
        d = C(img, 'sm', 540, 0.62, mouth='flat'); d.rounded_rectangle((300, 1560, 780, 1720), 16, fill=WHITE, outline=(210, 30, 40), width=14); text(d, (540, 1590), "HELLO MY NAME IS", F(FA, 36), fill=(210, 30, 40), stroke=0); text(d, (540, 1660), "SHEDEUR SMITH", F(FA, 62), fill=BK, stroke=0)
        label(d, "SHEDEUR SMITH", WHITE, 880, 86)
    elif k == 'greg':
        n = int(t >= T(3)); d = P(img, 'greg', 540, 0.62, mouth='smile' if not n else 'smug'); 
        if n: d.rounded_rectangle((680, 1420, 960, 1640), 16, fill=(95, 60, 35), outline=BK, width=7); d.arc((760, 1370, 880, 1470), 180, 360, fill=BK, width=14); text(d, (820, 1530), "INSURANCE", F(FA, 46), fill=HG, stroke=0)
        label(d, ["A REGULAR DAD NAMED GREG", "GREG SELLS INSURANCE"][n], WHITE, 880, 74)
    elif k == 'bday':
        n = int(t >= T(5)); d = C(img, 'sm', 400, 0.58, mouth='flat')
        if n == 0:
            d.rectangle((600, 1560, 900, 1700), fill=(250, 190, 210), outline=BK, width=6); d.rectangle((640, 1480, 860, 1560), fill=WHITE, outline=BK, width=6)
            for i in range(3): d.rectangle((690 + i * 55, 1430, 704 + i * 55, 1480), fill=(90, 160, 240)); d.ellipse((686 + i * 55, 1400, 708 + i * 55, 1432), fill=(255, 190, 40))
        else:
            for k_ in (-1, 1): d.line((740, 1380, 740 + k_ * 45, 1230), fill=(180, 180, 190), width=16); d.ellipse((740 - k_ * 40 - 34, 1400, 740 - k_ * 40 + 34, 1470), outline=(210, 40, 50), width=14)
        label(d, ["NO CAMERA CREW", "NO HAIRCUT DOCUMENTARY"][n], WHITE, 880, 78)
    elif k == 'watch':
        n = t > T(6) + 3.1; d = C(img, 'sm', 540, 0.62, mouth='smug' if n else 'smile', watch=True); label(d, "STILL FLASHES THE WATCH" if n else "A THRIFT STORE WATCH", WHITE, 880, 76)
    elif k == 'what':
        n = int(t >= T(8)); d = C(img, 'sm', 300, 0.56, mouth='smug', watch=True); d = P(img, 'co', 790, 0.56, mouth='flat' if n == 0 else 'smile')
        if n == 0: label(d, "NOBODY GETS IT", WHITE, 880, 84)
        else: bubble(d, 740, 990, 480, 100, "IT'S TWO THIRTY", 52)
    elif k == 'stands':
        n = int(t >= T(10))
        if n == 0: label(d, "ZERO CAMERAS. ZERO REPORTERS.", WHITE, 880, 70); d = C(img, 'sm', 540, 0.58, mouth='flat')
        else:
            x = 300 + max(0, t - T(10) - 1.2) * 190; d = P(img, 'greg', x, 0.54, mouth='smile'); label(d, "GREG LEAVES AT HALFTIME", WHITE, 880, 78)
    elif k == 'notice':
        d = P(img, 'co', 330, 0.58, mouth='flat'); d = P(img, 'greg', 780, 0.58, mouth='flat'); label(d, "PEOPLE START NOTICING", WHITE, 880, 78)
    elif k == 'hold':
        d = C(img, 'sm', 540, 0.6, mouth='flat'); ball(img, 720, 1480, 0.9, ang=-20); d = ImageDraw.Draw(img); c_ = min(9, 1 + int((t - T(12)) / max(0.1, T(13) - T(12)) * 9)); counter(d, f"{c_} SECONDS", (255, 220, 60), 880)
    elif k == 'run':
        p = min(1, (t - T(13)) / max(0.1, T(14) - T(13)) / 0.72)
        if p < 1: d = P(img, 'df', 300 + p * 260, 0.56, mouth='yell'); d = C(img, 'sm', 620 + p * 270, 0.52, mouth='o', eyes='wide'); speedlines(d, 420, 1400, t); label(d, f"MINUS {max(1, int(p * 20))} YARDS", WHITE, 880, 88)
        else: d = P(img, 'sm', 560, 0.5, angle=80, fb=1860, mouth='o'); d = P(img, 'df', 820, 0.5, mouth='laugh', arm_up=True); burst(d, 420, 1240, 1.1, "SACK"); label(d, "SACKED ANYWAY", WHITE, 880, 88)
    elif k == 'scout':
        n = int(t >= T(15)); d = P(img, 'sc', 300, 0.56, mouth='flat' if not n else 'laugh')
        d.rectangle((400, 1420, 520, 1580), fill=(190, 140, 80), outline=BK, width=5); d.rectangle((412, 1440, 508, 1568), fill=WHITE)
        if n == 0: d = C(img, 'sm', 790, 0.56, mouth='smile', watch=True)
        else: d = P(img, 'pun', 790, 0.56, mouth='smug', arm_up=True)
        label(d, ["A SCOUT SHOWS UP", "HE'S HERE FOR THE PUNTER"][n], WHITE, 880, 78)
    elif k == 'bench':
        n = int(t >= T(17)); 
        if n == 0: d = C(img, 'sm', 290, 0.54, mouth='o', eyes='wide'); d = P(img, 'kyle', 790, 0.58, mouth='laugh', arm_up=True); label(d, "BENCHED FOR KYLE", WHITE, 880, 86)
        else: d = P(img, 'kyle', 500, 0.6, mouth='o'); tuba(d, 640, 1500, 1.15); notes(d, t); label(d, "KYLE PLAYS THE TUBA TOO", WHITE, 880, 76)
    elif k == 'stars':
        n = int(t >= T(19)); d = C(img, 'sm', 290, 0.56, mouth='smile' if not n else 'flat'); d = P(img, 'co', 790, 0.56, mouth='flat')
        if n == 0: label(d, "HOW MANY STARS DID I GET?", WHITE, 880, 72)
        else:
            bubble(d, 700, 990, 620, 100, "THEY SPELLED IT WRONG", 46); d.rectangle((400, 1560, 680, 1720), fill=WHITE, outline=BK, width=5); text(d, (540, 1610), "SHADOOR", F(FA, 56), fill=BK, stroke=0); text(d, (540, 1680), "0 STARS", F(FA, 40), fill=(210, 30, 40), stroke=0)
    elif k == 'none':
        n = sum(t >= T(i) for i in (21, 22)); d = C(img, 'sm', 540, 0.62, mouth='flat'); board(d, [(s_, (255, 90, 90)) for s_ in ["NO COLLEGE OFFERS", "NO DRAFT NIGHT", "NO JERSEY SALES"][:n + 1]], y0=780, w=760)
    elif k == 'office':
        n = t > T(23) + 2.4; d = P(img, 'greg', 260, 0.52, mouth='smile'); d = C(img, 'so', 700, 0.6, mouth='smug')
        if n: chain(d, 700, 0.6, "POLICY")
        label(d, "THE POLICY CHAIN" if n else "GREG'S INSURANCE OFFICE", WHITE, 880, 78)
    elif k == 'sell':
        n = int(t >= T(25)); d = C(img, 'so', 540, 0.62, mouth='smile' if not n else 'smug', watch=bool(n)); chain(d, 540, 0.62, "POLICY")
        if n == 0: counter(d, "2 POLICIES ALL YEAR", (255, 220, 60), 880, 760)
        else: label(d, "WATCH CELEBRATION. TWICE.", WHITE, 880, 78)
    elif k == 'outro':
        d = C(img, 'ss', 540, 0.58, mouth='smug', watch=True); vote2(d, "STILL IN THE NFL?", "YES", "NO")
