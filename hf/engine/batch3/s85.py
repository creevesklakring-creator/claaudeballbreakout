T = lambda i: SENT[i][0]
MA = (0, 142, 151); MO = (252, 76, 2); SKG = (235, 200, 175)
CHARS['gd'] = player('85', SKG, MA, numcol=WHITE, stroke=MO, pants=WHITE, hair=(120, 85, 50), style='swoop', beard='stubble', trim=MO)
CHARS['gds'] = coach(SKG, SKG, hair=(120, 85, 50), style='swoop', beard='stubble', pants=(40, 40, 50))
CHARS['gdp'] = coach(SKG, (25, 30, 50), hair=(120, 85, 50), style='swoop', beard='stubble', pants=(25, 30, 50))
CHARS['mw'] = coach((100, 66, 46), (25, 30, 50), hair=(20, 15, 10), style='short', beard='stubble', pants=(25, 30, 50))
CHARS['jhf'] = coach((235, 200, 175), MA, hair=(150, 120, 90), style='short', beard='stubble')
CHARS['mod'] = coach((210, 170, 140), (60, 60, 70), hair=(90, 70, 50), style='short')
SCENES = [dict(k='intro', t=0.0, title='MR. PRESIDENT'), dict(k='joke', t=T(1), title='THE CAMPAIGN'), dict(k='ann', t=T(2), title='THE ANNOUNCEMENT'),
 dict(k='slogan', t=T(3), title='THE SLOGAN'), dict(k='plat', t=T(4), title='THE PLATFORM'), dict(k='debate', t=T(9), title='THE DEBATE'),
 dict(k='polls', t=T(11), title='ELECTION NIGHT'), dict(k='office', t=T(14), title='DAY ONE'), dict(k='cab', t=T(15), title='THE CABINET'),
 dict(k='bill', t=T(17), title='THE BILLS'), dict(k='dance', t=T(18), title='PRESS CONFERENCE'), dict(k='sun', t=T(19), title='SUNDAYS'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FIELD = stadium(MA, MO); LOCK = lockerroom((0, 110, 120)); POD = podium_bg(wall=(40, 60, 110))
def office():
    im = grad((235, 225, 200), (215, 200, 170)); d = ImageDraw.Draw(im); d.rectangle((0, 1550, W, H), fill=(30, 50, 100))
    for x in (160, 920): d.rectangle((x - 60, 500, x + 60, 1100), fill=(190, 210, 235), outline=(150, 130, 100), width=10)
    d.rectangle((300, 1350, 780, 1550), fill=(120, 80, 45), outline=(60, 40, 20), width=6); return im
OFF = office()
def stage():
    im = podium_bg(wall=(30, 40, 90)); d = ImageDraw.Draw(im)
    for i in range(6): d.rectangle((i * 180, 500, i * 180 + 90, 560), fill=MO if i % 2 else MA)
    return im
STG = stage()
BG = dict(intro=STG, joke=LOCK, ann=LOCK, slogan=STG, plat=STG, debate=STG, polls=STG, office=OFF, cab=OFF, bill=OFF, dance=STG, sun=FIELD, outro=STG)
def tie(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 560); d.polygon([(x - 25 * S, y), (x + 25 * S, y), (x + 32 * S, y + 110 * S), (x, y + 140 * S), (x - 32 * S, y + 110 * S)], fill=(200, 30, 40), outline=(20, 20, 20))
def nips(d, cx, fb, sc):
    for s in (-1, 1): x, y, S = chestpt(cx, fb, sc, s); d.ellipse((x - 14 * S * 2, y - 14 * S * 2, x + 14 * S * 2, y + 14 * S * 2), fill=(205, 140, 130))
def mic(d, cx, fb, sc):
    x, y, S = sp(cx, fb, sc, 450, 680); d.rectangle((x - 18 * S, y - 40 * S, x + 18 * S, y + 40 * S), fill=(40, 40, 40)); d.line((x - 60 * S, y - 50 * S, x + 60 * S, y + 50 * S), fill=(220, 220, 220), width=max(3, int(12 * S))); d.line((x + 60 * S, y - 50 * S, x - 60 * S, y + 50 * S), fill=(220, 220, 220), width=max(3, int(12 * S)))
def sign(d, x, y, s, col=MA):
    d.rounded_rectangle((x - 230, y - 70, x + 230, y + 70), 14, fill=col, outline=(20, 20, 20), width=6); text(d, (x, y), s, F(FL, 56), fill=WHITE, stroke=5)
def sharpie(d, x, y, a=0.0):
    dx, dy = math.cos(a) * 70, math.sin(a) * 70; d.line((x - dx, y - dy, x + dx, y + dy), fill=(20, 20, 20), width=22)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = P(img, 'gd', 540, 0.6, fb=1560, mouth='laugh', arm_up=True); tie(d, 540, 1560, 0.6); podium(d, 540, 1520, (30, 40, 60), 420); text(d, (540, 1680), "DULCICH 85", F(FL, 50), fill=MO, stroke=6)
        label(d, "GREG DULCICH WON THE PRESIDENCY", (255, 215, 60), 880, 62)
    elif k == 'joke':
        d = P(img, 'gd', 540, 0.66, mouth='smile'); tie(d, 540, FB, 0.66); text(d, (540, 1000), "HAHAHA", F(FL, 90), fill=(200, 200, 200), stroke=8); label(d, "NOBODY TOOK IT SERIOUSLY", WHITE, 880, 74)
    elif k == 'ann':
        cooler(d, 540, 1790, 2.0, MA); d = P(img, 'gd', 540, 0.55, fb=1630, mouth='yell', arm_up=True); tie(d, 540, 1630, 0.55)
        label(d, "STANDING ON A COOLER", WHITE, 880, 80)
    elif k == 'slogan':
        d = P(img, 'gd', 330, 0.62, mouth='smug'); tie(d, 330, FB, 0.62); sign(d, 780, 1250, "THROW IT TO", MA); sign(d, 780, 1420, "THE TIGHT END", MO)
        label(d, "THE SLOGAN", (255, 215, 60), 880, 90)
    elif k == 'plat':
        d = P(img, 'gd', 230, 0.5, mouth='yell'); tie(d, 230, FB, 0.5)
        rows = [("THE PLATFORM", (255, 215, 60))]
        if t >= T(5): rows.append(("BAN KICKERS", WHITE))
        if t >= T(6): rows.append(("NAP TUESDAYS", WHITE))
        if t >= T(7): rows.append(("AIR HORN ANTHEM", WHITE))
        if t >= T(8): rows.append(("FREE FOAM FINGERS", WHITE))
        board(d, rows, y0=760, w=760)
    elif k == 'debate':
        podium(d, 790, 1560, (40, 40, 50), 300); d = P(img, 'mod', 790, 0.5, fb=1560, mouth='o', eyes='wide'); d = P(img, 'gds', 300, 0.64, mouth='smug'); nips(d, 300, FB, 0.64); mic(d, 300, FB, 0.64)
        if t < T(10) + 1.6: label(d, "SHIRTLESS. MIC TAPED TO HIS CHEST.", WHITE, 880, 58)
        else: bubble(d, 360, 960, 640, 150, "\"TIGHT ENDS ARE\nTHE ECONOMY.\"", 54)
    elif k == 'polls':
        if t < T(12): board(d, [("THE POLLS", WHITE), ("DULCICH 99%", MO)], y0=900, w=700)
        elif t < T(13): counter(d, "STATES WON: " + str(min(49, int((t - T(12)) * 25))), (80, 230, 120), 880, 700)
        else: board(d, [("49 STATES", (80, 230, 120)), ("LOST: COLORADO", (255, 90, 90)), ("(OUT OF SPITE)", (200, 200, 200))], y0=880, w=760)
        d = P(img, 'gd', 540, 0.5, fb=1880, mouth='laugh', arm_up=True)
    elif k == 'office':
        d.rectangle((0, 1500, W, 1620), fill=(90, 170, 240)); d.rectangle((0, 1500, W, 1620), outline=(40, 110, 190), width=6)
        for i in range(8): dx = (i * 150 + t * 400) % 1080; d.ellipse((dx - 10, 1540, dx + 10, 1560), fill=WHITE)
        d = P(img, 'gdp', 300 + ((t - T(14)) * 300) % 600, 0.45, fb=1800, angle=-80, mouth='laugh'); label(d, "SLIP N SLIDE IN THE HALLWAY", (90, 170, 240), 880, 70)
    elif k == 'cab':
        if t < T(16):
            d = P(img, 'mw', 760, 0.6, mouth='o', eyes='wide'); d = P(img, 'gdp', 320, 0.62, mouth='smug'); label(d, "MALIK WILLIS: SECRETARY OF STATE", WHITE, 880, 60)
        else:
            d = P(img, 'jhf', 760, 0.6, mouth='flat', eyes='side_l'); d = P(img, 'gdp', 320, 0.62, mouth='smug'); x, y, S = mouthpt(760, FB, 0.6); d.rectangle((x - 50, y - 15, x + 50, y + 15), fill=(200, 200, 200))
            label(d, "VP HAFLEY: FRIDAYS ONLY", WHITE, 880, 76)
    elif k == 'bill':
        d.rectangle((420, 1280, 660, 1360), fill=WHITE, outline=(20, 20, 20), width=4); d = P(img, 'gdp', 540, 0.62, fb=1500, mouth='yell', arm_up=True)
        ph = (t - T(17)) % 1.5; sharpie(d, 700, 1000 + ph * 500, ph * 6); label(d, "SIGN IT. SPIKE IT.", WHITE, 880, 90)
    elif k == 'dance':
        podium(d, 540, 1650, (30, 40, 60), 420); d = P(img, 'gdp', 540 + 60 * math.sin(t * 6), 0.48, fb=1650, angle=10 * math.sin(t * 8), mouth='laugh', arm_up=int(t * 4) % 2 == 0)
        label(d, "TOUCHDOWN DANCE ON THE PODIUM", (255, 215, 60), 880, 64)
    elif k == 'sun':
        d = P(img, 'gd', 540, 0.66, mouth='smile'); tie(d, 540, FB, 0.66); label(d, "STILL PLAYS ON SUNDAYS", WHITE, 880, 80)
    elif k == 'outro':
        d = P(img, 'gd', 420, 0.55, mouth='smile'); tie(d, 420, FB, 0.55); vote(d, "WOULD YOU VOTE FOR DULCICH?")
