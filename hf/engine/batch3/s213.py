T = lambda i: SENT[i][0]
OR = (255, 130, 0); BK = (20, 20, 20); GO = (255, 205, 0); WH = (255, 255, 255)
CHARS['vol'] = player('', (226, 186, 158), OR, numcol=WHITE, stroke=WH, pants=WH, hair=(90, 60, 36), beard='stubble', trim=WH)
CHARS['vol2'] = player('', (130, 88, 62), OR, numcol=WHITE, stroke=WH, pants=WH, hair=(24, 17, 12), beard='full', big=True, trim=WH)
CHARS['hk'] = player('', (232, 196, 170), BK, numcol=GO, stroke=GO, pants=GO, hair=(150, 110, 60), trim=GO)
CHARS['hk2'] = player('', (120, 80, 58), BK, numcol=GO, stroke=GO, pants=GO, hair=(24, 17, 12), trim=GO)
CHARS['fan'] = dict(civ((232, 194, 168), hair=(150, 90, 45), style='swoop', outfit='jersey'), shirt=OR, pants=(50, 56, 80), trim=WH)
CHARS['dp'] = dict(civ((240, 204, 180), hair=(250, 225, 120), style='swoop', outfit='jersey'), shirt=OR, pants=(240, 240, 240), trim=GO)
SCENES = [dict(k='intro', t=0.0, title='ALL BARK?'), dict(k='talk', t=T(1), title='ALL WEEK'), dict(k='dolly', t=T(5), title='THE DOLLY JOKE'), dict(k='backs', t=T(8), title='THIS TIME'),
 dict(k='rocky', t=T(9), title='ROCKY TOP'), dict(k='punt', t=T(10), title='THE PUNT'), dict(k='sack', t=T(11), title='THE DEFENSE'), dict(k='jolene', t=T(12), title='TOUCHDOWN'),
 dict(k='half', t=T(13), title='HALFTIME'), dict(k='dp', t=T(15), title='DOLLY'), dict(k='final', t=T(16), title='FINAL'), dict(k='real', t=T(17), title='WHAT REALLY HAPPENED'), dict(k='outro', t=T(22), title='YOU DECIDE')]
ST = stadium(OR, WH); DK = grad((40, 40, 46), (20, 20, 24))
BG = {s['k']: (DK if s['k'] == 'real' else ST) for s in SCENES}
def checker(d, y=1780):
    for i in range(12):
        for j in range(2): d.rectangle((i * 90, y + j * 70, i * 90 + 90, y + j * 70 + 70), fill=OR if (i + j) % 2 else WH)
def DP(img, x, sc=0.6, **kw):
    hx, hy, S = sp(x, FB, sc, 450, 300); d = ImageDraw.Draw(img); d.ellipse((hx - 290 * S, hy - 290 * S, hx + 290 * S, hy + 170 * S), fill=(250, 225, 120), outline=BK, width=max(2, int(5 * S)))
    d = P(img, 'dp', x, sc, **kw); a, b, S2 = sp(x, FB, sc, 450, 650)
    for i in range(14): X, Y = a + ((i * 53) % 260 - 130) * S2, b + ((i * 37) % 200) * S2; d.ellipse((X - 9 * S2, Y - 9 * S2, X + 9 * S2, Y + 9 * S2), fill=(255, 240, 160))
    return d
def flagw(d, x, y): d.line((x, y, x, y - 240), fill=(120, 90, 60), width=10); d.rectangle((x, y - 240, x + 170, y - 130), fill=WH, outline=BK, width=5)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': checker(d); d = P(img, 'vol', 330, 0.6, mouth='yell', arm_up=True); bubble(d, 720, 1080, 320, 100, "WOOF!", 64); label(d, "TENNESSEE" if t < 2.2 else "ALL BARK, NO BITE?", WHITE, 880, 88)
    elif k == 'talk':
        n = sum(t >= T(i) for i in (2, 3, 4)); d = P(img, 'vol', 300, 0.58, mouth='yell', arm_up=n > 0); P(img, 'vol2', 760, 0.56, mouth='yell'); d = ImageDraw.Draw(img)
        if n >= 2: bubble(d, 540, 1100, 520, 100, ["", "", "TOO LOUD FOR YOU", "YOU'RE TOO SLOW"][n], 54)
        label(d, ["ALL WEEK THEY TALKED", "BIG TALK", "NEYLAND: TOO LOUD", "IOWA: TOO SLOW"][n], WHITE, 880, 84)
    elif k == 'dolly':
        n = sum(t >= T(i) for i in (6, 7)); d = P(img, 'hk', 330, 0.58, mouth='laugh'); bubble(d, 560, 1080, 300, 100, "HA HA", 60)
        if n == 2: P(img, 'fan', 820, 0.5, mouth='o', eyes='angry'); d = ImageDraw.Draw(img)
        label(d, ["A DOLLY JOKE (ALLEGEDLY)", "IN KNOXVILLE", "GRANDMA'S KITCHEN RULES"][n], WHITE, 880, 82)
    elif k == 'backs': checker(d); d = P(img, 'vol2', 540, 0.66, mouth='smug', eyes='angry'); label(d, "THIS TIME THEY BACK IT UP", WHITE, 880, 82)
    elif k == 'rocky': sh = int(14 * math.sin(t * 40)); img2 = ST.copy(); img.paste(img2, (sh, 0)); d = ImageDraw.Draw(img); notes(d, t); P(img, 'fan', 300, 0.52, mouth='yell', arm_up=True); d = P(img, 'fan', 780, 0.52, mouth='yell', arm_up=True); label(d, "ROCKY TOP", WHITE, 880, 100)
    elif k == 'punt': P(img, 'hk2', 260, 0.5, mouth='o', eyes='wide'); x = 420 + 500 * math.sin(min(u, 3.0) / 3.0 * math.pi); ball(img, int(x), int(1200 - 300 * math.sin(min(u, 3.0) / 3.0 * math.pi)), .8); d = ImageDraw.Draw(img); label(d, "THE BALL CAME BACK", WHITE, 880, 90)
    elif k == 'sack': P(img, 'hk', 300, 0.56, mouth='o', eyes='wide'); d = P(img, 'vol2', 760, 0.58, mouth='yell', arm_up=True); bubble(d, 300, 1050, 420, 100, "DID IT START?", 56); label(d, "", WHITE, 880, 80)
    elif k == 'jolene': checker(d); notes(d, t); d = P(img, 'vol', 540, 0.62, mouth='laugh', arm_up=True); label(d, "THE BAND PLAYS JOLENE", WHITE, 880, 88)
    elif k == 'half': n = int(t >= T(14)); scoreboard(d, ["TENN 35 IOWA 0", "PUNT ON 1ST DOWN"][n], "HALFTIME"); P(img, 'hk2', 300, 0.44, mouth='o', eyes='wide'); d = P(img, 'vol', 780, 0.44, mouth='laugh')
    elif k == 'dp': checker(d); d = DP(img, 400, 0.58, mouth='smile'); P(img, 'hk', 840, 0.46, mouth='o', eyes='wide'); d = ImageDraw.Draw(img); flagw(d, 960, 1500) if u > 2 else None; label(d, "IOWA FORFEITS OUT OF RESPECT" if u > 2 else "DOLLY WAVES ONCE", WHITE, 880, 78)
    elif k == 'final': scoreboard(d, "TENN 56 IOWA 3", "FINAL (IN THIS WORLD)"); d = P(img, 'vol', 330, 0.44, mouth='laugh', arm_up=True); P(img, 'vol2', 760, 0.44, mouth='laugh', arm_up=True); d = ImageDraw.Draw(img)
    elif k == 'real':
        n = sum(t >= T(i) for i in (18, 19, 20, 21)); d.rounded_rectangle((140, 1000, 940, 1240), 24, fill=(30, 30, 34), outline=GO, width=8)
        if n >= 1: text(d, (540, 1080), "IOWA 25", F(FA, 90), fill=GO); text(d, (540, 1180), "TENNESSEE 24", F(FA, 70), fill=OR)
        else: text(d, (540, 1120), "IN REAL LIFE", F(FA, 90), fill=WHITE)
        d = P(img, 'vol', 330, 0.44, mouth='o', eyes='sleep' if n >= 3 else 'wide'); P(img, 'hk', 780, 0.44, mouth='laugh', arm_up=n == 2); d = ImageDraw.Draw(img)
        label(d, ["THAT'S NOT WHAT HAPPENED", "IOWA WON BY ONE", "HIS OWN FUMBLE, TOUCHDOWN", "ALL BARK", "NO BITE"][n], WHITE, 880, 82)
    elif k == 'outro': d = P(img, 'vol', 330, 0.54, mouth='flat'); vote2(d, "A REAL PLAYOFF TEAM?", "YES", "NO")
