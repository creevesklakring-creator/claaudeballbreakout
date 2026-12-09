def sp(cx, fb, scale, sx, sy):
    S = scale * 1.25; return cx - 450 * S + sx * S, fb - 1100 * S + sy * S, S
def stadium(c1, c2, c3=(235, 235, 235), c4=(40, 40, 50)):
    im = grad((90, 160, 230), (190, 225, 250)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1000, W, 1250), fill=(60, 62, 75))
    for i in range(90): d.rectangle(((i * 47) % W, 1020 + (i // 23) * 55, (i * 47) % W + 30, 1046 + (i // 23) * 55), fill=[c1, c2, c3, c4][i % 4])
    d.rectangle((0, 1250, W, H), fill=(46, 139, 69))
    for i in range(6): d.line((0, 1320 + i * 110, W, 1320 + i * 110), fill=(235, 242, 235), width=7)
    return im
def lockerroom(col):
    im = grad((70, 72, 78), (45, 46, 52)); d = ImageDraw.Draw(im)
    for i in range(7): d.rectangle((i * 160 - 20, 860, i * 160 + 130, 1480), fill=col, outline=tuple(max(0, c - 40) for c in col), width=6)
    d.rectangle((0, 1480, W, H), fill=(80, 70, 60)); return im
def ball(img, x, y, s=1.0, ang=0):
    t_ = Image.new('RGBA', (160, 100), (0, 0, 0, 0)); d = ImageDraw.Draw(t_)
    d.ellipse((5, 5, 155, 95), fill=(140, 75, 35), outline=(60, 30, 10), width=5); d.line((50, 50, 110, 50), fill=WHITE, width=5)
    for i in range(4): d.line((60 + i * 14, 40, 60 + i * 14, 60), fill=WHITE, width=4)
    t_ = t_.resize((int(160 * s), int(100 * s))).rotate(ang, expand=True); img.alpha_composite(t_, (int(x - t_.width / 2), int(y - t_.height / 2)))
def stink(d, x, y, t, col=(150, 190, 80)):
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1; xx = x + (i - 1) * 50
        d.line([(xx + math.sin(ph * 6 + j) * 14, y - ph * 120 - j * 20) for j in range(6)], fill=col, width=7)
def tears(d, cx, fb, scale, t):
    hx, hy, S = sp(cx, fb, scale, 450, 360)
    for s in (-1, 1):
        for i in range(5):
            ph = (t * 2 + i / 5) % 1; d.ellipse((hx + s * 80 * S - 10, hy + ph * 300, hx + s * 80 * S + 10, hy + ph * 300 + 26), fill=(120, 190, 250))
def label(d, s, col=WHITE, y=980, size=80):
    f = F(FL, size)
    while d.textlength(s, font=f) > 1000 and size > 30: size -= 4; f = F(FL, size)
    text(d, (540, y), s, f, fill=col, stroke=9)
def step(t, labs):
    sh = [s_ for tt_, s_ in labs if t >= tt_]; return sh[-1] if sh else labs[0][1]
def card(d, t, rows, hl=None, x=290, y0=980, gap=78, size=48):
    for i, (tt_, s_) in enumerate(rows):
        if t >= tt_: text(d, (x, y0 + i * gap), s_, F(FL, size), fill=hl if (hl and i == len(rows) - 1) else WHITE, stroke=8)
def board(d, lines, y0=900, w=720):
    h = 70 + 92 * len(lines)
    d.rounded_rectangle((540 - w / 2, y0, 540 + w / 2, y0 + h), 24, fill=(20, 20, 25), outline=WHITE, width=6)
    for i, (s_, c) in enumerate(lines): text(d, (540, y0 + 80 + i * 92), s_, F(FA, 60), fill=c, stroke=0)
def vote(d, q):
    d.rounded_rectangle((60, 860, 1020, 1110), 30, fill=WHITE, outline=(20, 20, 20), width=6)
    f = 54
    while d.textlength(q, font=F(FL, f)) > 900: f -= 2
    text(d, (540, 920), q, F(FL, f), fill=(20, 20, 20), stroke=0)
    d.rounded_rectangle((140, 980, 510, 1080), 20, fill=(40, 170, 70)); text(d, (325, 1030), "YES", F(FL, 60), fill=WHITE, stroke=0)
    d.rounded_rectangle((570, 980, 940, 1080), 20, fill=(210, 40, 50)); text(d, (755, 1030), "NO", F(FL, 60), fill=WHITE, stroke=0)
def mouthpt(cx, fb, scale):
    return sp(cx, fb, scale, 450, 454)
def scene_at(t):
    i = 0
    for j, s in enumerate(SCENES):
        if t >= s['t']: i = j
    return i
