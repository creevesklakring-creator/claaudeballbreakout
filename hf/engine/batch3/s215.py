T = lambda i: SENT[i][0]
NV = (12, 35, 64); GR = (120, 190, 32); PU = (85, 37, 130); GO = (253, 185, 39); BK = (20, 20, 20); AS = (100, 66, 46)
def bp(num, skin, shirt, trim, **kw): return dict(player(num, skin, shirt, numcol=WHITE, stroke=trim, pants=shirt, trim=trim, **kw), bball=True)
CHARS['ae'] = bp('5', AS, NV, GR, hair=(20, 15, 10), style='short', beard='stubble')
CHARS['aec'] = dict(civ(AS, hair=(20, 15, 10), style='short', beard='stubble', outfit='jersey'), shirt=(60, 60, 70), pants=(40, 40, 46), trim=(90, 90, 100))
CHARS['ld'] = bp('77', (236, 204, 180), GO, PU, hair=(110, 78, 46), style='swoop', beard='full')
SCENES = [dict(k='intro', t=0.0, title='LUKA VS ANT'), dict(k='wed', t=T(1), title='WEDNESDAY NIGHT'), dict(k='q1', t=T(3), title='FIRST QUARTER'), dict(k='bench', t=T(7), title='ANT'),
 dict(k='phone', t=T(10), title='IN THIS WORLD'), dict(k='gym', t=T(13), title='THE WORK'), dict(k='cook', t=T(17), title='THE REAL WORLD'), dict(k='nba', t=T(21), title='ALL NBA'),
 dict(k='rematch', t=T(25), title='THE REMATCH'), dict(k='outro', t=T(27), title='YOU DECIDE')]
CT = court(NV, GR, name='MINNESOTA'); GY = lockerroom(NV); NB = night_bg((40, 40, 50))
BG = {s['k']: (GY if s['k'] == 'gym' else NB if s['k'] == 'phone' else CT) for s in SCENES}
def phone(d, x, y, s=1.0, txt='', red=False):
    d.rounded_rectangle((x - 70 * s, y - 130 * s, x + 70 * s, y + 130 * s), int(20 * s), fill=BK, outline=(120, 120, 130), width=6); d.rectangle((x - 58 * s, y - 112 * s, x + 58 * s, y + 112 * s), fill=(240, 240, 245))
    if txt: text(d, (x, y), txt, F(FA, int(22 * s)), fill=(200, 30, 40) if red else BK, stroke=0)
def xmark(d, x, y, r=90): d.line((x - r, y - r, x + r, y + r), fill=(220, 30, 40), width=18); d.line((x - r, y + r, x + r, y - r), fill=(220, 30, 40), width=18)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': P(img, 'ld', 300, 0.58, mouth='smug'); d = P(img, 'ae', 790, 0.56, mouth='o'); tears(d, 790, FB, .56, t); label(d, "LUKA VS ANT" if t < 2.4 else "WHAT IF ANT DIDN'T CRY?", WHITE, 880, 88)
    elif k == 'wed': n = int(t >= T(2)); d = P(img, 'ld', 540, 0.62, mouth='smile'); label(d, ["PICTURE IT", "WEDNESDAY, MINNESOTA"][n], WHITE, 880, 92)
    elif k == 'q1':
        n = sum(t >= T(i) for i in (4, 5, 6)); scoreboard(d, ["LUKA: 31", "31", "IN ONE QUARTER", "LUKA: 42, LAKERS WIN"][n], "LAKERS AT TIMBERWOLVES"); d = P(img, 'ld', 540, 0.42, mouth='smug', arm_up=n == 3)
    elif k == 'bench':
        n = sum(t >= T(i) for i in (8, 9)); d.rectangle((100, 1640, 980, 1690), fill=(120, 90, 60), outline=BK, width=6); d = P(img, 'aec', 540, 0.56, mouth='flat' if n < 2 else 'o', eyes='side_l')
        if n == 2: tears(d, 540, FB, .56, t)
        label(d, ["ANT DIDN'T EVEN PLAY", "STREET CLOTHES", "STILL TOOK IT PERSONAL"][n], WHITE, 880, 86)
    elif k == 'phone':
        n = sum(t >= T(i) for i in (11, 12)); d = P(img, 'aec', 330, 0.56, mouth='flat'); phone(d, 790, 1450, 1.6, ["PUT DOWN", "NO SAD POSTS", "3 AM: NOTHING"][n]); xmark(d, 790, 1450) if n else None
        label(d, ["THE PHONE GOES DOWN", "NO SAD POSTS", "NO 3 AM STORIES"][n], WHITE, 880, 86)
    elif k == 'gym':
        n = sum(t >= T(i) for i in (14, 15, 16)); d = P(img, 'ae', 330, 0.58, mouth='flat', eyes='angry', arm_up=n == 1); 
        if n == 1: counter(d, "THREES: 1,000", (120, 230, 120))
        if n == 3: phone(d, 800, 1450, 1.4, "LUKA FILM")
        label(d, ["HE JUST GOES TO THE GYM", "A THOUSAND THREES", "HILLS AT 6 AM", "STUDYING THE STEP BACK"][n], WHITE, 880, 82)
    elif k == 'cook':
        n = sum(t >= T(i) for i in (18, 19, 20)); d = P(img, 'ld', 330, 0.56, mouth='smile', arm_up=n > 0)
        if n: text(d, (800, 1300), ["", "42", "42 AGAIN", "555-4242"][n], F(FA, [0, 200, 110, 100][n]), fill=GO)
        label(d, ["LUKA KEEPS COOKING", "FORTY TWO", "THEN FORTY TWO AGAIN", "A PHONE NUMBER"][n], WHITE, 880, 86)
    elif k == 'nba':
        n = sum(t >= T(i) for i in (22, 23, 24)); d = P(img, 'ae', 300, 0.52, mouth='flat' if n < 2 else 'o') if n < 2 else P(img, 'ld', 300, 0.52, mouth='smug')
        if n == 1: text(d, (780, 1300), "1ST TEAM: 0", F(FA, 80), fill=(230, 60, 60))
        if n >= 2: [d.rounded_rectangle((560 + i * 90, 1200 - i * 20, 640 + i * 90, 1420), 10, fill=GO, outline=BK, width=4) for i in range(5)]
        label(d, ["THE NEXT FACE OF THE LEAGUE", "NO FIRST TEAM ALL NBA", "LUKA HAS FIVE", "FIVE"][n], WHITE, 880, 82)
    elif k == 'rematch':
        n = int(t >= T(26)); P(img, 'ae', 280, 0.46, mouth='flat', eyes='angry'); d = P(img, 'ld', 790, 0.46, mouth='smug', arm_up=n == 1)
        if n: scoreboard(d, "LUKA: 42", "THE REMATCH", y=1150)
        label(d, ["QUIET, HEALTHY, READY", "42 ANYWAY"][n], WHITE, 880, 88)
    elif k == 'outro': P(img, 'ld', 300, 0.52, mouth='smug'); d = P(img, 'ae', 790, 0.52, mouth='flat'); vote2(d, "WHO OWNS WHO?", "LUKA", "ANT")
