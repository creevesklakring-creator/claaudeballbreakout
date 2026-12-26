T = lambda i: SENT[i][0]
BL = (0, 107, 182); OR = (245, 132, 38); BK = (20, 20, 20); HR = (24, 17, 12); PO = (110, 70, 35); POD = (60, 35, 15)
def bp(num, skin, **kw): return dict(player(num, skin, (245, 245, 248), numcol=BL, stroke=OR, pants=(245, 245, 248), trim=OR, **kw), bball=True)
CHARS['jb'] = bp('11', (142, 96, 68), hair=HR, style='short', beard='full'); CHARS['jh'] = bp('3', (176, 126, 92), hair=HR, style='short', beard='stubble')
CHARS['tr'] = civ((226, 186, 158), hair=(90, 60, 36), style='short', outfit='polo')
CHARS['ch'] = civ((232, 194, 170), hair=(120, 120, 124), style='balding', outfit='suit')
CHARS['ch2'] = civ((120, 80, 58), hair=(24, 17, 12), style='short', beard='full', outfit='suit')
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=BL, pants=(50, 56, 80), trim=OR)
SCENES = [dict(k='intro', t=0.0, title='THE BRUNSON MASK'), dict(k='brick', t=T(1), title='ONE BRICK'), dict(k='smudge', t=T(3), title='THE TIMEOUT'),
 dict(k='talk', t=T(4), title='MOTIVATION'), dict(k='ft', t=T(6), title='FREE THROWS'), dict(k='coon', t=T(8), title='THE GARDEN'),
 dict(k='train', t=T(9), title='THE TRAINERS'), dict(k='mask', t=T(12), title='THE MASK'), dict(k='weird', t=T(13), title='SOMETHING WEIRD'),
 dict(k='pray', t=T(16), title='EYES CLOSED'), dict(k='coach', t=T(17), title='THE SECRET'), dict(k='star', t=T(20), title='ALL-STAR'),
 dict(k='outro', t=T(24), title='YOU DECIDE')]
CT = court(BL, OR, name='NEW YORK'); LR = lockerroom(BL); PB = podium_bg((40, 40, 50), (0, 60, 120))
BG = {s['k']: (LR if s['k'] in ('smudge', 'talk', 'train') else PB if s['k'] == 'star' else CT) for s in SCENES}
def JB(img, x, sc=0.6, **kw):
    d = P(img, 'jb', x, sc, **kw); hx, hy, S = sp(x, FB, sc, 450, 330)
    d.chord((hx - 200 * S, hy - 215 * S, hx + 200 * S, hy + 60 * S), 185, 355, fill=HR)
    for s_ in (-1, 1):
        for j in range(3): X = hx + s_ * (190 + j * 14) * S; d.line((X, hy - 60 * S, X + s_ * 10 * S, hy + 200 * S), fill=HR, width=max(4, int(15 * S)))
    return d
def JH(img, x, sc=0.6, smudges=0, **kw):
    d = P(img, 'jh', x, sc, **kw); hx, hy, S = sp(x, FB, sc, 450, 200); d.rounded_rectangle((hx - 200 * S, hy - 30 * S, hx + 200 * S, hy + 40 * S), int(20 * S), fill=WHITE, outline=BK, width=4)
    fx, fy, S = sp(x, FB, sc, 450, 380)
    spots = ((-120, 30), (120, 30), (-60, 120), (80, 130), (0, -40), (-150, -50), (150, -50))
    for i in range(min(smudges, len(spots))):
        ox, oy = spots[i]; r = 42 * S; d.ellipse((fx + ox * S - r * 1.3, fy + oy * S - r, fx + ox * S + r * 1.3, fy + oy * S + r), fill=PO)
    return d
def bb(d, x, y, r=46):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(225, 120, 45), outline=BK, width=max(2, r // 9)); d.line((x - r, y, x + r, y), fill=BK, width=max(2, r // 14)); d.line((x, y - r, x, y + r), fill=BK, width=max(2, r // 14))
def hoop(d, x, y, s=1.0):
    d.rounded_rectangle((x - 170 * s, y - 230 * s, x + 170 * s, y), 12, fill=(235, 240, 245), outline=BK, width=7); d.ellipse((x - 80 * s, y - 12 * s, x + 80 * s, y + 26 * s), outline=(240, 90, 30), width=12); [d.line((x - 70 * s + i * 28 * s, y + 22 * s, x - 42 * s + i * 17 * s, y + 120 * s), fill=WHITE, width=5) for i in range(6)]
def towel(d, x, y): d.rounded_rectangle((x - 90, y - 50, x + 90, y + 50), 10, fill=(245, 245, 250), outline=BK, width=5)
def wipes(d, x, y): d.rounded_rectangle((x - 90, y - 60, x + 90, y + 60), 14, fill=(120, 200, 240), outline=BK, width=5); text(d, (x, y), "WIPES", F(FA, 40), fill=WHITE, stroke=0)
def washer(d, x, y, t):
    d.rounded_rectangle((x - 110, y - 70, x + 110, y + 70), 14, fill=(250, 210, 40), outline=BK, width=6); d.line((x - 110, y, x - 260, y - 120), fill=BK, width=10)
    for i in range(6): a = t * 9 + i; d.line((x - 260, y - 120, x - 360 + math.sin(a) * 20, y - 200 - i * 12), fill=(160, 210, 250), width=6)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        JB(img, 300, 0.56, mouth='smug'); d = JH(img, 790, 0.56, smudges=2 if t > 2.5 else 0, mouth='o', eyes='wide'); label(d, "JALEN BRUNSON AND JOSH HART", WHITE, 880, 74)
    elif k == 'brick':
        n = int(t >= T(2)); hoop(d, 800, 1150, 1.0); d = JH(img, 330, 0.56, mouth='o' if n else 'flat', arm_up=not n)
        q = min(1, u / 1.4); bb(d, 400 + 380 * q, 1050 - math.sin(q * 3.14) * 240 + 120 * q);
        if n: burst(d, 800, 1420, 1.1, "CLANK")
        label(d, ["IT STARTED WITH ONE BRICK", "OFF THE SIDE OF THE RIM"][n], WHITE, 880, 82)
    elif k == 'smudge':
        JB(img, 330, 0.56, mouth='smug', arm_up=u > 1.5); d = JH(img, 760, 0.56, smudges=1 if u > 2.5 else 0, mouth='o', eyes='wide')
        label(d, "A PAT ON THE CHEEK", WHITE, 880, 90)
    elif k == 'talk':
        n = int(t >= T(5)); JB(img, 330, 0.56, mouth='smile' if n else 'smug'); d = JH(img, 760, 0.56, smudges=1, mouth='yell' if not n else 'o', eyes='angry' if not n else 'wide')
        label(d, ["HART: WHAT WAS THAT?", "BRUNSON: MOTIVATION"][n], WHITE, 880, 90)
    elif k == 'ft':
        n = int(t >= T(7)); hoop(d, 540, 1000, 0.9); d = JH(img, 540, 0.58, fb=1950, smudges=1 + 2 * n, mouth='flat')
        label(d, ["MISSED TWO FREE THROWS", "TWO MORE SMUDGES"][n], WHITE, 880, 88)
    elif k == 'coon':
        d = JH(img, 540, 0.62, smudges=7, mouth='flat', eyes='side_r'); label(d, "BY DECEMBER: A RACCOON", WHITE, 880, 90)
    elif k == 'train':
        n = sum(t >= T(i) for i in (10, 11)); d = P(img, 'tr', 380, 0.56, mouth='o', eyes='wide')
        [towel, wipes][min(n, 1)](d, 760, 1400) if n < 2 else washer(d, 820, 1400, t)
        label(d, ["EXTRA TOWELS", "THEN BABY WIPES", "THEN A PRESSURE WASHER"][n], WHITE, 880, 88)
    elif k == 'mask':
        P(img, 'fan', 330, 0.54, mouth='yell', arm_up=True); d = JH(img, 780, 0.54, smudges=7, mouth='flat')
        label(d, "FANS: THE BRUNSON MASK", WHITE, 880, 88)
    elif k == 'weird':
        n = sum(t >= T(i) for i in (14, 15)); hoop(d, 800, 1150, 1.0); d = JH(img, 330, 0.56, smudges=0, mouth='smile' if n else 'o', arm_up=True)
        q = (u % 1.4) / 1.4; bb(d, 400 + 380 * q, 1050 - math.sin(q * 3.14) * 240 + 120 * q)
        if n == 2: scoreboard(d, "60% FROM THREE", "", y=1500)
        label(d, ["BUT SOMETHING WEIRD HAPPENED", "HART STOPPED MISSING", "TO KEEP HIS FACE CLEAN"][n], WHITE, 880, 74 if n == 0 else 86)
    elif k == 'pray':
        hoop(d, 540, 1000, 0.9); d = JH(img, 540, 0.58, fb=1950, mouth='flat', eyes='closed'); label(d, "FREE THROWS, EYES CLOSED, PRAYING", WHITE, 880, 70)
    elif k == 'coach':
        n = sum(t >= T(i) for i in (18, 19)); P(img, 'ch', 260, 0.5, mouth='o'); P(img, 'ch2', 820, 0.5, mouth='o'); d = JB(img, 540, 0.56, mouth='smile', arm_up=n >= 1)
        if n >= 1: hx, hy = sp(540, FB, .56, 760, 700)[:2]; d.ellipse((hx - 30, hy - 30, hx + 30, hy + 30), fill=PO)
        label(d, ["COACHES BEG FOR HIS SECRET", "HE HOLDS UP HIS HAND", "NOBODY SHOOK IT"][n], WHITE, 880, 82)
    elif k == 'star':
        n = sum(t >= T(i) for i in (21, 22, 23)); d = JH(img, 540 if n < 2 else 640, 0.58, mouth='smile'); podium(d, 540 if n < 2 else 640, 1560)
        if n >= 2: d = JB(img, 280, 0.5, mouth='smug')
        label(d, ["HART MAKES THE ALL-STAR TEAM", "HE THANKS FAMILY, COACHES AND SOAP", "BRUNSON, RIGHT BEHIND HIM", "JUST IN CASE"][n], WHITE, 880, 74)
    elif k == 'outro': d = JB(img, 540, 0.56, mouth='smug'); vote2(d, "BRUNSON AS YOUR SHOT COACH?", "YES", "NO WAY")
