T = lambda i: SENT[i][0]
CB = (90, 20, 30); CG = (255, 182, 18); LIP = (215, 100, 115)
CHARS['sd'] = player('3', (100, 66, 46), CB, numcol=WHITE, stroke=CG, pants=CG, hair=(20, 15, 10), style='short', beard='full', trim=CG)
CHARS['kp'] = coach((235, 205, 180), (60, 60, 70), hair=(110, 80, 50), style='swoop', beard='full', pants=(40, 40, 50))
CHARS['jd5'] = player('5', (110, 72, 50), CB, numcol=WHITE, stroke=CG, pants=CG, hair=(20, 15, 10), style='short', trim=CG)
CHARS['inj'] = coach((225, 190, 160), WHITE, hair=(150, 110, 70), style='swoop', pants=(60, 60, 70))
SCENES = [dict(k='intro', t=0.0, title='THE LIP WAR'), dict(k='touch', t=T(1), title='THE TOUCH-UP'), dict(k='guard', t=T(3), title='WEEK 1'),
 dict(k='teams', t=T(4), title='STILL GROWING'), dict(k='kp', t=T(5), title='THE UNICORN'), dict(k='war', t=T(9), title='THE WAR'),
 dict(k='game', t=T(13), title='SUNDAY'), dict(k='stands', t=T(18), title='THE STANDS'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FIELD = stadium(CB, CG); CL = clinic_bg(); LOCK = lockerroom((70, 20, 25))
def homebg():
    im = grad((90, 70, 60), (60, 45, 40)); d = ImageDraw.Draw(im); d.rectangle((0, 1560, W, H), fill=(120, 90, 60)); return im
HOME = homebg()
BG = dict(intro=FIELD, touch=CL, guard=LOCK, teams=LOCK, kp=HOME, war=CL, game=FIELD, stands=FIELD, outro=FIELD)
def lips(d, x, y, S, L):
    w, h = 60 * S * L, 22 * S * L ** 0.85
    d.ellipse((x - w, y - h * 1.1, x + w, y + h * 0.15), fill=LIP, outline=(90, 30, 40), width=max(2, int(5 * S)))
    d.ellipse((x - w * 0.95, y - h * 0.1, x + w * 0.95, y + h * 1.2), fill=(200, 85, 100), outline=(90, 30, 40), width=max(2, int(5 * S)))
    d.line((x - w * 0.9, y, x + w * 0.9, y), fill=(90, 30, 40), width=max(2, int(4 * S)))
def LP(img, key, x, sc=0.62, fb=None, L=1.0, **kw):
    fb = FB if fb is None else fb; d = P(img, key, x, sc, fb=fb, mouth='flat', **kw); mx, my, S = mouthpt(x, fb, sc); lips(d, mx, my + 8 * S, S, L); return d
def yacht(d, x, y, s=1.0):
    d.polygon([(x - 200 * s, y), (x + 200 * s, y), (x + 150 * s, y + 70 * s), (x - 170 * s, y + 70 * s)], fill=WHITE, outline=(20, 20, 20))
    d.rectangle((x - 80 * s, y - 70 * s, x + 90 * s, y), fill=WHITE, outline=(20, 20, 20), width=4); d.rectangle((x - 60 * s, y - 55 * s, x + 70 * s, y - 25 * s), fill=(120, 180, 230))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = LP(img, 'sd', 300, 0.6, L=3.0, eyes='side_r'); d = LP(img, 'kp', 790, 0.98, fb=2090, L=3.4, eyes='side_l')
        label(d, "DIGGS VS PORZINGIS", LIP, 880, 84)
    elif k == 'touch':
        d = P(img, 'inj', 820, 0.55, mouth='smile', arm_up=True); x, y, S = sp(820, FB, 0.55, 680, 200); d.line((x, y, x - 80, y + 60), fill=(150, 150, 160), width=12)
        if t < T(2): d = LP(img, 'sd', 330, 0.62, L=1.3); label(d, "ONE LITTLE TOUCH-UP", WHITE, 880, 80)
        else: d = LP(img, 'sd', 330, 0.62, L=2.0, eyes='side_r'); bubble(d, 330, 960, 420, 150, "\"BIGGER.\"", 60)
    elif k == 'guard':
        d = LP(img, 'sd', 540, 1.1, fb=FB + 420, L=3.2, eyes='side_l'); x, y, S = mouthpt(540, FB + 420, 1.1)
        ph = ((t - T(3)) * 1.4) % 1; gx = x + 220 - ph * 200; gy = y - 40 - math.sin(ph * math.pi) * 120
        d.chord((gx - 70, gy - 45, gx + 70, gy + 45), 0, 180, fill=(60, 140, 230), outline=(20, 20, 20), width=5)
        label(d, "THE MOUTHGUARD WON'T FIT", WHITE, 880, 76)
    elif k == 'teams':
        d = LP(img, 'sd', 540, 0.64, L=3.0 + (t - T(4)) * 0.3, mouth=None) if False else LP(img, 'sd', 540, 0.64, L=3.0 + (t - T(4)) * 0.3)
        board(d, [("4TH TEAM IN 4 YEARS", WHITE), ("LIPS: STILL GROWING", LIP)], y0=820, w=720)
    elif k == 'kp':
        if t < T(7):
            d.rectangle((560, 900, 1020, 1200), fill=(15, 15, 20), outline=(60, 60, 70), width=10); d.rectangle((580, 920, 1000, 1180), fill=(90, 150, 70))
            P(img, 'sd', 790, 0.24, fb=1170); d = ImageDraw.Draw(img); mx, my, S = mouthpt(790, 1170, 0.24); lips(d, mx, my, S, 3.0)
            d = P(img, 'kp', 300, 0.78, fb=1950, mouth='o', eyes='wide' if t < T(6) else 'side_r')
            label(d, "PORZINGIS SEES SPORTSCENTER" if t < T(6) else "7'2\". ALL HE SEES IS LIPS.", WHITE, 880 if t < T(6) else 880, 70)
        else:
            img.paste(CL); d = P(img, 'inj', 820, 0.55, mouth='o', eyes='wide'); d = P(img, 'kp', 330, 0.78, fb=1950, mouth='yell', eyes='angry')
            bubble(d, 330, 900, 820, 150, "\"GIVE ME WHAT STEFON GOT.\"" if t < T(8) else "\"THEN DOUBLE IT.\"", 50)
    elif k == 'war':
        if t < T(12):
            Ls = 3.0 + (t - T(9)) * 0.45
            d = LP(img, 'sd', 300, 0.6, L=Ls + (0.6 if t >= T(10) and t < T(11) else 0), eyes='side_r'); d = LP(img, 'kp', 790, 0.98, fb=2010, L=Ls + (0.8 if t >= T(11) else 0), eyes='side_l')
            label(d, step(t, [(T(9), "NOW IT'S A WAR"), (T(10), "DIGGS GOES BACK IN"), (T(11), "PORZINGIS GOES BACK IN")]), LIP, 880, 80)
        else:
            img.paste(grad((120, 190, 240), (60, 130, 200))); d = ImageDraw.Draw(img); d.rectangle((0, 1500, W, H), fill=(40, 110, 180)); yacht(d, 540, 1450, 1.8)
            d = P(img, 'inj', 540, 0.4, fb=1450, mouth='laugh', arm_up=True); label(d, "THE INJECTOR BOUGHT A YACHT", WHITE, 880, 74)
    elif k == 'game':
        if t < T(15):
            d = P(img, 'jd5', 330, 0.62, mouth='yell', arm_up=True); ball(img, 400, 1030, 1.0); d = ImageDraw.Draw(img); label(d, "JAYDEN DANIELS: DEEP BALL", WHITE, 880, 76)
        elif t < T(17):
            d = LP(img, 'sd', 540, 0.66, L=4.6, eyes='up'); mx, my, S = mouthpt(540, FB, 0.66)
            ph = (t - T(15)); by = my - 220 + abs(math.sin(ph * 2.4)) * -260 if t < T(16) + 1.2 else my - 40
            ball(img, 540, int(by), 1.0); d = ImageDraw.Draw(img)
            label(d, "CAN'T SEE OVER HIS LIPS" if t < T(16) else "CAUGHT IT WITH HIS MOUTH", WHITE, 880, 76)
        else:
            d = LP(img, 'sd', 540, 0.66, L=4.6, arm_up=True); mx, my, S = mouthpt(540, FB, 0.66); ball(img, mx, int(my - 30), 0.9); d = ImageDraw.Draw(img)
            text(d, (540, 900), "TOUCHDOWN", F(FL, 120), fill=CG, stroke=10)
    elif k == 'stands':
        d.rounded_rectangle((180, 760, 900, 1120), 20, fill=(20, 20, 25), outline=(80, 80, 90), width=12); d.rectangle((210, 790, 870, 1090), fill=(60, 120, 200)); text(d, (540, 940), "TOUCHDOWN", F(FL, 90), fill=WHITE, stroke=6)
        rise = min(1, (t - T(18)) / 2.5); d = LP(img, 'kp', 540, 1.2, fb=int(2700 - rise * 500), L=5.0, eyes='side_r')
        if t >= T(19): label(d, "HIS LIPS ARE BLOCKING THE JUMBOTRON", WHITE, 700, 60)
    elif k == 'outro':
        d = LP(img, 'sd', 300, 0.55, L=3.0); d = LP(img, 'kp', 790, 0.9, fb=2010, L=3.4); vote2(d, "WHO WINS THE LIP WAR?", "DIGGS", "THE UNICORN")
