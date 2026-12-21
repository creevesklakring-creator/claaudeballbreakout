T = lambda i: SENT[i][0]
HR = (152, 0, 46); HB = (20, 20, 20); BK = (20, 20, 20); GO = (249, 160, 27); WZ = (0, 43, 92); WR = (227, 24, 55)
CHARS['bam'] = player('13', (88, 58, 40), HB, numcol=WHITE, stroke=HR, pants=HB, hair=(20, 15, 10), style='short', beard='full', big=True, trim=HR)
CHARS['wz'] = player('3', (226, 186, 158), WZ, numcol=WHITE, stroke=WR, pants=WZ, hair=(90, 60, 36), style='short', trim=WR)
CHARS['u1'] = civ((130, 88, 62), hair=(80, 80, 80), style='balding', beard='mustache', outfit='polo')
CHARS['u2'] = civ((226, 186, 158), hair=(110, 110, 110), style='short', beard='full', outfit='shirt')
CHARS['fn'] = civ((224, 180, 150), hair=(60, 45, 30), style='short', outfit='shirt')
SCENES = [dict(k='intro', t=0.0, title='83 POINTS'), dict(k='night', t=T(1), title='MARCH 10'), dict(k='net', t=T(6), title='THE INTERNET'),
 dict(k='other', t=T(9), title='THE OTHER WORLD'), dict(k='quiet', t=T(13), title='SILENCE'), dict(k='shop', t=T(16), title='PEACE'),
 dict(k='rings', t=T(18), title='FIVE RINGS'), dict(k='show', t=T(19), title='NO DEBATE SHOW'), dict(k='bed', t=T(20), title='BEDTIME'),
 dict(k='real', t=T(21), title='THE REAL WORLD'), dict(k='outro', t=T(24), title='YOU DECIDE')]
CT = court(HR, HB, name='MIAMI'); OF = office_bg(); NB = night_bg((40, 30, 50)); HM = hotel_bg(); PL = grad((250, 236, 210), (220, 196, 160))
BG = {s['k']: (OF if s['k'] in ('net', 'quiet', 'show') else NB if s['k'] == 'bed' else HM if s['k'] == 'shop' else PL if s['k'] == 'rings' else CT) for s in SCENES}
def ring(d, x, y, s=1.0):
    d.ellipse((x - 50 * s, y - 50 * s, x + 50 * s, y + 50 * s), outline=(230, 180, 40), width=int(16 * s))
    d.polygon([(x - 30 * s, y - 52 * s), (x + 30 * s, y - 52 * s), (x, y - 92 * s)], fill=(140, 200, 255), outline=BK)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = P(img, 'bam', 540, 0.6, mouth='smile'); label(d, "BAM ADEBAYO", WHITE, 880, 96)
    elif k == 'night':
        n = sum(t >= T(i) for i in (2, 3, 4, 5)); d = P(img, 'bam', 540, 0.56, mouth='yell' if n else 'smile', arm_up=n >= 1)
        if n >= 1: scoreboard(d, ["", "BAM: 83 POINTS", "36 FTs", "2ND MOST EVER", "83 vs 81"][n], "", y=1120)
        label(d, ["MARCH 10TH", "83 ON THE WIZARDS", "36 FREE THROWS", "2ND MOST IN ONE GAME", "TWO MORE THAN KOBE"][n], WHITE, 880, 84)
    elif k == 'net':
        n = sum(t >= T(i) for i in (7, 8)); P(img, 'fn', 300, 0.54, mouth='yell', arm_up=True); d = P(img, 'u2', 780, 0.54, mouth='yell', eyes='angry')
        if n == 2: scoreboard(d, "83 > 81", "", y=1120)
        label(d, ["THE INTERNET DECIDED", "BAM > KOBE. ALL TIME.", "BECAUSE MATH"][n], WHITE, 880, 88)
    elif k == 'other':
        n = sum(t >= T(i) for i in (10, 11, 12)); d = P(img, 'bam', 540, 0.56, mouth='smile')
        if n >= 1: scoreboard(d, ["", "20 POINTS", "10 REBOUNDS", "HEAT BY 6"][n], "", y=1120)
        label(d, ["PICTURE THE OTHER WORLD", "HIS NORMAL 20", "10 REBOUNDS", "HEAT WIN BY 6"][n], WHITE, 880, 82)
    elif k == 'quiet':
        n = sum(t >= T(i) for i in (14, 15)); P(img, 'fn', 300, 0.54, mouth='flat', eyes='sleep'); d = P(img, 'u2', 780, 0.54, mouth='flat', eyes='sleep')
        label(d, ["NOBODY TWEETS", "NOBODY MAKES A CHART", "NO BAM vs KOBE TALK"][n], WHITE, 880, 90)
    elif k == 'shop':
        n = int(t >= T(17)); P(img, 'u1', 300, 0.56, mouth='smile'); d = P(img, 'u2', 780, 0.56, mouth='smile')
        label(d, ["PEACEFUL BARBERSHOPS", "UNCLES STOP ARGUING"][n], WHITE, 880, 86)
    elif k == 'rings':
        for i in range(5): ring(d, (240 + i * 300) if i < 3 else (390 + (i - 3) * 300), 1300 if i < 3 else 1600, 2.0)
        label(d, "KOBE'S 5 RINGS STAY PUT", WHITE, 880, 84)
    elif k == 'show':
        d = P(img, 'bam', 540, 0.56, mouth='smile'); scoreboard(d, "DEBATE SHOW", "CANCELED", y=1120)
        label(d, "NO DEBATE SHOWS", WHITE, 880, 92)
    elif k == 'bed':
        d = P(img, 'bam', 540, 0.56, mouth='smile', eyes='sleep'); hx, hy = sp(540, FB, .56, 450, 160)[:2]; zzz(d, hx + 170, hy - 30, t)
        label(d, "IN BED BY 10", WHITE, 880, 96)
    elif k == 'real':
        n = sum(t >= T(i) for i in (22, 23))
        if n == 0: P(img, 'fn', 280, 0.54, mouth='yell', arm_up=True); d = P(img, 'u2', 800, 0.54, mouth='yell', arm_up=True); scoreboard(d, "TOP 10?!", "", y=1120)
        else:
            d = P(img, 'wz', 540, 0.56, mouth='o', eyes='wide'); sweat(d, 540, FB, .56, t)
            if n == 2: d.rectangle((140, 1760, 940, 1790), fill=(230, 220, 200)); [d.rectangle((200 + i * 140, 1758, 260 + i * 140, 1792), fill=(214, 160, 100)) for i in range(5)]
        label(d, ["TOP 10 OF ALL TIME?", "WIZARDS STILL RECOVERING", "THE LINE NEEDS NEW PAINT"][n], WHITE, 880, 80)
    elif k == 'outro':
        d = P(img, 'bam', 540, 0.56, mouth='smug')
        if t >= T(25): vote2(d, "BAM BETTER THAN KOBE?", "YES", "NO")
        else: label(d, "BE HONEST", WHITE, 880, 100)
