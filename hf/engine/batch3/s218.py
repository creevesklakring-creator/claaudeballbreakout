T = lambda i: SENT[i][0]
BR = (213, 10, 10); PW = (52, 48, 43); OR = (255, 121, 0); BK = (20, 20, 20); GD = (211, 188, 141); SKW = (236, 200, 176)
CHARS['bk'] = player('6', SKW, BR, numcol=WHITE, stroke=PW, pants=PW, hair=(100, 70, 45), style='short', beard='full', trim=PW)
CHARS['bks'] = coach(SKW, (60, 60, 70), hair=(100, 70, 45), style='short', beard='full', pants=(40, 40, 50))
CHARS['wr'] = player('1', (110, 72, 50), BR, numcol=WHITE, stroke=PW, pants=PW, hair=(20, 15, 10), style='short', trim=PW)
CHARS['sn'] = player('24', (130, 88, 62), BK, numcol=GD, stroke=GD, pants=GD, hair=(20, 15, 10), beard='full', big=True, trim=GD)
CHARS['sn2'] = player('91', (226, 186, 158), BK, numcol=GD, stroke=GD, pants=GD, hair=(90, 60, 36), big=True, trim=GD)
SCENES = [dict(k='intro', t=0.0, title='COMPETENT BAKER'), dict(k='pic', t=T(1), title='PICTURE IT'), dict(k='drop', t=T(4), title='THE DROPBACK'),
 dict(k='own', t=T(7), title='THE THROW'), dict(k='again', t=T(10), title='AGAIN'), dict(k='clean', t=T(12), title='CLEAN FOOTBALL'),
 dict(k='win', t=T(16), title='BUCS WIN'), dict(k='pc', t=T(18), title='PRESS CONFERENCE'), dict(k='run', t=T(19), title='THE RUN'),
 dict(k='fruit', t=T(23), title='A GIFT'), dict(k='real', t=T(24), title='REAL LIFE'), dict(k='outro', t=T(29), title='YOU DECIDE')]
ST = stadium(BR, PW); PB = podium_bg((40, 40, 50), (90, 50, 50)); OF = office_bg(); NB = night_bg((40, 40, 40))
BG = {s['k']: (PB if s['k'] == 'pc' else OF if s['k'] == 'fruit' else NB if s['k'] == 'real' else ST) for s in SCENES}
def fly(img, x0, y0, x1, y1, f, arc=220):
    f = max(0, min(1, f)); ball(img, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - arc * 4 * f * (1 - f), 0.5, ang=f * 40)
def boom(d, x, y, t, t0):
    u = (t - t0) % 1.2; r = 40 + u * 160
    for a in range(0, 360, 30):
        import math
        d.line((x + math.cos(math.radians(a)) * r * 0.4, y + math.sin(math.radians(a)) * r * 0.4, x + math.cos(math.radians(a)) * r, y + math.sin(math.radians(a)) * r), fill=[OR, (255, 220, 60), BR][a // 30 % 3], width=8)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']; u = t - S_['t']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro': d = P(img, 'bk', 540, 0.62, mouth='smile'); label(d, "BAKER MAYFIELD", WHITE, 880, 92)
    elif k == 'pic':
        n = sum(t >= T(i) for i in (2, 3)); P(img, 'bk', 280, 0.54, mouth='smile')
        if n >= 1: P(img, 'sn', 800, 0.54, mouth='smug')
        d = ImageDraw.Draw(img); label(d, ["PICTURE IT", "SUNDAY VS THE SAINTS", "A TEAM WITH 3 WINS"][n], WHITE, 880, 88)
    elif k == 'drop':
        n = sum(t >= T(i) for i in (5, 6)); P(img, 'bk', 260, 0.54, mouth='flat', arm_up=n == 2); d = P(img, 'wr', 820, 0.54, mouth='smile', arm_up=n >= 1)
        if n == 2: fly(img, 340, 1250, 860, 1250, (t - T(6)) / 1.0)
        d = ImageDraw.Draw(img); label(d, ["BAKER DROPS BACK", "HE LOOKS AT HIS RECEIVER", "HE THROWS IT TO HIM"][n], WHITE, 880, 82)
    elif k == 'own':
        n = sum(t >= T(i) for i in (8, 9)); P(img, 'sn', 300, 0.5, mouth='o', eyes='wide'); d = P(img, 'wr', 780, 0.56, mouth='yell', arm_up=True)
        ball(img, sp(780, FB, .56, 780, 120)[0], sp(780, FB, .56, 780, 120)[1], 0.5)
        d = ImageDraw.Draw(img); label(d, ["NOT TO A SAINT", "NOT INTO THE THIRD ROW", "TO HIS OWN GUY"][n], WHITE, 880, 86)
    elif k == 'again':
        n = int(t >= T(11)); P(img, 'bk', 260, 0.54, mouth='smile', arm_up=True); d = P(img, 'wr', 820, 0.54, mouth='smile', arm_up=True)
        fly(img, 340, 1250, 860, 1250, (u % 1.3) / 1.0); d = ImageDraw.Draw(img)
        label(d, ["THEN AGAIN", "AND AGAIN"][n], WHITE, 880, 100)
    elif k == 'clean':
        n = sum(t >= T(i) for i in (13, 14, 15)); d = P(img, 'bk', 540, 0.62, mouth='smile' if n == 3 else 'flat')
        label(d, ["NO INTERCEPTIONS", "NO FUMBLES", "NO THROWING ACROSS HIS BODY", "JUST FOOTBALL"][n], WHITE, 880, 74 if n == 2 else 92)
    elif k == 'win':
        n = int(t >= T(17)); d = P(img, 'bk', 540, 0.56, mouth='yell', arm_up=True)
        if n: boom(d, 220, 1080, t, T(17)); boom(d, 860, 1100, t + 0.5, T(17))
        else: scoreboard(d, "BUCS WIN BY 20", "", y=1120)
        label(d, ["BUCS WIN BY 20", "PIRATE SHIP CANNONS ALL NIGHT"][n], WHITE, 880, 80)
    elif k == 'pc': d = P(img, 'bks', 540, 0.6, mouth='smile'); podium(d, 540, 1560); label(d, "A CALM, NORMAL PRESSER", WHITE, 880, 84)
    elif k == 'run':
        n = sum(t >= T(i) for i in (20, 21, 22)); d = P(img, 'bk', 540, 0.56, mouth='yell' if n == 2 else 'smile', arm_up=n >= 2)
        scoreboard(d, ["DIV CHAMPS", "HOME PLAYOFFS", "PLAYOFF WIN", "SB ODDS UP"][n], "", y=1120)
        label(d, ["THEY WIN THE DIVISION", "THEY HOST A PLAYOFF GAME", "THEY WIN THAT TOO", "SUPER BOWL ODDS JUMP"][n], WHITE, 880, 78)
    elif k == 'fruit':
        d = P(img, 'bk', 330, 0.56, mouth='smile'); basket(d, 760, 1560, 300, 150)
        for i, c in enumerate(((220, 40, 40), (255, 160, 30), (250, 220, 60), (120, 60, 160), (80, 180, 60))): d.ellipse((640 + i * 50, 1470 - (i % 2) * 30, 700 + i * 50, 1530 - (i % 2) * 30), fill=c, outline=BK, width=4)
        label(d, "A FRUIT BASKET FROM THE NFL", WHITE, 880, 76)
    elif k == 'real':
        n = sum(t >= T(i) for i in (25, 26, 27, 28)); d = P(img, 'bk', 540, 0.56, mouth='flat' if n < 4 else 'o', eyes='wide' if n == 1 else None)
        if n >= 4: tears(d, 540, FB, .56, t)
        if 1 <= n <= 3: scoreboard(d, "SAINTS 32  BUCS 20", "5 TURNOVERS", y=1120)
        label(d, ["BUT THAT'S NOT WHAT HAPPENED", "SAINTS FORCED 5 TURNOVERS", "IN TAMPA", "THE SAINTS' 4TH WIN", "PLAYOFF HOPES: DONE"][n], WHITE, 880, 74 if n == 0 else 82)
    elif k == 'outro': d = P(img, 'bk', 540, 0.56, mouth='flat'); vote2(d, "WHICH BAKER SHOWS UP?", "COMPETENT", "REAL")
