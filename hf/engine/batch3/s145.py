T = lambda i: SENT[i][0]
HR = (225, 58, 62); BK = (20, 20, 20); DDS = (190, 140, 105)
CHARS['dd'] = player('5', DDS, HR, numcol=WHITE, stroke=BK, pants=HR, hair=(45, 32, 22), style='short', trim=WHITE)
CHARS['tm'] = player('7', (150, 100, 70), HR, numcol=WHITE, stroke=BK, pants=HR, hair=(20, 15, 10), style='short', beard='stubble', trim=WHITE)
CHARS['tm2'] = player('8', (235, 205, 185), HR, numcol=WHITE, stroke=BK, pants=HR, hair=(60, 45, 30), style='short', big=True, trim=WHITE)
CHARS['pg'] = player('3', (110, 72, 50), (20, 60, 140), numcol=WHITE, stroke=BK, pants=(20, 60, 140), hair=(20, 15, 10), style='short')
CHARS['co'] = coach((225, 190, 165), (40, 40, 45), hair=(90, 70, 50), style='balding', pants=(40, 40, 45))
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['an'] = civ((225, 195, 170), hair=(80, 60, 40), style='swoop', outfit='shirt')
FANS = [civ(c, hair=h, style=s) for c, h, s in [((235, 200, 175), (90, 60, 30), 'short'), ((120, 80, 55), (20, 15, 10), 'short'), ((200, 150, 110), (40, 30, 20), 'swoop'), ((240, 210, 190), (200, 170, 90), 'swoop')]]
for _i, _c in enumerate(FANS): CHARS['f%d' % _i] = _c
for _k in ('dd', 'tm', 'tm2', 'pg'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='NIPPLE FACE'), dict(k='warm', t=T(1), title='ATLANTA'), dict(k='face', t=T(3), title='THE FACE'),
 dict(k='how', t=T(8), title='SOMEHOW'), dict(k='team', t=T(10), title='THE TEAMMATES'), dict(k='def', t=T(12), title='THE DEFENSE'),
 dict(k='film', t=T(18), title='THE FILM ROOM'), dict(k='store', t=T(19), title='THE TEAM STORE'), dict(k='ref', t=T(22), title='THE REFS'),
 dict(k='booth', t=T(23), title='THE BROADCAST'), dict(k='lead', t=T(24), title='BY CHRISTMAS'), dict(k='kids', t=T(25), title='THE KIDS'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(HR, BK, name='ATLANTA')
def film():
    im = grad((20, 20, 30), (40, 40, 55)); d = ImageDraw.Draw(im); d.rectangle((140, 950, 940, 1400), fill=(235, 235, 240), outline=(80, 80, 90), width=10); d.rectangle((0, 1600, W, H), fill=(50, 45, 40)); return im
FILM = film(); BG = {s['k']: (FILM if s['k'] == 'film' else CT) for s in SCENES}
def nface(d, x, fb, sc, t=0, skin=DDS):
    hx, hy, S = sp(x, fb, sc, 450, 400); S = sc * 1.25
    d.ellipse((hx - 130 * S, hy - 125 * S, hx + 130 * S, hy + 125 * S), fill=skin, outline=BK, width=max(2, int(5 * S)))
    r = 100 * S * (1 + 0.03 * math.sin(t * 5)); d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=(205, 130, 115), outline=(120, 60, 50), width=max(2, int(5 * S)))
    r2 = r * 0.45; d.ellipse((hx - r2, hy - r2, hx + r2, hy + r2), fill=(170, 90, 80))
def DD(img, x, sc=0.62, fb=None, t=0, **kw):
    fb = FB if fb is None else fb; d = P(img, 'dd', x, sc, fb=fb, **kw); nface(d, x, fb, sc, t); return d
def mask(d, x, fb, sc):
    nface(d, x, fb, sc, 0, skin=(225, 190, 165))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = DD(img, 540, 0.66, t=t); label(d, "DYSON DANIELS", WHITE, 880, 96)
    elif k == 'warm':
        if t < T(2): d = P(img, 'dd', 540, 0.6, mouth='smile'); label(d, "ATLANTA", WHITE, 880, 110)
        else:
            x = 200 + (t - T(2)) * 70; d = DD(img, x, 0.58, t=t)
            for i, xx in enumerate((760, 960)): P(img, 'f%d' % i, xx, 0.44, fb=1880, mouth='o', eyes='wide')
            d = ImageDraw.Draw(img); label(d, "NUMBER 5 WALKS OUT. GASP.", WHITE, 880, 74)
    elif k == 'face':
        d = DD(img, 540, 0.78, fb=FB + 220, t=t)
        lab = "HIS FACE WAS GONE" if t < T(4) else ("ONE GIANT NIPPLE" if t < T(5) else ("NO EYES." if t < T(6) else ("NO NOSE." if t < T(7) else "DEAD CENTER")))
        label(d, lab, WHITE, 880, 96)
    elif k == 'how':
        d = DD(img, 540, 0.62, t=t, arm_up=t >= T(9)); label(d, "HE CAN STILL SEE" if t < T(9) else "HE CAN STILL TALK", WHITE, 880, 90)
        if t >= T(9): bubble(d, 540, 1000, 300, 100, "G'DAY.", 56)
    elif k == 'team':
        d = DD(img, 540, 0.58, t=t); P(img, 'tm', 190, 0.5, fb=1880, mouth='o', eyes='wide'); P(img, 'tm2', 890, 0.5, fb=1880, mouth='flat'); d = ImageDraw.Draw(img)
        label(d, "WHERE DO WE LOOK?" if t < T(11) else "DYSON DOES NOT CARE", WHITE, 880, 84)
    elif k == 'def':
        if t < T(14): d = DD(img, 700, 0.58, t=t); P(img, 'pg', 300, 0.56, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); label(d, "THEY LOOK. THEY FREEZE.", WHITE, 880, 84)
        elif t < T(17):
            n = min(3, 1 + int((t - T(14)) / 0.7)); d = DD(img, 540, 0.6, t=t, arm_up=True)
            for i in range(n): text(d, (260 + i * 280, 1080), "STEAL!", F(FA, 70), fill=(255, 220, 80), stroke=6)
        else: d = P(img, 'pg', 540, 0.6, mouth='o', eyes='wide'); sweat(d, 540, FB, 0.6, t); ball(img, 680, 1700, 1.0, t * 100); d = ImageDraw.Draw(img); label(d, "CAN'T DRIBBLE UNDER THAT STARE", WHITE, 880, 66)
    elif k == 'film':
        d.ellipse((380, 1015, 700, 1335), fill=(225, 190, 165), outline=BK, width=5); d.ellipse((430, 1065, 650, 1285), fill=(205, 130, 115), outline=(120, 60, 50), width=5); d.ellipse((490, 1125, 590, 1225), fill=(170, 90, 80)); P(img, 'co', 540, 0.5, fb=1880, mouth='o', eyes='wide', arm_up=True); d = ImageDraw.Draw(img)
        label(d, "PAUSE. LOOK AWAY.", WHITE, 880, 90)
    elif k == 'store':
        if t < T(20):
            d.rounded_rectangle((200, 960, 880, 1460), 20, fill=(240, 240, 245), outline=BK, width=8); text(d, (540, 1020), "HAWKS TEAM STORE", F(FA, 52), fill=HR, stroke=0)
            for i in range(3): x = 330 + i * 210; d.ellipse((x - 70, 1120, x + 70, 1260), fill=(225, 190, 165), outline=BK, width=4); d.ellipse((x - 45, 1145, x + 45, 1235), fill=(205, 130, 115)); d.ellipse((x - 20, 1170, x + 20, 1210), fill=(170, 90, 80))
            label(d, "FOAM NIPPLE MASKS", WHITE, 880, 90)
        else:
            for i, x in enumerate((160, 420, 680, 930)): P(img, 'f%d' % i, x, 0.44, fb=1880, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img); mask(d, x, 1880, 0.44)
            label(d, "EVERY HOME GAME" if t < T(21) else "A SEA OF NIPPLES", WHITE, 880, 90)
    elif k == 'ref':
        d = P(img, 'ref', 320, 0.6, mouth='o'); DD(img, 760, 0.58, t=t); d = ImageDraw.Draw(img); text(d, (320, 1080), "?", F(FA, 120), fill=WHITE, stroke=8); label(d, "NO EYE CONTACT. NO EYES.", WHITE, 880, 74)
    elif k == 'booth':
        d.rounded_rectangle((80, 980, 1000, 1500), 20, fill=(40, 40, 50), outline=BK, width=10); d.rectangle((110, 1010, 970, 1470), fill=(90, 140, 200))
        P(img, 'an', 540, 0.6, mouth='yell'); d = ImageDraw.Draw(img); bubble(d, 540, 1100, 620, 120, "THE NIPPLE FROM\nDOWN UNDER!", 52)
    elif k == 'lead':
        d = DD(img, 540, 0.6, t=t, arm_up=True); counter(d, "STEALS LEADER BY CHRISTMAS", (255, 220, 80), 1000)
    elif k == 'kids':
        for i, x in enumerate((200, 540, 880)): P(img, 'f%d' % i, x, 0.38, fb=1880, mouth='laugh'); d = ImageDraw.Draw(img); mask(d, x, 1880, 0.38)
        label(d, "YOUTH LEAGUE NIPPLE FACES", WHITE, 880, 78)
    elif k == 'outro':
        d = DD(img, 540, 0.62, t=t); vote2(d, "EVERY DEFENDER GETS ONE?", "YES", "NO")
