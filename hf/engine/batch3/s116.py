T = lambda i: SENT[i][0]
BO = (251, 79, 20); BK = (20, 20, 20)
CHARS['ch'] = player('1', (85, 55, 38), BO, numcol=BK, stroke=WHITE, pants=BK, hair=(20, 15, 10), style='short', beard='full', trim=BK)
CHARS['jb'] = player('9', (235, 200, 175), BO, numcol=BK, stroke=WHITE, pants=BK, hair=(110, 80, 50), style='short', trim=BK)
CHARS['zt'] = coach((235, 200, 180), BK, hair=(110, 80, 50), style='short', pants=BK)
CHARS['op'] = player('55', (200, 150, 110), (60, 80, 140), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(40, 30, 20), style='short', beard='stubble')
CHARS['op2'] = player('90', (110, 72, 50), (60, 80, 140), numcol=WHITE, stroke=BK, pants=(200, 200, 205), hair=(20, 15, 10), style='short')
CHARS['ref'] = civ((225, 190, 160), hair=(90, 70, 50), style='short', outfit='ref')
CHARS['nun'] = civ((240, 210, 190), hair=(20, 20, 25), style='short', outfit='robe')
SCENES = [dict(k='intro', t=0.0, title='CHEEKS OUT'), dict(k='city', t=T(1), title='CINCINNATI'), dict(k='capt', t=T(2), title='THE COIN TOSS'),
 dict(k='cheeks', t=T(4), title="JA'MARR CHASE"), dict(k='silence', t=T(5), title='TOTAL SILENCE'), dict(k='taylor', t=T(9), title='ZAC TAYLOR'),
 dict(k='burrow', t=T(10), title='JOE BURROW'), dict(k='fight', t=T(11), title='COUNTERMEASURES'), dict(k='moves', t=T(15), title='NEW MOVES'),
 dict(k='rule', t=T(19), title='THE NEW RULE'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FIELD = stadium(BO, BK); LOCK = lockerroom((120, 50, 20))
BG = dict(intro=FIELD, city=FIELD, capt=FIELD, cheeks=FIELD, silence=FIELD, taylor=FIELD, burrow=FIELD, fight=FIELD, moves=FIELD, rule=LOCK, outro=FIELD)
def CHB(img, x, sc=0.62, t=0, shake=False, fb=None):
    fb = FB if fb is None else fb; d = backview(img, 'ch', x, fb, sc, t, sag=1.0, censor=True, shake=shake)
    hx, hy, S = sp(x, fb, sc, 330, 330); d.ellipse((hx - 36 * S, hy - 22 * S, hx + 36 * S, hy + 22 * S), fill=WHITE, outline=BK, width=3); d.ellipse((hx - 30 * S, hy - 12 * S, hx - 6 * S, hy + 12 * S), fill=BK)
    return d
def nun(img, x, sc=0.5, fb=None):
    fb = FB if fb is None else fb; hx, hy, S = sp(x, fb, sc, 450, 300); d = ImageDraw.Draw(img)
    d.ellipse((hx - 250 * S, hy - 250 * S, hx + 250 * S, hy + 330 * S), fill=(25, 25, 30))
    d = P(img, 'nun', x, sc, fb=fb, mouth='o', eyes='wide'); a, b, _ = sp(x, fb, sc, 260, 150); c_, e, _ = sp(x, fb, sc, 640, 200); d.rectangle((a, b, c_, e), fill=WHITE); return d
def blindfold(d, x, sc=0.5, fb=None):
    fb = FB if fb is None else fb; a, b, S = sp(x, fb, sc, 250, 300); c_, e, _ = sp(x, fb, sc, 650, 370); d.rectangle((a, b, c_, e), fill=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = CHB(img, 540, 0.66, t); label(d, "JA'MARR CHASE AT THE COIN FLIP", WHITE, 880, 64)
    elif k == 'city':
        for i in range(7): x = 60 + i * 150; h = 300 + (i * 97) % 350; d.rectangle((x, 1500 - h, x + 120, 1500), fill=(60, 60, 75), outline=BK, width=4)
        label(d, "IT STARTED IN CINCINNATI", WHITE, 880, 76)
    elif k == 'capt':
        d = P(img, 'ch', 250, 0.5, mouth='smug', fb=1880); d = P(img, 'ref', 540, 0.5, fb=1880, mouth='smile', arm_up=t >= T(3)); d = P(img, 'op', 830, 0.5, fb=1880, mouth='flat', eyes='side_l')
        if t >= T(3): coin(d, 700, 1150, 0.8)
        label(d, "CAPTAINS TO MIDFIELD" if t < T(3) else "THE REF HOLDS UP THE COIN", WHITE, 880, 72)
    elif k == 'cheeks':
        if t < T(4) + 2.0: d = P(img, 'ch', 540, 0.64, mouth='smug'); label(d, "NUMBER 1 TURNS AROUND", WHITE, 880, 76)
        else: d = CHB(img, 540, 0.66, t); label(d, "PANTS DOWN. STARES OVER HIS SHOULDER.", WHITE, 880, 54)
    elif k == 'silence':
        d = P(img, 'op', 300, 0.56, mouth='o', eyes='wide'); d = P(img, 'ref', 780, 0.56, mouth='o', eyes='wide')
        if t < T(6): label(d, "TOTAL SILENCE", WHITE, 880, 90)
        elif t < T(7): p = min(1, (t - T(6)) / 0.8); coin(d, 640, int(1100 + p * 650), 0.8); label(d, "THE REF DROPS THE COIN", WHITE, 880, 76)
        elif t < T(8): coin(d, 640, 1770, 1.0, edge=True); label(d, "IT LANDS ON ITS EDGE", WHITE, 880, 80)
        else: coin(d, 640, 1770, 1.0, edge=True); bubble(d, 300, 1100, 420, 130, "\"HEADS IS...\nTHE FACE ONE?\"", 44); label(d, "HEADS OR TAILS?", WHITE, 880, 84)
    elif k == 'taylor':
        d = P(img, 'zt', 540, 0.62, mouth='flat', eyes='side_r')
        if t < T(9) + 2.6: bubble(d, 540, 1050, 640, 130, "\"NOT A TEAM STRATEGY.\"", 50); label(d, "ZAC TAYLOR", WHITE, 880, 84)
        else: counter(d, "COIN TOSS STREAK: 5 WEEKS", (80, 230, 120), y0=1000); label(d, "BENGALS WIN THEM ALL", WHITE, 880, 76)
    elif k == 'burrow':
        d = P(img, 'jb', 540, 0.64, mouth='flat'); shades(d, 540, FB, 0.64); label(d, "BURROW BRINGS SUNGLASSES", WHITE, 880, 74)
    elif k == 'fight':
        if t < T(12): d = P(img, 'op', 300, 0.56, mouth='yell', arm_up=True); d = P(img, 'op2', 780, 0.56, mouth='yell', arm_up=True); label(d, "TEAMS FIGHT BACK", WHITE, 880, 84)
        elif t < T(13):
            d = P(img, 'op', 300, 0.56, mouth='flat'); blindfold(d, 300, 0.56); d = P(img, 'op2', 780, 0.56, mouth='flat'); blindfold(d, 780, 0.56)
            label(d, "CAPTAINS: BLINDFOLDED", WHITE, 880, 76)
        elif t < T(14): d = nun(img, 540, 0.6); label(d, "ANOTHER SENT A NUN", WHITE, 880, 84)
        else: d = CHB(img, 540, 0.62, t); label(d, "NOTHING WORKED", WHITE, 880, 90)
    elif k == 'moves':
        if t < T(16): d = CHB(img, 540, 0.62, t); label(d, "CHASE ADDS MOVES", WHITE, 880, 84)
        elif t < T(17): d = CHB(img, 540, 0.62, t, fb=FB - abs(math.sin(t * 8)) * 60); label(d, "A LITTLE BOUNCE", WHITE, 880, 84)
        elif t < T(18):
            d = CHB(img, 540, 0.62, t, shake=True); x, y, S = sp(540, FB, 0.62, 450, 900)
            if int(t * 6) % 2 == 0:
                for a in range(0, 360, 45): d.line((x + math.cos(math.radians(a)) * 170, y + math.sin(math.radians(a)) * 170, x + math.cos(math.radians(a)) * 230, y + math.sin(math.radians(a)) * 230), fill=WHITE, width=8)
            label(d, "A FULL CLAP", WHITE, 880, 90)
        else: d = CHB(img, 540, 0.62, t, shake=True); bubble(d, 540, 1140, 480, 130, "\"HEADS.\"" if int(t * 1.2) % 2 == 0 else "\"TAILS.\"", 64); label(d, "THE CHEEKS CALL IT", WHITE, 880, 84)
    elif k == 'rule':
        d.rectangle((250, 1000, 830, 1500), fill=(250, 245, 230), outline=BK, width=8); text(d, (540, 1080), "NEW NFL RULE", F(FL, 64), fill=BK, stroke=0)
        text(d, (540, 1250), "COIN FLIPS NOW", F(FL, 54), fill=(200, 40, 40), stroke=0); text(d, (540, 1330), "IN THE LOCKER ROOM", F(FL, 54), fill=(200, 40, 40), stroke=0)
        label(d, "THE LEAGUE STEPS IN", WHITE, 880, 84)
    elif k == 'outro':
        d = CHB(img, 330, 0.54, t, shake=True); d = P(img, 'op', 800, 0.52, mouth='o', eyes='wide', fb=1880)
        vote2(d, "CHEEKS OUT ON THIRD DOWN?", "YES", "NO")
