T = lambda i: SENT[i][0]
JP = (90, 40, 140); BK = (20, 20, 20); OKS = (72, 46, 32)
CHARS['jo'] = player('', OKS, BK, numcol=WHITE, stroke=JP, pants=BK, hair=(15, 10, 8), style='short', beard='stubble', trim=JP)
CHARS['kg'] = player('3', (110, 72, 50), BK, numcol=WHITE, stroke=JP, pants=BK, hair=(20, 15, 10), style='short', trim=JP)
CHARS['tm'] = player('', (230, 195, 170), BK, numcol=WHITE, stroke=JP, pants=BK, hair=(110, 80, 50), style='short', trim=JP)
CHARS['jc'] = coach((235, 205, 185), (30, 30, 35), hair=(120, 90, 60), style='short', beard='stubble', pants=(30, 30, 35))
CHARS['sec'] = civ((200, 150, 110), hair=(30, 25, 20), style='bald', outfit='suit')
CHARS['sing'] = civ((230, 195, 170), hair=(140, 100, 60), style='swoop', outfit='suit')
CHARS['op'] = player('', (100, 66, 46), (200, 30, 40), numcol=WHITE, stroke=BK, pants=(200, 30, 40), hair=(20, 15, 10), style='short')
CHARS['rep'] = civ((230, 195, 170), hair=(90, 60, 30), style='swoop', outfit='shirt')
for _k in ('jo', 'kg', 'tm', 'op'): CHARS[_k]['bball'] = True
SCENES = [dict(k='intro', t=0.0, title='THE MOGGER'), dict(k='sign', t=T(1), title='UTAH'), dict(k='phone', t=T(2), title='LATE NIGHT'),
 dict(k='d1', t=T(4), title='DAY ONE'), dict(k='d2', t=T(6), title='DAY TWO'), dict(k='d3', t=T(8), title='DAY THREE'), dict(k='jaw', t=T(10), title='ONE WEEK LATER'),
 dict(k='kg', t=T(11), title='THE LOCKER ROOM'), dict(k='mog', t=T(12), title='MOGGING'), dict(k='stare', t=T(17), title='THE STAREDOWN'),
 dict(k='link', t=T(19), title='THE TUNNEL'), dict(k='pc', t=T(21), title='POSTGAME'), dict(k='stat', t=T(22), title='A NEW STAT'),
 dict(k='xmas', t=T(25), title='BY CHRISTMAS'), dict(k='outro', t=T(26), title='YOU DECIDE')]
CT = court(JP, BK, name='UTAH'); LR = lockerroom(JP)
BG = {s['k']: (LR if s['k'] in ('phone', 'd1', 'd2', 'kg', 'pc') else CT) for s in SCENES}
def jaw(d, x, fb, sc, glow=True):
    hx, hy, S = sp(x, fb, sc, 450, 545)
    d.line([(hx - 150 * S, hy - 110 * S), (hx, hy), (hx + 150 * S, hy - 110 * S)], fill=(255, 255, 255) if glow else BK, width=max(3, int(8 * S)))
    if glow:
        for a in (-1, 1): d.line((hx + a * 170 * S, hy - 60 * S, hx + a * 230 * S, hy - 90 * S), fill=(255, 240, 120), width=max(2, int(6 * S)))
def JO(img, x, sc=0.62, fb=None, j=True, **kw):
    fb = FB if fb is None else fb; d = P(img, 'jo', x, sc, fb=fb, **kw)
    if j: jaw(d, x, fb, sc)
    return d
def phone(d, x, y, txt):
    d.rounded_rectangle((x - 110, y - 190, x + 110, y + 190), 26, fill=BK); d.rectangle((x - 95, y - 160, x + 95, y + 160), fill=(40, 40, 60))
    for i, l in enumerate(txt.split('\n')): text(d, (x, y - 60 + i * 60), l, F(FA, 32), fill=WHITE, stroke=0)
def ringlight(d, x, y, r=150): d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 230), width=26); d.line((x, y + r, x, y + r + 420), fill=(60, 60, 60), width=10)
def frame(t):
    si = scene_at(t); S_ = SCENES[si]; k = S_['k']
    img = BG[k].copy(); d = ImageDraw.Draw(img)
    if k == 'intro':
        d = JO(img, 540, 0.64, mouth='smug'); label(d, "JOSH OKOGIE: TOP MOGGER", WHITE, 880, 80)
    elif k == 'sign':
        d = JO(img, 540, 0.62, j=False, mouth='smile', arm_up=True); counter(d, "SIGNED: UTAH JAZZ", (200, 160, 255), 900)
    elif k == 'phone':
        d = JO(img, 320, 0.6, j=False, mouth='o', eyes='wide'); phone(d, 800, 1350, "LOOKSMAXXING\nCOURSE\n[ BUY NOW ]")
        label(d, "SCROLLING LATE AT NIGHT" if t < T(3) else "BOUGHT IT ON THE SPOT", WHITE, 880, 78)
    elif k == 'd1':
        d = JO(img, 540, 0.62, j=False, mouth='flat'); label(d, "LEARNING TO MEW" if t < T(5) else "TOO BUSY MEWING TO TALK", WHITE, 880, 78)
        if t >= T(5): bubble(d, 760, 1000, 220, 90, "MMPH.", 50)
    elif k == 'd2':
        d = JO(img, 540, 0.62, j=False, mouth='smile'); hx, hy, S = sp(540, FB, 0.62, 450, 260)
        for i in range(6): d.ellipse((hx - 120 * S + i * 45 * S, hy + 20 * S, hx - 100 * S + i * 45 * S, hy + 40 * S), fill=(180, 230, 200))
        label(d, "SKIN CARE" if t < T(7) else "A 12 STEP ROUTINE", WHITE, 880, 90)
    elif k == 'd3':
        d = JO(img, 340, 0.62, j=False, mouth='flat'); 
        if t >= T(9): d = P(img, 'sec', 820, 0.48, fb=1900, mouth='o', eyes='wide'); bubble(d, 820, 1250, 300, 90, "A STATUE?", 46)
        label(d, "POSTURE", WHITE, 880, 90)
    elif k == 'jaw':
        d = JO(img, 540, 0.66, mouth='smug'); d.polygon([(800, 1050), (980, 1050), (890, 1250)], outline=WHITE, fill=None); label(d, "JAWLINE SHARP ENOUGH TO CUT THE NETS", WHITE, 880, 56)
    elif k == 'kg':
        d = P(img, 'kg', 800, 0.56, mouth='o', eyes='wide'); d = JO(img, 300, 0.6, mouth='smug'); bubble(d, 800, 1000, 440, 110, "BRO, YOU ARE\nMOGGING ALL OF US", 40)
    elif k == 'mog':
        lab = ["HE MOGGED EVERYONE", "WARMUPS: MOGGED", "TIMEOUTS: MOGGED THE TEAM", "THE ANTHEM: MOGGED THE COACHES", "MOGGED THE ANTHEM SINGER"][sum(t >= T(i) for i in (13, 14, 15, 16))]
        other = 'tm' if t < T(15) else 'jc' if t < T(16) else 'sing'
        d = P(img, other, 800, 0.52, fb=1900, mouth='o', eyes='wide'); sweat(d, 800, 1900, 0.52, t); d = JO(img, 300, 0.62, mouth='smug'); label(d, lab, WHITE, 880, 66)
    elif k == 'stare':
        d = JO(img, 300, 0.62, mouth='smug'); back = t >= T(18) + 2.2; x = 800 + (min(1, (t - T(18) - 2.2) / 1.5) * 400 if back else 0)
        d = P(img, 'op', x, 0.56, mouth='o', eyes='wide'); label(d, "NOBODY CAN LOOK HIM IN THE EYE" if t < T(18) else "STAREDOWN: LOST", WHITE, 880, 70)
    elif k == 'link':
        if t < T(20): d = P(img, 'tm', 760, 0.54, mouth='o'); d = JO(img, 300, 0.6, mouth='smug'); bubble(d, 760, 1050, 380, 90, "COURSE LINK??", 46); label(d, "EVERYONE WANTS THE LINK", WHITE, 880, 76)
        else: ringlight(d, 820, 1150); d = JO(img, 400, 0.6, mouth='smug'); label(d, "A RING LIGHT FOR HIS WALK IN", WHITE, 880, 74)
    elif k == 'pc':
        d = P(img, 'rep', 820, 0.5, fb=1900, mouth='o'); d = JO(img, 330, 0.62, mouth='flat', angle=-10); label(d, "NO ANSWERS. JUST THE JAWLINE.", WHITE, 880, 70)
    elif k == 'stat':
        if t < T(24): board(d, [("NEW NBA STAT:", WHITE), ("MOGS PER GAME", (200, 160, 255))], 1000)
        else: d = JO(img, 540, 0.62, mouth='smug', arm_up=True); counter(d, "MOGS PER GAME LEADER", (200, 160, 255), 900)
    elif k == 'xmas':
        d = JO(img, 540, 0.62, mouth='smug'); label(d, "MOST FEARED MAN IN UTAH" if t < T(25) + 3.5 else "STARING CONTESTS: UNDEFEATED", WHITE, 880, 76)
    elif k == 'outro':
        d = JO(img, 540, 0.6, mouth='smug'); vote2(d, "CLAVICULAR FOR JAZZ HEAD COACH?", "YES", "NO")
