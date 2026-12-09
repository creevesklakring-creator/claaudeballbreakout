T = lambda i: SENT[i][0]
VP = (79, 38, 131); VG = (255, 198, 47)
CHARS['jef'] = player('18', (140, 95, 65), VP, numcol=WHITE, stroke=VG, pants=WHITE, hair=(20, 15, 10), beard='mustache', trim=VG)
CHARS['kc'] = player('', (238, 205, 180), VP, numcol=WHITE, stroke=VG, pants=WHITE, hair=(130, 90, 55), style='swoop', trim=VG)
CHARS['cb'] = player('24', (110, 72, 50), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['cb2'] = player('31', (220, 180, 150), (235, 235, 235), numcol=(30, 30, 30), stroke=(80, 80, 80), pants=(30, 30, 30))
CHARS['ref'] = dict(skin=(225, 190, 160), hair=(90, 80, 70), hairstyle='balding', beard='mustache', outfit='ref', num='')
CHARS['fan'] = civ((235, 200, 175), hair=(170, 120, 60), beard='full')
CHARS['fan2'] = civ((200, 150, 110), hair=(40, 30, 20))
SCENES = [dict(k='intro', t=0.0, title='THE THIRD HAND'), dict(k='bio', t=T(1), title='THE RECEIVER'), dict(k='secret', t=T(5), title='THE SECRET'),
 dict(k='grow', t=T(6), title='THE CORD'), dict(k='close', t=T(10), title='UP CLOSE'), dict(k='coil', t=T(14), title='THE HIDING SPOT'),
 dict(k='catch', t=T(16), title='THE CATCH'), dict(k='refs', t=T(20), title='THE RULEBOOK'), dict(k='chores', t=T(23), title='SIDE JOBS'),
 dict(k='kirk', t=T(27), title='THE RETURN'), dict(k='like', t=T(30), title=''), dict(k='thumb', t=T(31), title=''),
 dict(k='griddy', t=T(32), title='THE CELEBRATION'), dict(k='fans', t=T(34), title='THE FANS'), dict(k='outro', t=T(35), title='YOU DECIDE')]
FIELD = stadium(VP, VG)
BG = {k: FIELD for k in ['intro', 'bio', 'secret', 'grow', 'coil', 'catch', 'refs', 'chores', 'kirk', 'like', 'thumb', 'griddy', 'fans', 'outro']}
BG['close'] = grad((60, 30, 90), (30, 15, 45)); BG['secret'] = night_bg(); BG['grow'] = lockerroom((80, 50, 120))
def JF(img, x, sc=0.62, fb=None, t=0, tx=None, ty=None, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jef', x, sc, fb=fb, **kw)
    if tx is not None: cordhand(d, x, fb, sc, t, tx, ty)
    return d
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JF(img, 360, 0.66, t=t, tx=760, ty=1150 + math.sin(t * 2) * 30, mouth='laugh', eyes='wide'); ball(img, 790, 1100 + math.sin(t * 2) * 30, 0.9, 30); d = ImageDraw.Draw(img)
        label(d, "JEFFERSON'S UMBILICAL HAND", WHITE, 880, 72)
    elif k == 'bio':
        d = JF(img, 770, mouth='smile'); card(d, t, [(T(1), "JUSTIN JEFFERSON"), (T(2), "VIKINGS WR"), (T(3), "#18"), (T(4), "GRIDDY KING")], hl=VG, size=44, gap=74)
    elif k == 'secret':
        d = JF(img, 540, 0.68, mouth='flat', eyes='side_l'); x, y, S = navelpt(540, FB, 0.68); text(d, (x + 160, y), "?", F(FL, 120), fill=WHITE, stroke=8)
        label(d, "HIDING SOMETHING SINCE BIRTH", WHITE, 880, 66)
    elif k == 'grow':
        f = min(1, (t - T(6)) / 4); x0, y0, S = navelpt(540, FB, 0.66)
        if t < T(9):
            d = JF(img, 540, 0.66, mouth='o', eyes='wide'); pts = [(x0 + i * 12 * math.cos(i * 0.4) , y0 + i * 14) for i in range(int(4 + f * 30))]
            if len(pts) > 1: d.line(pts, fill=(235, 190, 190), width=18)
        else: d = JF(img, 540, 0.66, t=t, tx=820, ty=1650, mouth='o', eyes='wide'); text(d, (840, 1500), "POP!", F(FL, 70), fill=(255, 220, 80), stroke=8)
        label(d, step(t, [(T(6), "NEVER FELL OFF"), (T(7), "IT GREW"), (T(8), "AND GREW"), (T(9), "A TINY HAND")]), WHITE, 880, 90)
    elif k == 'close':
        cordhand(d, 540, FB + 1600, 2.6, t, 540, 1350, skin=(250, 235, 230))
        if t >= T(13): stink(d, 380, 1250, t, (200, 230, 230)); stink(d, 720, 1250, t + 0.5, (200, 230, 230))
        label(d, step(t, [(T(10), "PALE"), (T(11), "WRINKLY"), (T(12), "LONG YELLOW NAILS"), (T(13), "SMELLS LIKE A HOSPITAL")]), (250, 220, 220), 880, 84)
    elif k == 'coil':
        d = JF(img, 540, 0.66, mouth='smug', eyes='side_l'); x, y, S = navelpt(540, FB, 0.66)
        for i in range(4): d.ellipse((x - 70 + i * 6, y - 50 - i * 10, x + 70 - i * 6, y + 20 - i * 10), outline=(235, 190, 190), width=12)
        if t >= T(15): ball(img, 780, 1050 - (t - T(15)) * 80, 0.8, 20); d = ImageDraw.Draw(img)
        label(d, "COILED LIKE A GARDEN HOSE" if t < T(15) else "...UNTIL THE BALL IS UP", WHITE, 880, 70)
    elif k == 'catch':
        d = P(img, 'cb', 820, 0.55, mouth='o', eyes='wide'); d = JF(img, 360, 0.62, t=t, tx=640, ty=1100, mouth='laugh', arm_up=t >= T(18))
        ball(img, 660, 1060, 0.9, 30); d = ImageDraw.Draw(img)
        label(d, step(t, [(T(16), "SNATCH"), (T(17), "1-HANDED"), (T(18), "2-HANDED"), (T(19), "3-HANDED")]), VG, 880, 100)
    elif k == 'refs':
        if t < T(21): d = P(img, 'cb2', 700, 0.6, mouth='yell', eyes='angry', arm_up=True); d = P(img, 'ref', 330, 0.6, mouth='o'); label(d, "CBs: REPORT IT", WHITE, 880, 84)
        else:
            d = P(img, 'ref', 540, 0.66, mouth='o' if t < T(22) else 'smile', eyes='side_l'); d.rounded_rectangle((680, 1300, 980, 1700), 16, fill=(240, 230, 200), outline=(20, 20, 20), width=6); text(d, (830, 1360), "RULEBOOK", F(FL, 40), fill=(20, 20, 20), stroke=0)
            label(d, "THE RULEBOOK..." if t < T(22) else "NOTHING ABOUT A 3RD HAND", WHITE, 880, 70)
    elif k == 'chores':
        stp_ = step(t, [(T(23), 0), (T(24), 1), (T(25), 2), (T(26), 3)])
        if stp_ == 3:
            d = P(img, 'cb', 780, 0.58, mouth='o', eyes='wide'); d = JF(img, 360, 0.6, t=t, tx=780, ty=1150 + abs(math.sin(t * 8)) * 40, mouth='smug')
            text(d, (780, 1010), "SLAP!", F(FL, 70), fill=(255, 220, 80), stroke=8)
        else:
            tx, ty = [(760, 1500), (760, 1400), (560, 1180)][stp_]
            d = JF(img, 400, 0.62, t=t, tx=tx, ty=ty, mouth='smile', eyes='sleep' if stp_ == 2 else 'normal')
            if stp_ == 1: d.rounded_rectangle((tx + 20, ty - 60, tx + 90, ty + 60), 12, fill=(255, 140, 30), outline=(20, 20, 20), width=5)
        label(d, ["DOING OTHER STUFF", "HOLDS HIS GATORADE", "WIPES HIS FACE", "SLAPS DEFENDERS"][stp_], WHITE, 880, 80)
    elif k == 'kirk':
        d = P(img, 'kc', 820, 0.6, mouth='o' if t >= T(28) else 'smile', eyes='wide' if t >= T(28) else 'normal')
        d = JF(img, 330, 0.6, t=t, tx=600, ty=1150 + math.sin(t * 9) * 30, mouth='smile')
        label(d, step(t, [(T(27), "KIRK COUSINS IS BACK"), (T(28), "HE SEES THE HAND"), (T(29), "THE HAND WAVES")]), WHITE, 880, 76)
    elif k == 'like':
        d = P(img, 'kc', 760, 0.66, mouth='smug', eyes='side_l'); d = JF(img, 300, 0.6, t=t, tx=540, ty=1250, mouth='smile')
        bubble(d, 700, 940, 520, 140, "YOU LIKE THAT?", 70)
    elif k == 'thumb':
        d = P(img, 'kc', 760, 0.62, mouth='laugh'); d = JF(img, 330, 0.6, t=t, tx=560, ty=1250, mouth='laugh')
        d.rounded_rectangle((545, 1100, 585, 1215), 18, fill=(245, 225, 215), outline=(20, 20, 20), width=4); label(d, "THUMBS UP", VG, 880, 100)
    elif k == 'griddy':
        f = int(t * 4) % 2; d = JF(img, 400, 0.62, t=t, tx=700 + (40 if f else -40), ty=1500, angle=6 if f else -6, mouth='laugh', arm_up=bool(f))
        label(d, "THE GRIDDY" if t < T(33) else "THE CORD HAND GRIDDIES TOO", VG, 880, 76)
    elif k == 'fans':
        for i, x in enumerate((180, 420, 660, 900)):
            d = P(img, 'fan' if i % 2 else 'fan2', x, 0.45, mouth='laugh', arm_up=True); x2, y2, S = sp(x, FB, 0.45, 590, 220)
            d.rounded_rectangle((x2 - 40, y2 - 120, x2 + 40, y2 + 10), 20, fill=(245, 225, 215), outline=(20, 20, 20), width=4); d.line((x2, y2 + 10, x2 + 20, y2 + 80), fill=(235, 190, 190), width=12)
        label(d, "FOAM UMBILICAL HANDS", VG, 880, 80)
    elif k == 'outro':
        d = JF(img, 360, 0.55, t=t, tx=700, ty=1500, mouth='smile'); vote(d, "SHAKE HANDS WITH JEFFERSON'S CORD?")
