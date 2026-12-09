T = lambda i: SENT[i][0]
HR = (152, 0, 46); HB = (25, 25, 28); HY = (249, 160, 27); BK = (20, 20, 20)
CHARS['bam'] = player('13', (88, 58, 40), HB, numcol=WHITE, stroke=HR, pants=HB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=HR)
CHARS['gi'] = player('7', (78, 52, 36), HB, numcol=WHITE, stroke=HR, pants=HB, hair=(20, 15, 10), style='short', beard='stubble', big=True, trim=HR)
CHARS['spo'] = coach((215, 175, 140), (30, 30, 35), hair=(25, 20, 18), style='short', pants=(30, 30, 35))
CHARS['op'] = player('21', (200, 150, 110), (0, 80, 160), numcol=WHITE, stroke=BK, pants=(0, 80, 160), hair=(40, 30, 20), style='short', beard='stubble', big=True)
CHARS['f1'] = civ((235, 200, 175), hair=(120, 80, 40), style='short', outfit='shirt'); CHARS['f2'] = civ((110, 72, 50), hair=(20, 15, 10), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='BUNS OUT'), dict(k='prac', t=T(1), title='HEAT PRACTICE'), dict(k='cut', t=T(3), title='THE FIX'),
 dict(k='jump', t=T(4), title='LIFTOFF'), dict(k='games', t=T(5), title='EVERY GAME'), dict(k='spo', t=T(6), title='ERIK SPOELSTRA'),
 dict(k='bar', t=T(7), title='THE BROADCAST'), dict(k='gi', t=T(8), title='GIANNIS'), dict(k='no', t=T(9), title='SPOELSTRA'),
 dict(k='post', t=T(10), title='THE POST'), dict(k='fans', t=T(11), title='THE FANS'), dict(k='asg', t=T(12), title='ALL STAR'), dict(k='outro', t=T(13), title='YOU DECIDE')]
CT = court(HR, HB, name='MIAMI'); BG = {s['k']: CT for s in SCENES}
def BACK(img, x, sc=0.62, t=0, out=True, shake=False):
    return backview(img, 'bam', x, FB, sc, t=t, sag=1.0 if out else 0.0, censor=True, shake=shake)
def scissors(d, x, y, t, s=1.0):
    o = math.sin(t * 16) * 0.3
    for k in (-1, 1): a = math.radians(-90 + k * 12 + k * o * 30); d.line((x, y, x + math.cos(a) * 110 * s, y + math.sin(a) * 110 * s), fill=(180, 180, 190), width=int(12 * s))
    for k in (-1, 1): d.ellipse((x + k * 30 * s - 22 * s, y + 20 * s, x + k * 30 * s + 22 * s, y + 64 * s), outline=HR, width=int(9 * s))
def sign(d, x, y, txt, col=WHITE):
    d.line((x, y + 60, x, y + 230), fill=(140, 100, 60), width=10); d.rounded_rectangle((x - 150, y - 60, x + 150, y + 70), 10, fill=col, outline=BK, width=6)
    text(d, (x, y + 5), txt, F(FA, 44), fill=HR, stroke=0)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = BACK(img, 540, 0.66, t=t, shake=True); label(d, "BAM ADEBAYO", WHITE, 880, 84)
    elif k == 'prac':
        if t < T(2): d = P(img, 'bam', 540, 0.64, mouth='smile'); label(d, "HEAT PRACTICE", WHITE, 880, 84)
        else: d = P(img, 'bam', 540, 0.64, mouth='flat', fb=FB + int(abs(math.sin(t * 5)) * -20)); bubble(d, 540, 955, 640, 140, "THESE SHORTS ARE\nTOO TIGHT", 52)
    elif k == 'cut':
        d = BACK(img, 540, 0.64, t=t, out=t >= T(3) + 1.0); scissors(d, 800, 1420, t, 2.2); label(d, "SO HE CUT OUT THE BACK", WHITE, 880, 76)
    elif k == 'jump':
        h = abs(math.sin((t - T(4)) * 2.2)) * 330; d = P(img, 'bam', 540, 0.6, fb=int(FB - h), mouth='laugh', arm_up=True); speedlines(d, 540, 1700, t); label(d, "HIGHER THAN EVER", (255, 200, 60), 880, 90)
    elif k == 'games':
        d = BACK(img, 540, 0.64, t=t, shake=True); label(d, "EVERY. SINGLE. GAME.", WHITE, 880, 84)
    elif k == 'spo':
        if t < T(6) + 2.4: d = P(img, 'spo', 540, 0.62, mouth='yell', arm_up=True); label(d, "\"BAM, NO!\"", WHITE, 880, 100)
        elif t < T(6) + 5.4: d = P(img, 'bam', 540, 0.56, fb=1900, mouth='smug'); board(d, [("TRIPLE DOUBLE", (255, 200, 60)), ("FIRST GAME", WHITE)], 900)
        else:
            d = P(img, 'spo', 330, 0.56, mouth='flat'); d.rounded_rectangle((560, 1160, 1000, 1520), 20, fill=HB, outline=BK, width=6)
            d.rectangle((690, 1240, 870, 1360), fill=(88, 58, 40)); text(d, (780, 1440), "CUTOUT EDITION", F(FA, 36), fill=HY, stroke=0); scissors(d, 960, 1180, t, 0.6)
            label(d, "SEW THE CUTOUTS IN. EVERY PAIR.", WHITE, 880, 64)
    elif k == 'bar':
        d.rounded_rectangle((60, 940, 1020, 1840), 16, outline=(220, 30, 40), width=10); text(d, (170, 990), "LIVE", F(FA, 50), fill=(220, 30, 40), stroke=0)
        x = 300 + ((t - T(7)) * 150) % 500; d = BACK(img, x, 0.58, t=t, shake=True); label(d, "BLACK BAR ON EVERY BACKPEDAL", WHITE, 880, 64)
    elif k == 'gi':
        d = P(img, 'gi', 320, 0.6, mouth='o', eyes='wide'); BACK(img, 760, 0.56, t=t); d = ImageDraw.Draw(img); bubble(d, 320, 1020, 520, 150, "IS THIS A\nMIAMI THING?", 50)
    elif k == 'no':
        d = P(img, 'spo', 540, 0.62, mouth='yell', arm_up=True); label(d, "\"ABSOLUTELY NOT.\"", WHITE, 880, 96)
    elif k == 'post':
        d = P(img, 'op', 360, 0.6, mouth='o', eyes='wide'); BACK(img, 700, 0.6, t=t, shake=True); d = ImageDraw.Draw(img)
        text(d, (360, 1090), "?!", F(FA, 120), fill=(255, 200, 60), stroke=8); label(d, "NOWHERE TO LOOK", WHITE, 880, 84)
    elif k == 'fans':
        for x, key in ((230, 'f1'), (540, 'f2'), (850, 'f1')): P(img, key, x, 0.46, fb=1880, mouth='laugh', arm_up=True)
        d = ImageDraw.Draw(img); sign(d, 280, 1120, "FREE THE"); sign(d, 800, 1120, "BUNS"); label(d, "FREE THE BUNS", (255, 200, 60), 880, 90)
    elif k == 'asg':
        if t < T(12) + 2.4: d = P(img, 'bam', 540, 0.56, fb=1900, mouth='laugh', arm_up=True); board(d, [("ALL STAR", (255, 200, 60)), ("BAM ADEBAYO", WHITE)], 900)
        else: d = BACK(img, 540, 0.52, t=t); board(d, [("NEW NBA RULE", (255, 200, 60)), ("THE BAM RULE", WHITE)], 920)
    elif k == 'outro':
        d = BACK(img, 540, 0.6, t=t, shake=True); vote2(d, "SHOULD EVERY CENTER DO IT?", "YES", "NO")
