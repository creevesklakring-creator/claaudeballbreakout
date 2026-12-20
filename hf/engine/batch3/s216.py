T = lambda i: SENT[i][0]
PU = (79, 38, 131); GO = (255, 198, 47); BK = (20, 20, 20); KS = (236, 200, 176); KH = (120, 84, 50)
CHARS['kc'] = player('', KS, PU, numcol=WHITE, stroke=GO, pants=WHITE, hair=KH, style='short', trim=GO)
CHARS['ke'] = dict(civ(KS, hair=BK, style='swoop', outfit='jersey'), shirt=(25, 25, 28), pants=(15, 15, 18), trim=(60, 60, 66))
CHARS['kx'] = player('', KS, (25, 25, 28), numcol=WHITE, stroke=(90, 90, 96), pants=(25, 25, 28), hair=BK, style='swoop', trim=(90, 90, 96))
CHARS['t1'] = player('', (130, 88, 62), PU, numcol=WHITE, stroke=GO, pants=WHITE, hair=(24, 17, 12), beard='full', big=True, trim=GO)
CHARS['t2'] = player('', (226, 186, 158), PU, numcol=WHITE, stroke=GO, pants=WHITE, hair=(90, 60, 36), beard='full', big=True, trim=GO)
CHARS['tr'] = civ((206, 156, 124), hair=(50, 36, 26), style='short', beard='full', outfit='polo'); CHARS['rf'] = civ((224, 180, 150), hair=(90, 70, 50), style='short', outfit='ref')
SCENES = [dict(k='intro', t=0.0, title='OPIUM KIRK'), dict(k='home', t=T(1), title='TUESDAY NIGHT'), dict(k='walk', t=T(3), title='WEDNESDAY MORNING'), dict(k='team', t=T(8), title='THE FACILITY'),
 dict(k='ok', t=T(9), title='THE TRAINER'), dict(k='td', t=T(12), title='TOUCHDOWN'), dict(k='spikes', t=T(14), title='THE SPIKES'), dict(k='music', t=T(17), title='THE BAND'),
 dict(k='win', t=T(19), title='THE VIKINGS'), dict(k='line', t=T(23), title='THE LINE'), dict(k='outro', t=T(24), title='YOU DECIDE')]
ST = stadium(PU, GO); LR = lockerroom(PU); NB = night_bg((40, 30, 50)); PL = grad((210, 216, 226), (150, 156, 170))
BG = {s['k']: (NB if s['k'] == 'home' else LR if s['k'] in ('walk', 'team', 'ok') else PL if s['k'] == 'music' else ST) for s in SCENES}
def emo(d, x, sc, liner=True, fringe=True):
    hx, hy, S = sp(x, FB, sc, 450, 330)
    if liner:
        for ex in (-75, 75): d.ellipse((hx + ex * S - 48 * S, hy - 18 * S - 44 * S, hx + ex * S + 48 * S, hy - 18 * S + 44 * S), outline=BK, width=max(3, int(12 * S)))
    if fringe: d.polygon([(hx - 210 * S, hy - 150 * S), (hx + 200 * S, hy - 190 * S), (hx + 40 * S, hy + 30 * S), (hx - 110 * S, hy - 20 * S)], fill=BK)
def spikes(d, x, sc):
    a, b, S = sp(x, FB, sc, 450, 560)
    for i in range(6): X = a - 250 * S + i * 100 * S; d.polygon([(X - 22 * S, b), (X + 22 * S, b), (X, b - 70 * S)], fill=(200, 200, 210), outline=BK)
def KE(img, x, sc=0.6, key='ke', liner=True, **kw): d = P(img, key, x, sc, **kw); emo(d, x, sc, liner); return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        if t < 2.2: d = P(img, 'kc', 540, 0.62, mouth='smile'); label(d, "KIRK COUSINS", WHITE, 880, 92)
        else: d = KE(img, 540, 0.62, mouth='flat'); label(d, "OPIUM KIRK", WHITE, 880, 96)
    elif k == 'home': n = int(t >= T(2)); d = P(img, 'kc', 380, 0.58, mouth='o' if n else 'smile', eyes='wide' if n else None); notes(d, t) if n else None; label(d, ["AFTER TUESDAY PRACTICE", "A PLAYBOI CARTI ALBUM"][n], WHITE, 880, 86)
    elif k == 'walk':
        n = sum(t >= T(i) for i in (4, 5, 6, 7)); d = KE(img, 540, 0.64, mouth='flat', liner=n >= 3)
        if n >= 2: [d.line((420 + i * 70, 1800, 450 + i * 70, 1840), fill=(200, 200, 210), width=8) for i in range(4)]
        label(d, ["ALL BLACK", "LEATHER PANTS", "BOOTS WITH CHAINS", "EYELINER", "THE SWOOP"][n], WHITE, 880, 92)
    elif k == 'team': P(img, 't1', 200, 0.5, mouth='o', eyes='wide'); P(img, 't2', 880, 0.5, mouth='o', eyes='wide'); d = KE(img, 540, 0.56, mouth='flat'); label(d, "WHO IS THAT?", WHITE, 880, 96)
    elif k == 'ok':
        n = sum(t >= T(i) for i in (10, 11)); d = P(img, 'tr', 260, 0.54, mouth='o'); d = KE(img, 760, 0.58, mouth='flat')
        bubble(d, 300 if n == 0 else 760, 1010, 380 if n == 0 else 440, 100, ["YOU OKAY?", "I AM NOT OKAY", "I AM OPIUM"][n], 52)
        label(d, "", WHITE, 880, 80)
    elif k == 'td': n = int(t >= T(13)); d = KE(img, 540, 0.62, key='kx', mouth='flat', eyes=None); bubble(d, 540, 1010, 520 if n else 500, 100, ["NO MORE 'YOU LIKE THAT'", "it is what it is..."][n], 46); label(d, "", WHITE, 880, 80)
    elif k == 'spikes':
        n = sum(t >= T(i) for i in (15, 16)); d = KE(img, 540 if n < 2 else 700, 0.6, key='kx', mouth='flat'); spikes(d, 540 if n < 2 else 700, .6)
        if n == 2: d = P(img, 'rf', 230, 0.54, mouth='yell', arm_up=True)
        label(d, ["SPIKED WRISTBANDS", "SPIKED SHOULDER PADS", "THE REFS SAID NO"][n], WHITE, 880, 86)
    elif k == 'music':
        n = int(t >= T(18)); d = KE(img, 540, 0.58, mouth='yell'); P(img, 't1', 180, 0.46, mouth='o'); P(img, 't2', 900, 0.46, mouth='o'); d = ImageDraw.Draw(img); notes(d, t)
        label(d, ["WARMUP MUSIC: SCREAMING", "TWO MINUTE DRILL AND THE BROKEN HEARTS"][n], WHITE, 880, 60 if n else 82)
    elif k == 'win':
        n = sum(t >= T(i) for i in (20, 21, 22)); d = KE(img, 540, 0.46, key='kx', mouth='smug')
        if n >= 1: scoreboard(d, "VIKINGS WIN", "", y=1120) if n == 1 else None
        label(d, ["SOMETHING WEIRD HAPPENED", "THE VIKINGS STARTED WINNING", "NOBODY CAN SEE HIS EYES", "MORE BLACK, BETTER PLAY"][n], WHITE, 880, 80)
    elif k == 'line':
        for x, key in ((200, 't1'), (880, 't2')): d = P(img, key, x, 0.5, mouth='smug'); emo(d, x, .5, True, False)
        d = KE(img, 540, 0.54, key='kx', mouth='smug'); label(d, "THE LINE WEARS EYELINER", WHITE, 880, 88)
    elif k == 'outro': d = KE(img, 540, 0.56, key='kx', mouth='flat'); vote2(d, "STAY OPIUM FOREVER?", "YES", "NO")
