T = lambda i: SENT[i][0]
PB = (0, 133, 202); PK = (25, 25, 28); PS = (190, 195, 200); BK = (20, 20, 20); DW = (170, 115, 80)
CHARS['dw'] = player('', DW, PK, numcol=WHITE, stroke=PB, pants=PS, hair=(25, 18, 12), style='short', beard='stubble', big=True, trim=PB)
CHARS['by'] = player('', (120, 80, 56), PK, numcol=WHITE, stroke=PB, pants=PS, hair=(20, 15, 10), style='short', beard='stubble')
CHARS['dc'] = coach((215, 170, 135), PK, hair=(45, 35, 28), style='short', beard='stubble')
CHARS['lb'] = player('', (110, 72, 50), (200, 30, 40), numcol=WHITE, stroke=BK, pants=WHITE, hair=(20, 15, 10), style='short', beard='full', big=True)
CHARS['cb'] = player('', (190, 140, 100), (200, 30, 40), numcol=WHITE, stroke=BK, pants=WHITE, hair=(30, 20, 12), style='short')
CHARS['lo'] = civ((225, 190, 165), hair=(110, 110, 110), style='balding', outfit='suit')
CHARS['eq'] = civ((230, 195, 170), hair=(90, 70, 50), style='short', outfit='polo')
CHARS['fan'] = civ((200, 150, 115), hair=(40, 30, 20), style='short', outfit='shirt')
CHARS['fan2'] = civ((120, 80, 56), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='THE HOLE'), dict(k='prac', t=T(1), title='PANTHERS PRACTICE'), dict(k='snip', t=T(3), title='THE SCISSORS'),
 dict(k='steam', t=T(4), title='STEAM'), dict(k='bryce', t=T(6), title='BRYCE YOUNG'), dict(k='coach', t=T(7), title='DAVE CANALES'),
 dict(k='tunnel', t=T(8), title='SUNDAY'), dict(k='tv', t=T(10), title='THE BROADCAST'), dict(k='route', t=T(11), title='RUNNING ROUTES'),
 dict(k='lb', t=T(12), title='LINEBACKERS'), dict(k='slip', t=T(13), title='THE PUDDLE'), dict(k='stats', t=T(14), title='WIDE OPEN'),
 dict(k='wiggle', t=T(18), title='THE WIGGLE'), dict(k='letter', t=T(19), title='THE LEAGUE'), dict(k='laundry', t=T(21), title='LAUNDRY'),
 dict(k='towels', t=T(22), title='THE FANS'), dict(k='outro', t=T(23), title='YOU DECIDE')]
ST = stadium(PB, PK); LR = lockerroom(PB)
def prac_bg():
    im = grad((150, 200, 240), (210, 235, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 1450, W, H), fill=(70, 150, 70))
    for y in range(1500, H, 90): d.line((0, y, W, y), fill=(240, 240, 240), width=6)
    return im
def office_bg2():
    im = grad((200, 205, 215), (230, 232, 238)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(120, 90, 60))
    d.rectangle((640, 980, 960, 1240), fill=(250, 250, 250), outline=BK, width=6); return im
PR = prac_bg(); OF = office_bg2()
BG = {s['k']: (PR if s['k'] in ('prac', 'snip', 'steam', 'bryce', 'coach') else LR if s['k'] in ('laundry',) else OF if s['k'] == 'letter' else ST) for s in SCENES}
def steam(d, cx, fb, sc, t, col=(235, 235, 240)):
    hx, hy, S = sp(cx, fb, sc, 450, 860)
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1; x = hx + (i - 1.5) * 60 * S + math.sin(ph * 6 + i) * 20
        d.ellipse((x - 36 * S, hy - ph * 320 * S - 28 * S, x + 36 * S, hy - ph * 320 * S + 28 * S), outline=col, width=max(2, int(6 * S)))
def puffs(d, x, y, t, n=4):
    for i in range(n):
        ph = (t * 1.2 + i / n) % 1; r = 20 + ph * 50
        d.ellipse((x - ph * 160 - r, y - ph * 40 - r, x - ph * 160 + r, y - ph * 40 + r), fill=(200, 225, 245), outline=(150, 180, 210), width=3)
def scissors(d, x, y, t):
    a = math.sin(t * 14) * 0.4
    for s in (-1, 1):
        ang = a * s; dx, dy = math.cos(ang) * 110, math.sin(ang) * 110
        d.line((x, y, x - dx, y - dy * s), fill=(180, 185, 195), width=14)
        d.ellipse((x + dx * 0.5 - 26, y + dy * 0.5 * s - 26, x + dx * 0.5 + 26, y + dy * 0.5 * s + 26), outline=(220, 60, 60), width=10)
def towel(d, x, y, t, col=WHITE):
    w = math.sin(t * 8 + x) * 30
    d.polygon([(x, y), (x + 90, y - 10 + w), (x + 100, y + 70 + w), (x + 5, y + 80)], fill=col, outline=BK)
def BV(img, key, cx, fb, sc, t=0, sag=0.0, censor=True, shake=False):
    d = backview(img, key, cx, fb, sc, t=t, sag=sag, censor=False, shake=shake)
    if sag > 0.3:
        if shake: cx += math.sin(t * 9) * 6 * sc * 1.25
        x0, y0 = sp(cx, fb, sc, 330, 770)[:2]; x1, y1 = sp(cx, fb, sc, 570, 990)[:2]; rnd = random.Random(int(t * 4))
        n = 5; cw = (x1 - x0) / n; rows = 5; ch_ = (y1 - y0) / rows
        for i in range(n):
            for j in range(rows):
                v = rnd.randint(-25, 25); c = tuple(max(0, min(255, q + v)) for q in DW)
                d.rectangle((x0 + i * cw, y0 + j * ch_, x0 + (i + 1) * cw, y0 + (j + 1) * ch_), fill=c)
        d.rectangle((x0, y0, x1, y1), outline=BK, width=max(2, int(5 * sc)))
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'dw', 540, 0.64, mouth='smug'); label(d, "DARREN WALLER: THE HOLE", WHITE, 880, 74)
    elif k == 'prac':
        n = int(t >= T(2)); d = P(img, 'dw', 540, 0.62, mouth='flat' if n else 'smile'); sweat(d, 540, FB, 0.62, t)
        if n == 0: label(d, "PRACTICE IN CHARLOTTE", WHITE, 880, 78)
        else: bubble(d, 540, 990, 560, 100, "THESE PANTS ARE HOT", 48)
    elif k == 'snip':
        n = int(t >= T(3) + 2.2); d = BV(img, 'dw', 540, FB, 0.64, t=t, sag=min(1.0, (t - T(3)) / 2.0), censor=True)
        if n == 0: scissors(d, 760, 1350, t)
        label(d, ["SNIP SNIP", "A BIG ROUND HOLE"][n], WHITE, 880, 80)
    elif k == 'steam':
        n = int(t >= T(5)); d = BV(img, 'dw', 540, FB, 0.64, t=t, sag=1.0, censor=True); steam(d, 540, FB, 0.64, t)
        label(d, ["STEAM CAME OUT", "THE WHOLE FIELD WENT QUIET"][n], WHITE, 880, 74)
    elif k == 'bryce':
        d = P(img, 'by', 540, 0.6, mouth='o', eyes='wide'); bx = 700; by_ = 1500 + min(250, (t - T(6)) * 300)
        ball(img, bx, by_, 0.7); d = ImageDraw.Draw(img); label(d, "BRYCE YOUNG DROPPED THE BALL", WHITE, 880, 70)
    elif k == 'coach':
        n = int(t >= T(7) + 2.5); d = P(img, 'dc', 540, 0.62, mouth='flat', eyes=None if n else 'wide')
        d.rectangle((640, 1400, 800, 1600), fill=(230, 220, 190), outline=BK, width=5)
        label(d, ["COACH STARES AT HIS CLIPBOARD", "SAW NOTHING"][n], WHITE, 880, 70 if n == 0 else 80)
    elif k == 'tunnel':
        n = int(t >= T(9) + 2.5)
        if n == 0: d = P(img, 'dw', 540, 0.6, mouth='laugh', arm_up=True); label(d, "SUNDAY: OUT OF THE TUNNEL", WHITE, 880, 72)
        else: d = BV(img, 'dw', 540, FB, 0.62, t=t, sag=1.0, censor=True); d.rounded_rectangle((120, 1080, 300, 1200), 16, fill=(40, 40, 45), outline=BK, width=5); d.ellipse((260, 1110, 330, 1170), fill=(60, 60, 70), outline=BK, width=4); label(d, "THE CAMERA FOUND IT", WHITE, 880, 78)
    elif k == 'tv':
        d = BV(img, 'dw', 540, FB, 0.6, t=t, sag=1.0, censor=True)
        x0, y0, x1, y1 = 400, 1500, 680, 1760; rnd = random.Random(int(t * 4))
        for i in range(5):
            for j in range(5):
                v = rnd.randint(-25, 25); c = tuple(max(0, min(255, q + v)) for q in (150, 150, 160))
                d.rectangle((x0 + i * 56, y0 + j * 52, x0 + (i + 1) * 56, y0 + (j + 1) * 52), fill=c)
        tvframe(d); label(d, "A GIANT BLURRY BOX, ALL GAME", WHITE, 880, 70)
    elif k == 'route':
        x = 300 + ((t - T(11)) * 120) % 500; d = P(img, 'dw', x, 0.56, mouth='smile'); puffs(d, x - 90, 1480, t)
        label(d, "A LITTLE CLOUD OF SWEAT", WHITE, 880, 78)
    elif k == 'lb':
        d = P(img, 'lb', 330, 0.58, mouth='o', eyes='wide', angle=-8); d = BV(img, 'dw', 780, FB, 0.56, t=t, sag=1.0, censor=True)
        bubble(d, 330, 990, 420, 100, "NOT FROM BEHIND", 46)
    elif k == 'slip':
        p = min(1, (t - T(13) - 1.5) / 2.0) if t > T(13) + 1.5 else 0
        d.ellipse((250, 1780, 700, 1860), fill=(160, 200, 235), outline=(100, 140, 180), width=4)
        d = P(img, 'cb', 400 + p * 500, 0.56, mouth='o', eyes='wide', angle=-25 * p)
        label(d, ["A PUDDLE AT THE LINE", "SLID RIGHT OUT OF BOUNDS"][int(p >= 0.5)], WHITE, 880, 74)
    elif k == 'stats':
        n = sum(t >= T(i) for i in (15, 16, 17)); d = P(img, 'dw', 540, 0.62, mouth='laugh' if n else 'smile', arm_up=n > 0)
        if n == 0: label(d, "WIDE OPEN ALL DAY", WHITE, 880, 80)
        else: counter(d, ["8 CATCHES", "140 YARDS", "2 TOUCHDOWNS"][n - 1], PB, 900)
    elif k == 'wiggle':
        d = BV(img, 'dw', 540, FB, 0.6, t=t, sag=1.0, censor=True, shake=True)
        d = P(img, 'fan', 140, 0.36, fb=1900, mouth='o', eyes='wide'); d = P(img, 'fan2', 940, 0.36, fb=1900, mouth='o', eyes='wide')
        label(d, "THE FRONT ROW COVERED THEIR EYES", WHITE, 880, 64)
    elif k == 'letter':
        n = int(t >= T(20)); d = P(img, 'lo', 300, 0.56, mouth='flat')
        if n == 0: text(d, (800, 1110), "DEAR PANTHERS", F(FA, 40), fill=BK, stroke=0); label(d, "THE LEAGUE SENT A LETTER", WHITE, 880, 76)
        else: scoreboard(d, "PANTHERS WIN", "WALLER: 2 TD", y=1110); label(d, "THEY SENT BACK THE SCOREBOARD", WHITE, 880, 66)
    elif k == 'laundry':
        d = P(img, 'eq', 330, 0.56, mouth='o'); d.rectangle((620, 1380, 960, 1760), fill=(230, 232, 236), outline=BK, width=6); d.ellipse((690, 1470, 890, 1670), fill=(150, 190, 230), outline=BK, width=6)
        label(d, "WASHED TWICE", WHITE, 880, 84)
    elif k == 'towels':
        d = P(img, 'fan', 300, 0.5, mouth='laugh'); d = P(img, 'fan2', 780, 0.5, mouth='laugh')
        towel(d, 380, 1480, t); towel(d, 860, 1480, t, col=PB); label(d, "FANS BRING TOWELS", WHITE, 880, 80)
    elif k == 'outro':
        d = P(img, 'dw', 330, 0.58, mouth='smug'); vote2(d, "SHOULD EVERY TE CUT ONE?", "YES", "NO")
