T = lambda i: SENT[i][0]
BR = (213, 10, 10); BP = (52, 48, 43); BO = (255, 121, 0); SKB = (235, 200, 175); SKV = (150, 100, 70); BK = (20, 20, 20)
CHARS['vv'] = player('50', SKV, BR, numcol=WHITE, stroke=BP, pants=BP, hair=(20, 15, 10), style='short', beard='full', big=True, trim=BO)
CHARS['vvs'] = coach(SKV, SKV, hair=(20, 15, 10), style='short', beard='full', pants=BP)
CHARS['bm'] = player('6', SKB, BR, numcol=WHITE, stroke=BP, pants=BP, hair=(100, 70, 45), style='swoop', trim=BO)
CHARS['tb'] = coach((95, 62, 44), BP, hair=(95, 62, 44), style='bald', pants=(40, 40, 45))
BAND = [coach(c, (30, 30, 35), hair=h, style='short', pants=(30, 30, 35)) for c, h in [((235, 200, 175), (90, 60, 30)), ((120, 80, 55), (20, 15, 10)), ((200, 150, 110), (40, 30, 20)), ((240, 210, 190), (200, 170, 90))]]
for _i, _c in enumerate(BAND): CHARS['b%d' % _i] = _c
SCENES = [dict(k='intro', t=0.0, title='THE BIG BELLY BAND'), dict(k='slap', t=T(1), title='BUCS LOCKER ROOM'), dict(k='bowles', t=T(3), title='TODD BOWLES'),
 dict(k='gift', t=T(4), title='A GIFT'), dict(k='band', t=T(5), title='THE BAND'), dict(k='name', t=T(11), title='THE NAME'),
 dict(k='show', t=T(12), title='HALFTIME IN TAMPA'), dict(k='play', t=T(14), title='THE SHOW'), dict(k='baker', t=T(17), title='THE CROWD'),
 dict(k='tour', t=T(19), title='WORLD TOUR'), dict(k='outro', t=T(20), title='YOU DECIDE')]
FIELD = stadium(BR, BP); LOCK = lockerroom((90, 30, 30))
BG = dict(intro=FIELD, slap=LOCK, bowles=LOCK, gift=LOCK, band=LOCK, name=LOCK, show=FIELD, play=FIELD, baker=FIELD, tour=FIELD, outro=FIELD)
TOOLS = ['SPOONS', 'SPATULA', 'FRYING PAN', 'BARE HANDS']
def tool(d, x, y, kind, t=0, s=1.0):
    j = math.sin(t * 14) * 18 * s
    if kind == 0:
        for k in (-1, 1): d.line((x + k * 14, y + j, x + k * 14 + 30, y - 90 * s + j), fill=(170, 120, 70), width=int(10 * s)); d.ellipse((x + k * 14 - 14 * s, y - 20 * s + j, x + k * 14 + 14 * s, y + 20 * s + j), fill=(170, 120, 70))
    elif kind == 1: d.line((x, y + j, x + 20, y - 110 * s + j), fill=BK, width=int(10 * s)); d.rectangle((x - 30 * s, y - 10 * s + j, x + 30 * s, y + 40 * s + j), fill=(180, 180, 190), outline=BK, width=4)
    elif kind == 2: d.line((x + 40 * s, y + j, x + 120 * s, y - 60 * s + j), fill=BK, width=int(14 * s)); d.ellipse((x - 60 * s, y - 40 * s + j, x + 60 * s, y + 40 * s + j), fill=(60, 60, 65), outline=BK, width=5)
    else: d.ellipse((x - 34 * s, y - 34 * s + j, x + 34 * s, y + 34 * s + j), fill=(240, 210, 190), outline=BK, width=5)
def VB(img, x, sc=0.62, fb=None, t=0, hit=False, **kw):
    fb = FB if fb is None else fb; d = P(img, 'vvs', x, sc, fb=fb, **kw)
    bx, by, S = sp(x, fb, sc, 450, 800); r = 190 * S * (1.04 if hit and int(t * 10) % 2 else 1.0)
    d.ellipse((bx - r, by - r * 0.85, bx + r, by + r * 0.85), fill=SKV, outline=BK, width=max(3, int(6 * S))); d.ellipse((bx - 12 * S, by - 8 * S, bx + 12 * S, by + 12 * S), fill=(110, 70, 50))
    if hit:
        for k in range(3): rr = r + (k + 1) * 28 * S + (t * 60 % 28) * S; d.arc((bx - rr, by - rr, bx + rr, by + rr), 200, 340, fill=WHITE, width=max(3, int(6 * S)))
    return d, bx, by
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d, bx, by = VB(img, 540, 0.66, t=t, hit=True, mouth='laugh'); tool(d, bx + 230, by, 0, t); label(d, "VITA VEA'S BELLY: THE INSTRUMENT", WHITE, 880, 64)
    elif k == 'slap':
        hit = t >= T(2) + 1.5; d, bx, by = VB(img, 540, 0.66, t=t, hit=hit, mouth='smile', arm_up=hit)
        if hit: shake = math.sin(t * 40) * 8; d.rectangle((40 + shake, 1100, 140 + shake, 1500), outline=(200, 200, 210), width=8); d.rectangle((940 - shake, 1100, 1040 - shake, 1500), outline=(200, 200, 210), width=8)
        label(d, "NUMBER 50 AFTER A BIG MEAL" if not hit else "IT RATTLED THE LOCKERS", WHITE, 880, 72)
    elif k == 'bowles':
        d = P(img, 'tb', 540, 0.62, mouth='yell', arm_up=True, fb=FB + int(math.sin(t * 40) * 8)); label(d, "\"EARTHQUAKE!\"", WHITE, 880, 100)
    elif k == 'gift':
        d, bx, by = VB(img, 540, 0.66, t=t, mouth='smug'); d.ellipse((790, 1000, 930, 1140), fill=(255, 230, 80), outline=BK, width=6); d.rectangle((835, 1140, 885, 1180), fill=(160, 160, 160)); label(d, "VITA KNOWS HE HAS A GIFT", WHITE, 880, 74)
    elif k == 'band':
        d, bx, by = VB(img, 540, 0.56, t=t, hit=t >= T(7), mouth='smile')
        n = 0 if t < T(7) else (1 if t < T(8) else (2 if t < T(9) else (3 if t < T(10) else 4)))
        for i in range(4):
            x = [130, 950, 130, 950][i]; fb = [1700, 1700, 1960, 1960][i]
            P(img, 'b%d' % i, x, 0.34, fb=fb, mouth='smile', arm_up=i < n); d = ImageDraw.Draw(img)
            if i < n: tool(d, x + (110 if i % 2 == 0 else -110), fb - 420, i, t, 0.8)
        if t < T(7): label(d, "FOUR GUYS. ONE BELLY.", WHITE, 880, 84)
        else: label(d, TOOLS[min(3, n - 1)], (255, 200, 60), 880, 96)
    elif k == 'name':
        d.rounded_rectangle((140, 1000, 940, 1200), 30, fill=BR, outline=BK, width=10); text(d, (540, 1100), "THE BIG BELLY BAND", F(FL, 70), fill=WHITE, stroke=6)
        d, bx, by = VB(img, 540, 0.46, fb=1900, t=t, mouth='smug')
    elif k == 'show':
        d.polygon([(500, 0), (580, 0), (880, 1880), (200, 1880)], fill=(255, 250, 200))
        d, bx, by = VB(img, 540, 0.6, t=t, mouth='flat'); label(d, "HALFTIME IN TAMPA" if t < T(13) else "THE STADIUM GOES SILENT", WHITE, 880, 76)
    elif k == 'play':
        kind = 0 if t < T(15) else (1 if t < T(16) else 2); d, bx, by = VB(img, 540, 0.62, t=t, hit=True, mouth='laugh')
        tool(d, bx + 240, by, kind, t, 1.2)
        if kind == 2 and t >= T(16) + 1.2:
            on = int(t * 8) % 2 == 0; d.rounded_rectangle((740, 980, 1040, 1120), 16, fill=(20, 20, 25), outline=(80, 80, 90), width=6)
            if on: text(d, (890, 1050), "BUCS 21", F(FA, 56), fill=(255, 200, 60), stroke=0)
            label(d, "THE SCOREBOARD FLICKERS", WHITE, 880, 70)
        else: label(d, ["THE SPOONS", "THE SPATULA", "THE FRYING PAN"][kind], (255, 200, 60), 880, 96)
    elif k == 'baker':
        if t < T(18): d = P(img, 'bm', 540, 0.64, mouth='o'); tears(d, 540, FB, 0.64, t); label(d, "BAKER IS CRYING IN THE TUNNEL", WHITE, 880, 70)
        else:
            d, bx, by = VB(img, 540, 0.6, t=t, mouth='smile', arm_up=True)
            for i in range(6): rx = 120 + i * 170; ry = 1000 + ((t * 300 + i * 90) % 700); d.ellipse((rx - 22, ry - 22, rx + 22, ry + 22), fill=(220, 30, 60), outline=BK, width=3); d.line((rx, ry + 20, rx, ry + 70), fill=(40, 140, 50), width=6)
            label(d, "FANS THROW ROSES", WHITE, 880, 84)
    elif k == 'tour':
        if t < T(19) + 3.5: board(d, [("WORLD TOUR", WHITE), ("SOLD OUT", (255, 200, 60))], 980); d, bx, by = VB(img, 540, 0.5, fb=1900, t=t, mouth='laugh')
        else:
            d, bx, by = VB(img, 330, 0.56, t=t, mouth='laugh')
            for i in range(6): x = 680 + (i % 3) * 130; y = 1300 + (i // 3) * 170; d.ellipse((x - 55, y - 30, x + 55, y + 30), fill=WHITE, outline=BK, width=4); d.ellipse((x - 35, y - 20, x + 35, y + 10), fill=(200, 120, 60))
            label(d, "SIX EXTRA MEALS A DAY. FOR THE BASS.", WHITE, 880, 58)
    elif k == 'outro':
        d, bx, by = VB(img, 540, 0.6, t=t, hit=True, mouth='smug'); tool(d, bx + 240, by, 2, t, 1.0)
        vote2(d, "WHAT SHOULD THE BAND PLAY NEXT?", "ROCK", "COUNTRY")
