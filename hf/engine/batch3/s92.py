T = lambda i: SENT[i][0]
BN = (11, 22, 42); BO = (200, 56, 3)
CHARS['jm'] = player('20', (190, 140, 105), BN, numcol=WHITE, stroke=BO, pants=WHITE, hair=(30, 22, 15), style='short', trim=BO)
CHARS['cw'] = player('18', (110, 72, 50), BN, numcol=WHITE, stroke=BO, pants=WHITE, hair=(20, 15, 10), style='short', beard='stubble', trim=BO)
CHARS['bj'] = coach((235, 200, 175), BN, hair=(110, 80, 50), style='short')
for i, sk in enumerate([(110, 72, 50), (230, 195, 170), (150, 100, 70), (95, 62, 44), (225, 190, 160)]):
    CHARS['ol%d' % i] = player(str(60 + i * 3), sk, BN, numcol=WHITE, stroke=BO, pants=WHITE, big=True, beard='full' if i % 2 else 'stubble', trim=BO)
SCENES = [dict(k='intro', t=0.0, title='GOING VIRAL'), dict(k='sign', t=T(1), title='THE SIGNING'), dict(k='ring', t=T(3), title='DAY ONE'),
 dict(k='dance', t=T(5), title='THEY NEVER STOPPED'), dict(k='ben', t=T(9), title='BEN JOHNSON'), dict(k='routine', t=T(10), title='THE ROUTINE'),
 dict(k='griddy', t=T(15), title='THE ROUTES'), dict(k='viral', t=T(16), title='THE ALGORITHM'), dict(k='ol', t=T(18), title='THE O-LINE'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FIELD = stadium(BN, BO); LOCK = lockerroom((20, 35, 65))
BG = dict(intro=FIELD, sign=LOCK, ring=LOCK, dance=FIELD, ben=FIELD, routine=FIELD, griddy=FIELD, viral=LOCK, ol=FIELD, outro=FIELD)
def ringlight(d, x, y, s=1.0):
    d.line((x, y, x, y + 500 * s), fill=(40, 40, 45), width=int(10 * s)); d.ellipse((x - 120 * s, y - 120 * s, x + 120 * s, y + 120 * s), outline=(255, 250, 220), width=int(24 * s))
    d.rounded_rectangle((x - 35 * s, y - 60 * s, x + 35 * s, y + 60 * s), int(10 * s), fill=(30, 30, 35))
def dancer(img, key, x, sc, t, ph=0, fb=None, **kw):
    a = 18 * math.sin(t * 7 + ph); return P(img, key, x + 30 * math.sin(t * 3.5 + ph), sc, fb=fb if fb else FB, angle=a, arm_up=int(t * 4 + ph) % 2 == 0, mouth='laugh', **kw)
def notes(d, t):
    for i in range(6): x = (i * 173 + t * 80) % 1000 + 40; y = 900 + (i * 97 + t * 120) % 500; text(d, (x, y), "*", F(FL, 70), fill=(255, 220, 60), stroke=4)
def crop(d, cx, fb, sc, skin):
    x0, y0, S = sp(cx, fb, sc, 310, 760); x1, y1, _ = sp(cx, fb, sc, 590, 880); d.rectangle((x0, y0, x1, y1), fill=skin)
    bx, by, _ = sp(cx, fb, sc, 450, 830); d.ellipse((bx - 10 * S, by - 10 * S, bx + 10 * S, by + 10 * S), fill=(60, 40, 30))
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = dancer(img, 'cw', 320, 0.6, t); d = dancer(img, 'jm', 760, 0.6, t, 1.5); notes(d, t)
        label(d, "JARED MCCAIN + CALEB = TIKTOK", BO, 880, 70)
    elif k == 'sign':
        d = P(img, 'jm', 540, 0.66, mouth='smile', arm_up=True); x, y, S = sp(540, FB, 0.66, 680, 200); ball(img, x, y, 0.7); d = ImageDraw.Draw(img)
        if t >= T(2): counter(d, "SIGNED IN " + str(min(48, int((t - T(2)) * 12))) + " HOURS", BO, 880, 700)
        else: label(d, "IT STARTED AS A JOKE", WHITE, 880, 84)
    elif k == 'ring':
        ringlight(d, 930, 1100, 0.8); d = P(img, 'cw', 300, 0.58, mouth='smug' if t >= T(4) else 'o', eyes='side_l'); d = P(img, 'jm', 560, 0.58, mouth='smile')
        if t < T(4): bubble(d, 560, 960, 700, 140, "\"CALEB, WE'RE GOING VIRAL.\"", 48)
        else: bubble(d, 300, 960, 460, 140, "\"SAY LESS.\"", 60)
    elif k == 'dance':
        d = dancer(img, 'cw', 320, 0.58, t); d = dancer(img, 'jm', 760, 0.58, t, 1.5); notes(d, t)
        label(d, step(t, [(T(5), "THEY NEVER STOPPED"), (T(6), "IN THE TUNNEL"), (T(7), "DURING THE ANTHEM"), (T(8), "IN THE HUDDLE")]), WHITE, 880, 76)
        if t >= T(8): counter(d, "PLAY CLOCK: " + str(max(0, 10 - int((t - T(8)) * 3))), (255, 90, 90), 1100, 520)
    elif k == 'ben':
        d = P(img, 'bj', 380, 0.64, mouth='yell', eyes='angry', arm_up=True); ph = min(1, (t - T(9)) / 1.5)
        hx, hy = 520 + ph * 500, 1100 - math.sin(ph * 3.14) * 500; d.arc((hx - 50, hy - 50, hx + 50, hy + 50), 180, 360, fill=(30, 30, 30), width=12)
        label(d, "HEADSET IN THE THIRD ROW", WHITE, 880, 76)
    elif k == 'routine':
        if t < T(13):
            d = P(img, 'cw', 320, 0.58, angle=35 * math.sin(t * 12) if t >= T(11) and t < T(12) else 0, mouth='laugh'); d = P(img, 'jm', 760, 0.58, angle=35 * math.sin(t * 12) if t >= T(11) and t < T(12) else 0, mouth='laugh')
            label(d, step(t, [(T(10), "A ROUTINE FOR EVERY TD"), (T(11), "SPINS"), (T(12), "SPLITS")]), BO, 880, 80)
        else:
            d = dancer(img, 'cw', 540, 0.7, t); pass
            text(d, (760, 1050), "*RRRIP*", F(FL, 80), fill=(255, 220, 60), stroke=8); label(d, "THEY FILMED IT ANYWAY" if t >= T(14) else "PANTS RIPPED", WHITE, 880, 80)
    elif k == 'griddy':
        d = dancer(img, 'jm', 540, 0.66, t * 1.5); label(d, "FORGOT TO RUN ROUTES", WHITE, 880, 80)
        text(d, (540, 1050), "*HITS THE GRIDDY*", F(FL, 60), fill=BO, stroke=8)
    elif k == 'viral':
        d = dancer(img, 'cw', 320, 0.56, t, fb=FB); d = dancer(img, 'jm', 760, 0.56, t, 1.5)
        for kk, cx in (('cw', 320), ('jm', 760)):
            x, y, S = sp(cx, FB, 0.56, 300, 560)
            for i in range(3): d.ellipse((x - 10 + i * 12, y + 20 + (t * 200 + i * 40) % 120, x + 6 + i * 12, y + 36 + (t * 200 + i * 40) % 120), fill=(140, 200, 255))
        if t < T(17): counter(d, "VIEWS: " + str(min(200, int((t - T(16)) * 60))) + ",000,000", (80, 230, 120), 880, 760)
        else: label(d, "CALEB'S MOM SHARED IT ON FACEBOOK", WHITE, 880, 60)
    elif k == 'ol':
        for i in range(5):
            cx = 120 + i * 210; dd = dancer(img, 'ol%d' % i, cx, 0.4, t, i * 0.8, fb=1820); crop(dd, cx, 1820, 0.4, [(110, 72, 50), (230, 195, 170), (150, 100, 70), (95, 62, 44), (225, 190, 160)][i])
        d = ImageDraw.Draw(img); label(d, "THE WHOLE O-LINE JOINED" if t < T(19) else "300 LB MEN IN CROP TOPS", BO, 880, 70)
        if t >= T(19) + 2.5: text(d, (540, 1080), "(THE OTHER TEAM SCORED)", F(FL, 44), fill=WHITE, stroke=6)
    elif k == 'outro':
        d = dancer(img, 'cw', 300, 0.5, t); d = dancer(img, 'jm', 760, 0.5, t, 1.5); vote(d, "QUIT FOOTBALL FOR TIKTOK?")
